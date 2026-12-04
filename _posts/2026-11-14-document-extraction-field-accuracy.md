---
lang: en
permalink: /en/blog/document-extraction-field-accuracy/
alt_url: /it/blog/accuratezza-estrazione-documenti-campi/
title: "How to measure document extraction accuracy: the DataUnchain benchmark"
date: 2026-11-14 07:30:00 +0200
last_modified_at: 2026-12-04 17:45:08 +0100
author: "Antonio Trento"
description: "How to read an OCR benchmark field by field. DataUnchain shows why failed documents, tolerances and review matter before export."
keywords: ["document extraction field accuracy", "field level accuracy ocr", "invoice gold set", "amount confusion", "human review threshold", "weighted extraction score"]
image: /assets/images/posts/accuratezza-estrazione-documenti-campi.jpg
pillar: rag-documenti
related: [/en/blog/company-pdf-search/, /en/blog/imap-pec-invoice-agent/]
---

A system can extract the correct total almost every time and still send the wrong document number to your ERP. Average accuracy tells you little about how much work is left for the accounts team. When I measured extraction in [DataUnchain](https://antoniotrento.net/portfolio/dataunchain/), I separated three questions: how many files get processed, how many fields come out correctly and which values can be exported after review.

### Start with the denominator

The local prototype was benchmarked on **219 synthetic documents**. The corpus included clean files and files degraded with noise, rotation and stamps. That makes the test repeatable. To estimate performance on a company's documents, I would also use a sample of its scans, suppliers and formats.

In the report, document classification and reference number have a denominator of 206. The other 13 were bank statements the model backend could not process in the configuration tested. They went to review. Reporting only the 206 processed documents hides part of the actual workload.

| Metric | Benchmark result | Denominator |
| --- | --- | --- |
| Correct document type | 206/206 | Processed documents |
| Correct reference number | 199/206 | Processed documents |
| Invoice total within €0.50 of the expected value | 94/94 | Invoices evaluated |
| Gross payroll amount within €0.50 | 19/35 | Payslips evaluated |
| Documents sent to review after a processing failure | 13/219 | Entire corpus |

The two amounts depend on the stated tolerance. That 94/94 means each evaluated value was within fifty cents of the reference. If your ERP needs an exact match to the cent, measure that too. For identifiers, I would compare exact values after agreeing on normalization with the people who import the data. A prefix or a leading zero may be part of the key.

### A plausible value can belong to the wrong field

In the test, net pay was identified in all 35 payslips evaluated. Gross pay was identified correctly in 19. The issue noted in the report was recognizing the different labels used on payslips. A number can be legible and still come from a different line than the one you need. A numeric format check alone would let it through.

This is why I distinguish **missing field**, **different value** and **processing failure** in the results. For a missing field, I can add examples of labels to the test set. For a different value, I need to review the reference and the comparison rule. A processing failure calls for a way to reopen the document or pass it to someone who can check it.

### Measure what happens after extraction

In the current DataUnchain workflow, delivery notes and packing lists go through a review queue. The ERP CSV is generated from the approved revision. The benchmark above describes the prototype and its corpus. The current workflow illustrates where to put the check before anyone uses the extracted data downstream.

For the first batch from a new supplier, I prepare a table with the field, its tolerance, the count of correct values and the number of documents that needed a correction. I count the documents the system could not process separately. When the team corrects a document number, that format goes into the next test. The case that required work becomes part of the evaluation.

When choosing a system, ask for the same report on your own documents. Separate fields used for posting or reconciliation from descriptive ones. The practical question is which values can go into the ERP and how much work it takes to clear the rest.
