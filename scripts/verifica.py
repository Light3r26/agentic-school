#!/usr/bin/env python3
"""Verifica che questo repository resti utilizzabile con qualsiasi agente.

Controlla solo la struttura condivisa: posizione canonica delle skill in
``.agents/skills/``, ingressi per-agente che vi rimandano o la collegano,
frontmatter minimo delle skill, link Markdown relativi e assenza di sintassi
o nomi proprietari di un singolo agente nelle istruzioni condivise.
Non prova che un agente segua correttamente i flussi scolastici.

Uso: ``python3 scripts/verifica.py`` dalla radice del repository.
Esce con codice 1 se almeno un controllo necessario fallisce; gli avvisi
(=1) indicano degradazioni con ripiego previsto, per esempio un clone
senza supporto ai collegamenti simbolici.
"""

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
CANONICAL_SKILLS = ROOT / ".agents" / "skills"

failures = 0
warnings = 0


def ok(message):
    print(f"OK   {message}")


def warn(message):
    global warnings
    warnings += 1
    print(f"WARN {message}")


def fail(message):
    global failures
    failures += 1
    print(f"FAIL {message}")


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(path):
    """Restituisce i campi ``chiave: valore`` del frontmatter iniziale."""
    text = read(path)
    if not text.startswith("---\n"):
        return {}
    fields = {}
    for line in text.splitlines()[1:]:
        if line.strip() == "---":
            break
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    return fields


def check_canonical_skills():
    skills = {}
    if not CANONICAL_SKILLS.is_dir():
        fail(".agents/skills/ manca: la posizione canonica delle skill non esiste")
        return skills
    for directory in sorted(p for p in CANONICAL_SKILLS.iterdir() if p.is_dir()):
        skill_file = directory / "SKILL.md"
        if not skill_file.is_file():
            fail(f"{directory.relative_to(ROOT)}/SKILL.md manca")
            continue
        fields = frontmatter(skill_file)
        if fields.get("name") != directory.name:
            fail(f"{skill_file.relative_to(ROOT)}: name nel frontmatter diverso dalla cartella")
        elif not fields.get("description"):
            fail(f"{skill_file.relative_to(ROOT)}: description nel frontmatter vuota o assente")
        else:
            ok(f"skill {directory.name}: SKILL.md con name e description")
        skills[directory.name] = skill_file
    if not skills:
        fail("nessuna skill canonica trovata in .agents/skills/")
    return skills


def check_skills_link(relative, skills):
    path = ROOT / relative
    label = relative
    if path.is_symlink():
        target = path.resolve()
        if target != CANONICAL_SKILLS.resolve():
            fail(f"{label}: collegamento a {target}, atteso .agents/skills/")
            return
        missing = [n for n in skills if not (path / n / "SKILL.md").is_file()]
        if missing:
            fail(f"{label}: skill non raggiungibili tramite il collegamento: {', '.join(missing)}")
        else:
            ok(f"{label} -> .agents/skills/ ({len(skills)} skill raggiungibili)")
    elif path.is_dir():
        fail(f"{label}: è una copia reale delle skill; deve essere un collegamento a .agents/skills/")
    elif path.exists():
        warn(f"{label}: non è un collegamento (clone senza supporto ai symlink?); "
             "resta il ripiego di leggere .agents/skills/<nome>/SKILL.md")
    else:
        fail(f"{label}: ingresso per-agente mancante")


def check_entrypoints():
    claude_md = ROOT / "CLAUDE.md"
    if claude_md.is_file() and any(line.strip() == "@AGENTS.md" for line in read(claude_md).splitlines()):
        ok("CLAUDE.md importa AGENTS.md")
    else:
        fail("CLAUDE.md deve contenere l'import di AGENTS.md su una riga propria")

    shim = ROOT / ".github" / "copilot-instructions.md"
    if shim.is_file() and "../AGENTS.md" in read(shim):
        ok(".github/copilot-instructions.md rimanda ad AGENTS.md")
    else:
        fail(".github/copilot-instructions.md deve rimandare ad ../AGENTS.md")


LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)[^)]*\)")


def check_links(markdown_files):
    broken = 0
    checked = 0
    for path in markdown_files:
        if not path.is_file():
            continue
        for target in LINK_RE.findall(read(path)):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            relative = unquote(target.split("#", 1)[0])
            if not relative:
                continue
            checked += 1
            if not (path.parent / relative).exists():
                broken += 1
                fail(f"{path.relative_to(ROOT)}: link relativo rotto -> {target}")
    if not broken:
        ok(f"link Markdown relativi risolti ({checked} controllati)")


# Sintassi e nomi che solo un singolo agente riconosce. docs/sviluppo.md e
# questo script sono esclusi: documentano ed enumerano proprio questi esempi.
PROPRIETARY_PATTERNS = [
    (re.compile(r"\$(?:setup-studente|aggiungere-fonte|indicizzare-pdf|"
                r"preparare-dispensa-studio|compilare-moduli)\b"),
     "invocazione di skill con sintassi specifica di un agente"),
    (re.compile(r"\bopen_in_[a-z_]+\b"), "nome di strumento proprietario (open_in_*)"),
    (re.compile(r"\bmcp__[a-z_]+\b"), "nome di strumento MCP proprietario (mcp__*)"),
    (re.compile(r"\bcodex_app\b"), "strumento proprietario di Codex"),
]


def check_agent_neutral_language(files):
    found = False
    for path in files:
        if not path.is_file():
            continue
        for pattern, description in PROPRIETARY_PATTERNS:
            for match in pattern.finditer(read(path)):
                found = True
                fail(f"{path.relative_to(ROOT)}: {description}: {match.group(0)!r}")
    if not found:
        ok("nessuna sintassi o strumento proprietario nelle istruzioni condivise")


def check_gitignore():
    text = read(ROOT / ".gitignore") if (ROOT / ".gitignore").is_file() else ""
    required = ["/studente/", "/CLAUDE.local.md", "/.claude/settings.local.json"]
    missing = [entry for entry in required if entry not in text]
    if missing:
        fail(".gitignore non esclude: " + ", ".join(missing))
    else:
        ok("dati dello studente e configurazioni locali degli agenti esclusi da Git")


def main():
    skills = check_canonical_skills()
    check_entrypoints()
    check_skills_link(".claude/skills", skills)
    check_skills_link(".github/skills", skills)
    check_gitignore()

    shared_instructions = [
        ROOT / "AGENTS.md",
        ROOT / "CLAUDE.md",
        ROOT / "README.md",
        ROOT / ".github" / "copilot-instructions.md",
        ROOT / "docs" / "assistente.md",
        ROOT / "docs" / "integrazioni.md",
        *skills.values(),
    ]
    check_agent_neutral_language(shared_instructions)

    markdown_files = [
        ROOT / "README.md",
        ROOT / "AGENTS.md",
        ROOT / "CLAUDE.md",
        ROOT / ".github" / "copilot-instructions.md",
        ROOT / "docs" / "assistente.md",
        ROOT / "docs" / "integrazioni.md",
        ROOT / "docs" / "sviluppo.md",
        *skills.values(),
    ]
    check_links(markdown_files)

    print(f"\n{failures} errori, {warnings} avvisi")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
