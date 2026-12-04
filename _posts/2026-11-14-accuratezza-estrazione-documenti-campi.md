---
lang: it
permalink: /it/blog/accuratezza-estrazione-documenti-campi/
alt_url: /en/blog/document-extraction-field-accuracy/
title: "Come misurare l’accuratezza dell’estrazione documentale: il benchmark DataUnchain"
date: 2026-11-14 07:30:00 +0200
last_modified_at: 2026-12-04 17:45:08 +0100
author: "Antonio Trento"
description: "Come leggere un benchmark OCR campo per campo. DataUnchain mostra perché contare documenti falliti, tolleranze e revisioni prima di esportare."
keywords: ["accuratezza estrazione documenti campi", "field level accuracy ocr", "gold set fatture", "confusion importi", "human review soglia", "score pesato estrazione"]
image: /assets/images/posts/accuratezza-estrazione-documenti-campi.jpg
pillar: rag-documenti
related: [/it/blog/ocr-fattura-elettronica-accuratezza/, /it/blog/json-schema-tool-calling-iban/]
---

Se un sistema restituisce quasi sempre il totale corretto, ma ogni tanto consegna al gestionale il numero di documento sbagliato, il dato medio non ti dice quanto lavoro resterà in amministrazione. Quando ho misurato l’estrazione in [DataUnchain](https://antoniotrento.net/portfolio/dataunchain/), ho separato tre domande: quanti file vengono elaborati, quanti campi risultano corretti e quali dati possono essere esportati dopo il controllo.

### Parti dal denominatore

Il benchmark del prototipo locale ha usato **219 documenti sintetici**. Il corpus includeva documenti puliti e documenti degradati con rumore, rotazioni e timbri. Perciò il test è ripetibile, ma per stimare il comportamento sui documenti di un’azienda serve anche un campione delle sue scansioni, dei suoi fornitori e dei suoi formati.

Nel report, classificazione e numero di riferimento hanno 206 documenti come denominatore. Gli altri 13 erano estratti conto che il backend del modello non è riuscito a elaborare nella configurazione provata. Sono finiti in revisione. Se mostro solo i 206 elaborati, chi legge perde un pezzo importante del carico operativo.

| Dato misurato | Esito del benchmark | Denominatore |
| --- | --- | --- |
| Tipo di documento corretto | 206/206 | Documenti elaborati |
| Numero di riferimento corretto | 199/206 | Documenti elaborati |
| Totale fattura entro €0,50 dal valore atteso | 94/94 | Fatture valutate |
| Lordo in busta paga entro €0,50 | 19/35 | Buste paga valutate |
| Documenti inviati in revisione per errore di elaborazione | 13/219 | Tutto il corpus |

I due importi richiedono la tolleranza indicata: quel 94/94 dice che ogni valore valutato era entro cinquanta centesimi dal riferimento. Se il gestionale richiede corrispondenza al centesimo, va misurata anche quella. Per un identificativo userei un confronto esatto dopo una normalizzazione concordata con chi importa i dati. Un prefisso o uno zero iniziale possono far parte della chiave.

### Un valore plausibile può appartenere al campo sbagliato

Nel test, il netto è stato individuato in tutte le 35 buste paga valutate. Il lordo è riuscito in 19. Il problema annotato riguarda il riconoscimento delle diverse etichette: una cifra può essere leggibile e appartenere comunque a una voce diversa da quella richiesta. Un controllo del formato numerico, da solo, la lascerebbe passare.

È il motivo per cui nei risultati distinguo **campo mancante**, **valore diverso** ed **errore di elaborazione**. Al primo posso rispondere aggiungendo esempi di etichette al set di test. Al secondo serve rivedere il valore di riferimento e la regola di confronto. L’ultimo richiede una procedura per riaprire il documento o passarlo a chi lo può verificare.

### Misura anche ciò che succede dopo l’estrazione

Nel flusso DataUnchain attuale, DDT e packing list passano da una coda di revisione. Il CSV gestionale si genera a partire dalla revisione approvata. Il benchmark citato descrive il prototipo e il suo corpus, mentre il flusso attuale mostra dove collocare il controllo prima che il dato venga riutilizzato.

Per il primo lotto di un nuovo fornitore preparo una tabella con il campo, la tolleranza, il numero di valori corretti e il numero di documenti che hanno chiesto una correzione. A parte conto quelli che il sistema non ha elaborato. Quando la squadra corregge un numero documento, il test successivo include quel formato: il caso che ha richiesto lavoro diventa parte del controllo.

In fase di scelta, chiedi quindi lo stesso report sui tuoi documenti e separa i campi usati per contabilizzare o riconciliare da quelli descrittivi. Il criterio operativo è sapere quali informazioni possono entrare nel gestionale e quanto lavoro serve a chiudere quelle in attesa.

Per approfondire la distinzione tra lettura e verifica, vedi [cosa misurare nell’OCR delle fatture](/it/blog/ocr-fattura-elettronica-accuratezza/).
