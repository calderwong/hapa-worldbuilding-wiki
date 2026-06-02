---
title: Hapa Wiki Ops Protocol
type: protocol
status: active
tags: [wiki, versioning, comments, agents, protocol]
---
# Hapa Wiki Ops Protocol

The Hapa Wiki uses markdown files as the canonical source of truth, with `Raw/WikiOps/wiki-ops.sqlite` as the protocol log for comments, page versions, categories, and edit operations.

## Comment Types
- `open-question`: needs a human or agent response.
- `helpful-append`: useful material that may become page text.
- `canon-risk`: possible lore or continuity conflict.
- `source-needed`: needs a citation, artifact link, or attribution.
- `continuity`: cross-page relation or reconciliation note.
- `agent-task`: actionable future agent work.

Humans and agents may add new categories with rules metadata through the UI, CLI, or API.

## Versioning Rule
Every append, update, or restore writes through Wiki Ops. The system snapshots the prior markdown content and stores the new version with actor, author, message, hash, and operation id.

## CLI
```bash
npm run wikiops:init
npm run wikiops:comment -- --slug README --category open-question --body "What should be clarified?"
npm run wikiops:append -- --slug README --heading "Agent note" --body "New material."
npm run wikiops:serve
```

## HTTP API
Start with `npm run wikiops:serve`. Default URL: `http://127.0.0.1:8767`.

- `GET /api/status`
- `GET /api/page?slug=README`
- `PUT /api/page` with `{ "slug", "content", "message" }`
- `POST /api/page/append` with `{ "slug", "body", "heading" }`
- `GET /api/comments?slug=README`
- `POST /api/comments`
- `PATCH /api/comments/:id`
- `GET /api/versions?slug=README`
- `POST /api/versions/:id/restore`

## MassiveHistory References
MassiveHistory chunks use stable references like `mh:0001` and wiki slugs like `MassiveHistory/Chunks/mh-0001-p0001-0044`. Comment directly on chunk pages when a lore, canon, or source issue needs future attention.
