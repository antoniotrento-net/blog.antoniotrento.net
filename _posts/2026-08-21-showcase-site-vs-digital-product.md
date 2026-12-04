---
lang: en
permalink: /en/blog/showcase-site-vs-digital-product/
alt_url: /it/blog/sito-vetrina-vs-prodotto-digitale/
title: "Showcase website or digital product? Two distinct jobs in Telario"
date: 2026-08-21 07:30:00 +0200
last_modified_at: 2026-12-04 17:45:08 +0100
author: "Antonio Trento"
description: "Telario separates its showcase site from its mockup editor. The case shows when local processing, persistence or a backend is useful."
keywords: ["showcase site vs digital product", "web agency without backend", "custom app vs wordpress", "sme digital product", "form instead of software"]
image: /assets/images/posts/sito-vetrina-vs-prodotto-digitale.jpg
pillar: web-prodotto
related: [/en/blog/launch-white-label-ai-product/, /en/blog/b2b-customer-portal/]
---

A showcase site and a tool can both be served as static files. The difference is what the user can do. I built [Telario](https://antoniotrento.net/portfolio/telario/) to open Balsamiq mockups in .bmpr format, inspect them and extract material I could use. Its showcase site explains the project. The editor takes a file, interprets it in the browser and lets the user export the result.

This is worth considering when deciding what to build. For a catalog or contact page, a good showcase site may be enough. If the core action is to work on a document, the proposal should say where data comes from, where the application processes it, how the result is kept and who can reopen it.

### Why the document stays in the browser in Telario

A .bmpr file contains a SQLite archive. The editor loads sql.js through WebAssembly, opens the archive in memory and reads pages and assets. The React and TypeScript interface builds its own model and draws controls as SVG. This makes it possible to open, inspect and edit a working copy without sending the document to a conversion service.

The workflow can be tested directly: **choose the file → read the local archive → display the pages → export the view or data**. In [Telario](https://github.com/telario/telario), this connects the file reader, the model, the renderer and the code that generates the output formats. The showcase and the app have different jobs even though both start with a page in the browser.

### In-memory state means something specific

While the tab remains open, the editor holds the project and the operations the user can undo. To use the result later, the user exports it. SVG and PNG are for sharing a view. Markdown and JSON recover text and data respectively. Saving in .bmpr format is experimental. When that format is needed, I keep the original and verify the copy in the application that will receive it.

These details change the acceptance test. Opening a demo screen tells you the page loads. Opening a synthetic project, editing a label and downloading an SVG tells you the workflow produced something usable. Reopening a .bmpr copy is a further check because another application has to interpret the resulting file as intended.

### When I would add a backend

Telario is designed around the individual session and the online demo does not offer a shared archive. If users needed to pass a project among several people while retaining versions, comments and permissions, the project would need shared state. I would start by defining who can upload, approve and recover a file, then choose where to store it and how to verify access.

When writing the brief, describe the action people will be able to finish when they try the product. Mine was “open a file someone sent me, see the screens, and export one.” Persistence, authentication and collaboration requirements emerge from that workflow. A well-built showcase site and a small editor can both be the right deliverables for different jobs.

See also the [web and product guide](/en/pillar/web-ux-product/) for how page design, interface and service behavior fit together.
