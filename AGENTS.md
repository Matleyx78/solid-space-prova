# Istruzioni per agenti IA

Repository di prova, servito dalla **macchina della catena** (tecnigrafo#1174)
insieme a `Matleyx78/prova-orchestratore`, che lo monta come sottomodulo. Le
regole qui sotto bastano: non serve leggere quelle dell'altro repository.

## Per prima cosa: prendi in carico

Sulla issue (o sulla pull request, se rivedi o correggi), **subito**, prima di
modificare:

1. Se c'è già l'etichetta `AA-Presa in carico`, ci lavora un altro agente: non
   toccarla e scrivilo in un commento.
2. Una issue deve avere la **tua** etichetta (`agente:claude` o
   `agente:codex`); altrimenti non iniziare e scrivilo in un commento. Una
   ripresa come revisore fa eccezione.
3. Aggiungi `AA-Presa in carico` e commenta "Presa in carico da <nome
   dell'agente>".
4. Togli l'etichetta quando hai finito, o se ti fermi prima.

```sh
gh api repos/Matleyx78/solid-space-prova/issues/<numero>/labels -f "labels[]=AA-Presa in carico"
gh api -X DELETE "repos/Matleyx78/solid-space-prova/issues/<numero>/labels/AA-Presa%20in%20carico"
```

## Avviato dalla macchina

Qui gli agenti li avvia solo la macchina (`CATENA_LAVORO=1` nell'ambiente):

- **niente passaggi**: non scrivere mai menzioni (`@claude`, `@codex`), nemmeno
  in un esempio. Il passaggio all'altro agente lo fa la macchina;
- **niente attesa della CI**: la aspetta la macchina. Prima di ogni `git push`
  esegui la pre-verifica indicata nel messaggio, e pubblica solo se passa;
- alla fine rispondi **solo** con l'esito strutturato (JSON) che il messaggio
  chiede, con lo SHA completo dell'ultimo commit pubblicato.

## Lavoro

- I pacchetti sono `[PSN]` e toccano solo `solid/` e `tests/`. La scheda in
  `docs/schede/` fa fede. Fai solo ciò che chiede la issue.
- Ogni funzione nuova ha almeno un test in `tests/`.
- Prova in locale con `python3 -m unittest discover -s tests -t .`.
- Codice, commenti e messaggi di commit in inglese; pull request in italiano.
- Conventional Commits, con la riga `Assisted-by: <nome dello strumento>`.
- La pull request ha `Closes #N` nella descrizione (da lì
  `prova-orchestratore` ricava il commit del sottomodulo) e indica strumento,
  modello e impegno.
- Quando hai finito scrivi un riepilogo nella pull request.

## Ruoli

L'**esecutore** è l'agente dell'etichetta `agente:…` della issue: la realizza e
poi corregge. Il **revisore** è l'altro: rivede, e non fa mai commit.

## Fermarsi per una decisione

Ti fermi, esecutore o revisore, quando un caso della issue o della scheda è
sbagliato (**non adattare il codice al caso sbagliato**), quando manca
un'informazione che né la issue, né la scheda, né questo file danno, o quando
in revisione c'è una [decisione] o si arriva al giro 3 con delle [bloccante].
Allora:

1. aggiungi l'etichetta `decisione` alla issue e, se c'è, alla pull request;
2. scrivi **un solo** commento (nella pull request se c'è, altrimenti nella
   issue) che comincia con «Serve una decisione del responsabile», con il
   problema, le scelte possibili e, come ultima riga, senza chiocciola: «Per
   riprendere scrivi **nella issue #<numero>**, con @ davanti: `<tuo nome>
   Decisione del responsabile: …`»;
3. se il commento è nella pull request, scrivi nella issue «Serve una decisione
   del responsabile: vedi la pull request #<numero>»;
4. togli `AA-Presa in carico` e termina con l'esito «decisione».

## Ripresa dopo una decisione

Prendi in carico, togli `decisione` dalla issue e dalla pull request, poi:

- **esecutore**: continua il lavoro applicando la decisione;
- **revisore**: scrivi **un solo** commento che comincia con «Ripresa dopo la
  decisione (giro N)», dove N è il giro che si era fermato (senza scrivere
  «Giro di revisione:»), con ogni modifica che la decisione chiede come
  **[bloccante]** e le [bloccante] di quel giro ancora aperte.

## Revisione (revisore)

Prendi in carico la pull request e lascia **un solo commento** che comincia con
«Revisione di <nome dell'agente>», con la riga «Giro di revisione: N» (il
numero è nel messaggio della macchina). Dal giro 2 rivedi **solo le correzioni**
e le segnalazioni del giro prima.

Ogni segnalazione comincia la sua riga con la classe:

- **[bloccante]**: la issue o la scheda non è soddisfatta, un test manca o è
  sbagliato, una regola di questo file è violata;
- **[decisione]**: serve una scelta che né la issue, né la scheda, né questo
  file fanno;
- **[facoltativa]**: un miglioramento non richiesto.

Con almeno una [decisione], o [bloccante] al giro 3: «Fermarsi per una
decisione». Altrimenti togli `AA-Presa in carico` e termina: l'etichetta
`pronta` la mette la macchina. Non fare commit.

## Correzioni (esecutore)

Prendi in carico la pull request, lavora sul suo ramo e correggi solo le
**[bloccante]** del giro indicato e, se c'è, della «Ripresa dopo la decisione».
Ciò che sta fuori dal codice (titolo, descrizione, etichette) si corregge
**senza commit**, nemmeno vuoto. Rispondi con un commento che dice che cosa hai
corretto e togli l'etichetta.

## Analisi di una CI rossa (revisore)

Prendi in carico, leggi gli errori della CI e il codice, lascia **un solo
commento** che comincia con «Analisi di <nome dell'agente>» con la causa
probabile e la correzione che suggerisci, togli l'etichetta e fermati. Non fare
commit.
