# Istruzioni per agenti IA

Repository di prova. Valgono le regole di `AGENTS.md` di
`Matleyx78/prova-orchestratore` (presa in carico, etichette, revisione), con
queste differenze:

- i pacchetti sono `[PSN]` e toccano solo `solid/` e `tests/`;
- la scheda in `docs/schede/` fa fede;
- la pull request ha `Closes #N` nella descrizione: è da lì che
  `prova-orchestratore` ricava il commit a cui spostare il sottomodulo;
- codice, commenti e messaggi di commit in inglese, pull request in italiano,
  Conventional Commits con la riga `Assisted-by: <nome dello strumento>`.

Prova in locale con `python3 -m unittest discover -s tests -t .`.
