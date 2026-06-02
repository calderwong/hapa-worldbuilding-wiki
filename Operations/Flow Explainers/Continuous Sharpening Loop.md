# Continuous Sharpening Loop

## Objective

Make every meaningful Hapa Second Brain query accountable. The system should know why it was accessed, what objective the agent or user had, which results helped, what downstream benefit came from the retrieval, and how the database should sharpen itself for the next query.

## Bruce Lee Operating Stance

Use what serves the objective. Drop what does not. Add the user's lived context, Hapa priorities, downstream benefit, and new relationships back into the system.

## Route Script

1. Agent or user -> Second Brain UI/API/CLI [API]: submits query, purpose, objective, Hapa priority, agent name, and user name.
2. Second Brain -> Retrieval Layer [DATA]: returns items, chunks, wiki maps, knowledge bodies, skills, and Hapa artifact evidence.
3. Retrieval Layer -> Continuous Sharpening Ledger [DATA]: opens a `sharpening_query_runs` record with `awaiting_feedback` status.
4. Second Brain -> Agent/User [UI/API]: returns the usefulness frame: absorb useful evidence, discard noise, add what becomes uniquely useful.
5. Agent/User -> Feedback Endpoint [API]: records fit, benefit, continuing benefit, improvements, created artifacts, and new connections.
6. Feedback Endpoint -> Sharpening Ledger [DATA]: closes the open run and persists feedback for later agents.
7. Later Agent -> Second Brain [API]: if the same agent/user has open runs, the response includes pending check-ins before another query silently piles on.

## Flow Card

- Verb: SHARPEN
- Type: Knowledge Feedback Loop
- Rank: Rare
- Grade: A
- Description: Turns datastore access into an accountable improvement cycle.
- Effect: Query results become source-grounded memory, downstream benefit records, and future improvement prompts.
- Risk: Agents may skip feedback or submit vague benefit notes; the UI keeps reminders compact and operational.
- Stats: impact 9, reliability 8, complexity 6, cost 3, speed 7, teaching 9

## Record Rule

- `sharpening_query_runs` remembers why the datastore was accessed and keeps the open state.
- `sharpening_connections` records retrieved items, skill applications, bodies of knowledge, and wiki maps surfaced by the query.
- `sharpening_feedback` records fit, benefit, continuing benefit, improvements, artifacts, and connections after downstream use.
- `continuous_sharpening_overview` gives agents the current ledger.

## Agent Contract

When querying `/api/context`, include `agent_name`, `user_name`, `purpose`, `objective`, and `hapa_priority`.

When the response includes `protocol.pending_feedback`, review prior open runs before treating the new answer as complete.

When the query creates value, call `POST /api/sharpening/feedback` with the fit score, useful evidence, discarded noise, added insight, downstream benefit, continuing benefit, and suggested improvements.
