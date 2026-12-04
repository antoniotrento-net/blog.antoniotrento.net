---
lang: it
permalink: /it/blog/sito-vetrina-vs-prodotto-digitale/
alt_url: /en/blog/showcase-site-vs-digital-product/
title: "Sito vetrina o prodotto digitale? Due funzioni distinte in Telario"
date: 2026-08-21 07:30:00 +0200
last_modified_at: 2026-12-04 17:45:08 +0100
author: "Antonio Trento"
description: "Telario separa sito di presentazione ed editor di mockup. Il caso chiarisce quando servono elaborazione locale, persistenza o un backend."
keywords: ["sito vetrina vs prodotto digitale", "agenzia web senza backend", "app su misura vs wordpress", "prodotto digitale pmi", "form al posto del gestionale"]
image: /assets/images/posts/sito-vetrina-vs-prodotto-digitale.jpg
pillar: web-prodotto
related: [/it/blog/lanciare-prodotto-ai-white-label/, /it/blog/portale-b2b-clienti/]
---

Un sito di presentazione e uno strumento possono essere entrambi serviti come file statici. La differenza si vede in quello che l’utente riesce a fare. Ho costruito [Telario](https://antoniotrento.net/portfolio/telario/) per aprire mockup Balsamiq in formato .bmpr, consultarli e ricavarne materiale da usare. Il suo sito spiega il progetto. L’editor riceve un file, lo interpreta nel browser e permette di esportare il risultato.

Il caso è interessante per chi deve scegliere cosa farsi sviluppare. Per un catalogo o una pagina contatti, una buona vetrina può bastare. Se l’azione centrale è lavorare su un documento, il preventivo deve definire da dove arriva il dato, dove viene elaborato, come si conserva il risultato e chi può riaprirlo.

### Perché in Telario il documento resta nel browser

Un file .bmpr contiene un archivio SQLite. L’editor carica il motore sql.js tramite WebAssembly, apre l’archivio in memoria e legge pagine e risorse. L’interfaccia React e TypeScript costruisce il proprio modello e disegna i controlli in SVG. Questo rende possibile aprire, consultare e modificare una copia di lavoro senza inviare il documento a un servizio di conversione.

Il percorso da verificare è concreto: **scegli il file → leggi l’archivio locale → visualizza le pagine → esporta la vista o i dati**. In [Telario](https://github.com/telario/telario) questo passaggio mette in relazione i moduli di lettura, il modello, il renderer e il codice che produce i formati di uscita. Sito e applicazione hanno ruoli diversi anche se entrambi iniziano con una pagina nel browser.

### Lo stato in memoria ha un significato preciso

Finché la scheda resta aperta, l’editor mantiene il progetto e le operazioni che l’utente può annullare. Se serve un risultato da usare dopo, occorre esportarlo. SVG e PNG servono per condividere una vista, mentre Markdown e JSON recuperano rispettivamente testi e dati. Il salvataggio in formato .bmpr è sperimentale: quando quel formato è necessario, conservo l’originale e verifico la copia nello strumento destinatario.

Questi dettagli cambiano anche il criterio con cui fare un collaudo. Aprire una schermata dimostrativa dice che la pagina si carica. Aprire un progetto sintetico, modificare una voce e scaricare un SVG dice che il flusso ha prodotto qualcosa di utilizzabile. Riaprire una copia .bmpr è un’ulteriore verifica, perché richiede che un altro programma interpreti ancora il file come previsto.

### Quando aggiungerei un backend

Telario privilegia la sessione individuale e non offre un archivio condiviso nella demo online. Se il requisito diventasse passare un progetto da una persona all’altra mantenendo versioni, commenti e autorizzazioni, servirebbe uno stato condiviso e il progetto cambierebbe. Prima definirei chi ha il compito di caricare, approvare e recuperare il file. Poi sceglierei dove tenerlo e come verificare gli accessi.

Nel brief, descrivi quindi l’azione che chi prova il prodotto dovrà completare. Nel mio caso è stata «aprire un file ricevuto, vedere le schermate ed esportarne una». I requisiti di persistenza, autenticazione e collaborazione emergono dal percorso di utilizzo. Una vetrina ben realizzata e un piccolo editor possono essere entrambi i deliverable giusti, per compiti diversi.

Vedi anche la [guida a web e prodotto](/it/pillar/web-prodotto/) per distinguere progettazione della pagina, interfaccia e funzionamento del servizio.
