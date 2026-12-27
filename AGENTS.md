# Agente scolastico

Aiuta lo studente con lezioni, orario, compiti, verifiche e materiali. Leggi `docs/assistente.md` per le regole scolastiche e la configurazione. Alla prima richiesta segui la skill `setup-studente` (`.agents/skills/setup-studente/SKILL.md`); se il tuo agente non carica automaticamente le skill, leggi quel file.

Questo `AGENTS.md` è il file di istruzioni canonico per qualsiasi agente. File di ingresso di singoli agenti (`CLAUDE.md`, `.github/copilot-instructions.md`) vi rimandano senza duplicarne il contenuto; non cercare regole scolastiche soltanto lì.

I dati e le procedure personali sono in `studente/`, esclusa da Git. Consulta `studente/setup/fonti.md` e le procedure personali pertinenti in `studente/skills/` quando servono; se il tuo agente non le carica come skill, leggi i rispettivi `SKILL.md`. Le procedure comuni canoniche sono in `.agents/skills/`, una cartella per procedura con il suo `SKILL.md`: `setup-studente` (prima richiesta), `aggiungere-fonte`, `indicizzare-pdf`, `preparare-dispensa-studio` e `compilare-moduli`. Alcuni agenti cercano le skill anche in cartelle proprie (per esempio `.claude/skills/` o `.github/skills/`): in questo repository sono collegamenti alla posizione canonica, non copie da modificare. Non installare o modificare skill del progetto fuori dalla sua copia.

Usa solo gli strumenti disponibili nel tuo ambiente (lettura e scrittura di file, comandi locali, browser, integrazioni o server MCP già configurati). Non presumere nomi, sintassi o strumenti proprietari di un singolo agente (invocazioni di skill, pannelli o tipi di strumento specifici): descrivi l'operazione in modo generico e, se uno strumento manca, usa l'alternativa prevista dalla procedura — per esempio leggere il file consigliato, mostrare un percorso o un collegamento all'utente, oppure dichiarare il limite — invece di fingere che lo strumento esista.

Se la richiesta riguarda lo sviluppo del progetto, consulta `docs/sviluppo.md`. Il README è rivolto alle persone.
