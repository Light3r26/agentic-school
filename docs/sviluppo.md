# Sviluppare e verificare l'agente scolastico

Questa guida riguarda chi modifica la base condivisa del progetto. Le istruzioni per l'uso scolastico e il setup sono nel README e in AGENTS.md.

## Istruzioni semplici

Mantieni poche guide e skill, con testo breve ma abbastanza preciso da permettere all'agente di svolgere i compiti previsti. Evita ripetizioni, file e rimandi non necessari; separa una procedura solo quando la distinzione facilita davvero l'uso o la manutenzione. La brevità non deve omettere informazioni necessarie né rendere ambigue le istruzioni.

## Agnosticità rispetto all'agente

Le istruzioni canoniche vivono in un solo file, `AGENTS.md`, e le skill condivise in una sola posizione, `.agents/skills/<nome>/SKILL.md` (frontmatter con `name` uguale al nome della cartella e `description`: è il contratto minimo comune agli agenti che supportano le skill). I file specifici di un singolo agente sono solo ingressi:

- `CLAUDE.md` importa `AGENTS.md` con `@AGENTS.md`, per Claude Code;
- `.github/copilot-instructions.md` rimanda ad `AGENTS.md`, per VS Code (Copilot);
- `.claude/skills` e `.github/skills` sono collegamenti simbolici a `.agents/skills/`, per gli agenti che cercano le skill in quelle cartelle.

Non duplicare regole in questi file, non creare copie delle skill in percorsi per-agente e non modificarle tramite quei percorsi: modifica sempre la posizione canonica. Una nuova skill si crea solo in `.agents/skills/`: i collegamenti esistenti la espongono automaticamente agli altri agenti. Codex, Cursor e OpenCode leggono `AGENTS.md` e `.agents/skills/` direttamente e non richiedono un file aggiuntivo. Se un agente non supporta collegamenti simbolici (per esempio un clone Windows senza quella capacità), la scoperta automatica può mancare: il ripiego previsto è leggere direttamente `AGENTS.md` e il `SKILL.md` pertinente, come già indicato in `AGENTS.md`.

Nelle guide e nelle skill non usare nomi, sintassi o strumenti proprietari di un singolo agente — per esempio invocazioni di skill con una sintassi specifica, nomi di strumenti di un'applicazione, pannelli o comandi propri di un agente — quando descrivono un'operazione che l'utente o un agente qualsiasi deve poter svolgere. Descrivi la capacità in modo generico («apri nel browser locale», «usa gli strumenti disponibili») e indica il ripiego se la capacità manca (leggi il file, mostra percorso o collegamento all'utente, dichiara il limite). I nomi degli agenti si possono citare nella tabella di compatibilità del README e in questa guida, che documenta anche gli esempi da evitare. Un eventuale `agents/openai.yaml` accanto a una skill è metadato facoltativo dell'interfaccia di Codex: non è richiesto dagli altri agenti e non è la fonte delle istruzioni, che restano nel `SKILL.md`.

Non committare configurazioni locali di un singolo agente (percorsi assoluti, registrazioni MCP personali, impostazioni nella home): `CLAUDE.local.md` e `.claude/settings.local.json` sono ignorati da Git per questo motivo.

## Verifica delle modifiche

Prima di considerare conclusa una modifica, verifica il comportamento interessato con scenari ripetibili e dati fittizi, inclusi i casi in cui mancano fonti o integrazioni. Quando utile, prova anche il flusso su una configurazione scolastica reale, scelta dal suo proprietario, per individuare problemi che gli esempi non mostrano.

Adatta le prove alla modifica. Per i flussi principali verifica: primo avvio e ripresa senza domande ripetute; registro assente o non configurato; ricerca locale e materiale aggiornato alla fonte; distinzione tra teoria e laboratorio; indice di una raccolta breve e pagine di un libro con numerazione irregolare. Controlla anche che dati personali e `test-path` siano ignorati da Git. Una verifica del formato delle skill non dimostra che un agente segua correttamente il flusso: prova gli scenari con un agente e documenta cosa non è stato verificato.

Per la struttura agente-agnostica esegui `python3 scripts/verifica.py` dalla radice del progetto: controlla che `CLAUDE.md` importi `AGENTS.md`, che `.github/copilot-instructions.md` vi rimandi, che `.claude/skills/` e `.github/skills/` colleghino (non copino) la posizione canonica con ogni skill raggiungibile, che il frontmatter minimo delle skill sia presente, che i link Markdown relativi si risolvano, che `.gitignore` escluda dati dello studente e configurazioni locali degli agenti e che nelle istruzioni condivise non resti sintassi o nomi proprietari di un singolo agente. Gli avvisi segnalano degradazioni con ripiego previsto, come un clone senza supporto ai collegamenti simbolici. Lo script verifica la struttura, non il comportamento: dopo modifiche a ingressi, skill o istruzioni prova gli scenari con almeno un agente disponibile e, se possibile, con un secondo agente diverso, documentando quali agenti e scenari non sono stati verificati.

Il percorso della configurazione reale è facoltativo e personale. Chi sviluppa può creare nella cartella principale del progetto un file chiamato `test-path`, contenente una sola riga con il percorso assoluto della propria configurazione di prova. Il file è ignorato da Git e non è presente nelle nuove installazioni. Ogni contributore inserisce il proprio percorso; le istruzioni condivise non devono contenerlo. Se il file manca, è vuoto o il percorso non esiste, usa i test con dati fittizi e segnala che la prova sulla configurazione reale non è stata eseguita.

La configurazione reale contiene dati personali: leggili solo quanto necessario, non copiarli nei risultati condivisi e non modificarli durante i test senza richiesta o autorizzazione. Per prove che scrivono, usa dati fittizi o una copia isolata. Non pubblicare credenziali, materiali personali o risultati che li contengono.

Tieni traccia delle modifiche con commit Git: prima di un commit controlla stato e diff, verifica che i file siano destinati alla condivisione e annota gli scenari provati e gli eventuali limiti. Se esiste il file locale `.pubblicazione-locale.md`, consulta anche le preferenze di pubblicazione del proprietario.
