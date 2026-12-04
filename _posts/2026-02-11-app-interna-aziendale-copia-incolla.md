---
lang: it
permalink: /it/blog/app-interna-aziendale-copia-incolla/
alt_url: /en/blog/internal-app-copy-paste/
title: "Ridurre il copia-incolla tra Excel e CRM: cosa ho costruito con Nesso"
date: 2026-02-11 07:30:00 +0200
last_modified_at: 2026-12-04 17:45:08 +0100
author: "Antonio Trento"
description: "Un esempio concreto di app interna: con Nesso, anteprima e regole per campo aiutano a sincronizzare i dati tra Excel ed EspoCRM."
keywords: ["app interna aziendale copia incolla", "software gestionale su misura", "automazione data entry", "costo ore amministrative", "tool interno ux"]
image: /assets/images/posts/app-interna-aziendale-copia-incolla.jpg
pillar: app-interne
related: [/it/blog/cruscotto-aziendale-titolare/]
---

Quando un commerciale aggiorna una nota nel CRM e il giorno dopo qualcuno ricarica l’intero foglio clienti, può sparire un’informazione che il gestionale non aveva mai ricevuto. È il tipo di problema che ho affrontato in [Nesso](https://antoniotrento.net/portfolio/nesso/), il mio motore di integrazione per EspoCRM. Il lavoro da togliere alle persone è il trasferimento ripetitivo. La scelta di quale valore deve prevalere rimane una regola aziendale.

### Comincia con un flusso che qualcuno può controllare

Nel mio esempio uso un CSV che arriva periodicamente dal gestionale. Il file contiene un codice cliente, la ragione sociale, la città e una nota. EspoCRM è il luogo in cui il commerciale aggiorna la nota. Se il codice cliente è stabile, posso riconoscere la stessa anagrafica fra due esecuzioni. Se più società riusano lo stesso codice, posso comporre la chiave con società e codice cliente. Usare il nome esporrebbe il flusso a variazioni innocue di formattazione e a omonimie.

Questa è una riga di esempio costruita per spiegare il meccanismo:

```csv
societa,codice_cliente,ragione_sociale,citta,nota
DEMO,AC01,Officina Esempio,,Nota dal gestionale
```

Per ogni colonna decido cosa succede quando la sorgente e il CRM divergono. Nel caso della città, l’azienda può adottare il gestionale come fonte e lasciare che una cella vuota svuoti il campo. Per la nota, che il commerciale cura in EspoCRM, la configurazione protegge il dato esistente e conserva la differenza per verifica. A parità di contenuto il record può essere riconosciuto come invariato.

### Una cella vuota e un cliente mancante sono due casi diversi

Ho separato i due casi nel progetto. Una cella vuota riguarda un attributo del record presente nel file. Una riga mancante può significare che il cliente è inattivo, che il file è parziale oppure che è stata esportata la società sbagliata. Per questo la gestione delle assenze va configurata a parte e una prima chiusura richiede conferma. La chiusura, quando la scheda consente di gestire uno stato, conserva l’anagrafica nello storico.

Prima di attivare un flusso faccio passare in anteprima una riga nuova, una modificata, una invariata e un caso che richiede verifica. La prova a secco permette di controllare l’effetto atteso senza scrivere in EspoCRM. Il registro delle attività conserva gli esiti e gli errori utili a capire perché una riga è rimasta in sospeso. Nel progetto ho separato questa parte dalla configurazione del collegamento, così lo stesso accesso alla sorgente può alimentare flussi con regole diverse.

### Come capire se l’app ha tolto davvero lavoro

Farei osservare a chi oggi trascrive i dati un intero ciclo: ricezione del file, controllo, aggiornamento e gestione degli scarti. Il confronto deve includere il tempo speso a correggere i record e a capire se l’importazione precedente è riuscita. Se l’app trasferisce le righe ma costringe l’operatore ad aprire due schermate per ognuna, la fatica si è spostata.

Nel [repository Nesso](https://github.com/nessocrm/nessocrm) la demo Gruppo Meridia include anagrafiche e documenti sintetici. È un ambiente per provare le regole e l’anteprima prima di toccare un CRM aziendale. Il primo obiettivo è vedere che una nota rimane al suo posto, una città cambia quando deve e una riga ambigua resta visibile a chi ne risponde.

Per altri esempi di flussi interni, c’è la [guida alle app aziendali](/it/pillar/app-interne/).
