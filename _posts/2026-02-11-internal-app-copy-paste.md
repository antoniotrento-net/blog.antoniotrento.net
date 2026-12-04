---
lang: en
permalink: /en/blog/internal-app-copy-paste/
alt_url: /it/blog/app-interna-aziendale-copia-incolla/
title: "Reduce copy and paste between Excel and CRM: what I built with Nesso"
date: 2026-02-11 07:30:00 +0200
last_modified_at: 2026-12-04 17:45:08 +0100
author: "Antonio Trento"
description: "A practical internal app example. Nesso uses previews and field rules to synchronize data between Excel and EspoCRM."
keywords: ["internal business app copy paste", "custom operations software", "data entry automation", "admin hours cost", "internal tool ux"]
image: /assets/images/posts/app-interna-aziendale-copia-incolla.jpg
pillar: app-interne
related: [/en/blog/owner-dashboard/]
---

A salesperson updates a note in the CRM. The next day someone uploads the full customer spreadsheet, and the note disappears because the ERP never received it. This is the kind of problem I addressed in [Nesso](https://antoniotrento.net/portfolio/nesso/), my integration engine for EspoCRM. The repetitive transfer is the work to automate. Deciding which value takes precedence remains a business rule.

### Start with a workflow someone can check

My example uses a CSV exported periodically from an ERP. It contains a customer code, company name, town and note. EspoCRM is where the salesperson keeps the note up to date. A stable customer code lets the integration match the same account across runs. When different companies reuse a code, I can form the key from company and customer code. Matching by name would make harmless spelling differences and duplicate names a problem.

This sample row is made up to illustrate the behavior:

```csv
company,customer_code,company_name,town,note
DEMO,AC01,Example Workshop,,Note from the ERP
```

For each column, I decide what happens when the source and the CRM differ. For the town, the company can give the ERP authority and let a blank cell clear the field. For the note, maintained by sales in EspoCRM, the configuration preserves the existing value and records the difference for review. When the contents are identical, the record can be recognized as unchanged.

### A blank cell and a missing customer are different cases

I separated these cases in the project. A blank cell affects one property of a record that is present in the file. A missing row could mean an inactive customer, a partial file or an export for the wrong company. Missing records therefore have their own rules, and the first closure requires confirmation. When the entity supports status management, closing the record keeps it in the history.

Before activating a workflow, I preview a new row, a changed row, an unchanged one and a case that requires review. A dry run lets me inspect the expected effect without writing to EspoCRM. The activity log records outcomes and errors so I can see what held up a row. In the project, I separated this from configuring the connection so that one connection can support workflows with different rules.

### How to tell whether the app actually reduced the work

I would watch an entire cycle with the person who currently copies the data: receiving the file, checking it, updating records and dealing with exceptions. Include the time spent correcting records and looking up whether the previous import succeeded. If the app transfers the rows but makes the operator open two screens for every row, it has moved the work.

The [Nesso repository](https://github.com/nessocrm/nessocrm) includes the Meridia Group demo, with synthetic records and documents. It is an environment for trying out the rules and preview before connecting a company CRM. The first goal is to see that a note stays in place, a town changes when it should and an ambiguous row stays visible to the person responsible.

The [guide to internal apps](/en/pillar/internal-apps/) covers other internal workflows.
