# solid-space-prova

Repository di prova, piccolo e pubblico. Fa le veci di solid-space nelle prove
della macchina della catena (tecnigrafo#1174, G19): è montato come sottomodulo
`third_party/solid-space` in `prova-orchestratore`. Non è una libreria da usare.

I pacchetti si chiamano `[PSN]`, le schede stanno in `docs/schede/`. Prova in
locale: `python3 -m unittest discover -s tests -t .`.

La serve la stessa macchina di `prova-orchestratore`: i workflow
`ci-finita.yml`, `decisione.yml` e `riavvia.yml` usano gli script di quel
repository, e `dopo-il-merge.yml` ne avvia `liberati.yml`.
