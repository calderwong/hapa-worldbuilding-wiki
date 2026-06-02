import json, re, os, hashlib, sqlite3
from pathlib import Path
from collections import Counter, defaultdict

WIKI=Path('$HAPA_WIKI_ROOT')
RAW=WIKI/'Raw/hapa-dev-proto-card-snapshot'
JSONL=RAW/'hypercore_cards.jsonl'
DB=Path('$HAPA_HOME/Library/Application Support/hapa-ag/persistence.db')
OUT=WIKI/'Cards/Hapa Dev Proto Cards'
CARD_DIR=OUT/'Cards'
TOPIC_DIR=OUT/'Topics'
RUN_DIR=OUT/'Runs'
for d in [OUT,CARD_DIR,TOPIC_DIR,RUN_DIR,RAW]: d.mkdir(parents=True, exist_ok=True)

def slug(s):
    s=(s or 'untitled').strip().lower()
    s=re.sub(r'[’\']','',s)
    s=re.sub(r'[^a-z0-9]+','-',s).strip('-')
    return (s[:90] or 'untitled')

def esc(s):
    return (s or '').replace('---','—--')

def one_line(s,n=240):
    return re.sub(r'\s+',' ',s or '').strip()[:n]

def yaml_str(s):
    return json.dumps(s or '', ensure_ascii=False)

def wikilink(path, label=None):
    # Obsidian-ish link without extension, relative-ish by title works enough
    stem=Path(path).with_suffix('').name
    return f'[[{stem}{("|"+label) if label else ""}]]'

# broad topic taxonomy: term -> (topic page, reason)
TOPICS={
 'Wormhole': ['wormhole','ingestion','ingest','source','chunk','raw exhaust','transmute'],
 'Card System': ['card','cards','deck','card-set','name-card','atomic memory'],
 'Sovereign Memory / Roll the Tapes': ['memory','roll the tapes','archive','provenance','truth','anti-gaslighting','ledger'],
 'Phamiliars / Companions': ['phamiliar','companion','pet','familiar','thor','leo','blue','aethel','spot','mimi','tom'],
 'Hapa Protocol': ['hapa protocol','hapa','partnership os','protocol'],
 'Apple Silicon / Singularity': ['apple silicon','m3 ultra','m4','metal','swift','amx','npu','gpu','unified memory','mlx','singularity','dragon glass'],
 'Janus / World Simulation': ['janus','world','simulation','physics','manifold','holodeck','game engine','spatial'],
 'Agent Operations / Overwatch': ['overwatch','agent','agents','operator','workflow','task','registry','telemetry'],
 'Trust / Keys / Crypto': ['key','keys','crypto','signature','trust','auth','sovereign identity'],
 'Cymatica / Media Generation': ['video','image','media','avatar','trellis','generation','scene','asset'],
 'Anvil / Forge': ['anvil','forge','forging','hammer','thor-sort','hell week','hellweek'],
 'Education / Wontessori': ['wontessori','school','learning','curriculum','education','litrpg'],
 'Governance / Axioms': ['axiom','doctrine','rule','governance','law','constitution','protocol'],
 'Interface / Spaceship': ['interface','desktop','spaceship','carrack','cockpit','ui','nexus'],
}
NODE_LINKS={
 'Wormhole': 'Nodes/Proposed/Wormhole-Ingestion-Node.md',
 'Card System': 'Nodes/Proposed/Card-Library-Node.md',
 'Sovereign Memory / Roll the Tapes': 'Nodes/Proposed/Roll-The-Tapes-Node.md',
 'Phamiliars / Companions': 'Nodes/Proposed/Phamiliars-Companion-Node.md',
 'Hapa Protocol': 'Names/Hapa Protocol.md',
 'Apple Silicon / Singularity': 'Nodes/Proposed/Silicon-Nexus-Node.md',
 'Janus / World Simulation': 'Nodes/Existing/hapa-janus-world-node.md',
 'Agent Operations / Overwatch': 'Nodes/Proposed/Overwatch-Node.md',
 'Trust / Keys / Crypto': 'Nodes/Existing/hapa-keys-node.md',
 'Cymatica / Media Generation': 'Nodes/Proposed/Media-Generation-Node.md',
 'Anvil / Forge': 'Nodes/Existing/hapa-anvil-node.md',
 'Education / Wontessori': 'Canon/World Bible.md',
 'Governance / Axioms': 'Systems/Mechanics Glossary.md',
 'Interface / Spaceship': 'Nodes/Existing/hapa-spaceship-desktop-hijack.md',
}

def classify(text):
    low=text.lower(); hits=[]
    for topic, terms in TOPICS.items():
        score=sum(low.count(t) for t in terms)
        if score: hits.append((topic,score))
    hits.sort(key=lambda x:x[1], reverse=True)
    return [h[0] for h in hits[:5]] or ['Unclassified']

records=[]
with open(JSONL) as f:
    for line in f:
        o=json.loads(line); c=o.get('card')
        if not c: continue
        cd=c.get('cardData') or {}
        name=cd.get('name') or c.get('cardId')
        lore=cd.get('lore') or ''
        skills=cd.get('skills') or []
        blob=(c.get('blob') or {}).get('text') or ''
        text=' '.join([name,lore,blob,' '.join((s.get('name','')+' '+s.get('description','')) for s in skills), c.get('leoContext',{}).get('summary','')])
        topics=classify(text)
        records.append({**o,'card':c,'name':name,'lore':lore,'skills':skills,'blob':blob,'topics':topics,'type':(cd.get('stats') or {}).get('type') or 'Unsorted','level':(cd.get('stats') or {}).get('level'), 'runId':c.get('runId'), 'parentArtifact':(c.get('parentArtifact') or {}).get('name'), 'state':c.get('state')})

# SQLite projection inventory
conn=sqlite3.connect(DB); conn.row_factory=sqlite3.Row
sql_cards=[dict(r) for r in conn.execute("select id,type,media_kind,core_name,name,tier,hellweek_run_id,parent_id,created_at,updated_at,metadata_json,is_deleted from cards order by created_at")]
conn.close()

# ID maps and retrieval manifest
manifest=[]; by_topic=defaultdict(list); by_run=defaultdict(list); by_type=defaultdict(list); by_parent=defaultdict(list)
for r in records:
    c=r['card']; cid=c['cardId']; title=r['name']; fn=f"{slug(title)}-{cid}.md"
    r['wiki_path']=str(CARD_DIR/fn)
    retrieval={
        'card_id': cid,
        'wiki_path': str(Path('Cards/Hapa Dev Proto Cards/Cards')/fn),
        'source_repo': '$HAPA_DEV_PROTO_ROOT',
        'sqlite_db': '$HAPA_HOME/Library/Application Support/hapa-ag/persistence.db',
        'sqlite_table': 'cards',
        'sqlite_id': cid,
        'hypercore_storage_live': f"$HAPA_HOME/Library/Application Support/hapa-ag/storage/{r['coreName']}",
        'hypercore_snapshot': str(Path('Raw/hapa-dev-proto-card-snapshot/storage_snapshot_20260519')/r['coreName']),
        'core_name': r['coreName'],
        'core_key': r.get('coreKey'),
        'discovery_key': r.get('discoveryKey'),
        'latest_record_type': 'card-state',
        'app_retrieval_hint': f"p2pRead('{r['coreName']}') then select the latest JSON record where type == 'card-state' and card.cardId == '{cid}'"
    }
    manifest.append({**retrieval,'name':title,'topics':r['topics'],'type':r['type'],'run_id':r['runId'],'state':r['state']})
    for t in r['topics']: by_topic[t].append(r)
    by_run[r['runId']].append(r); by_type[r['type']].append(r); by_parent[r['parentArtifact']].append(r)

# write per-card pages for all real hypercore cards
for r in records:
    c=r['card']; cd=c.get('cardData') or {}; cid=c['cardId']
    title=r['name']; skills=r['skills']
    retrieval_id=f"hapa-dev-proto:hypercore:{r['coreName']}:{cid}"
    topic_links=', '.join(f'[[{slug(t)}|{t}]]' for t in r['topics'])
    skill_md='\n'.join([f"- {s.get('name','Unnamed')} ({s.get('type','')}) — {s.get('description','')}" for s in skills]) or '- No generated skills recorded.'
    obj_md=json.dumps({
        'cardId': cid, 'coreName': r['coreName'], 'coreKey': r.get('coreKey'), 'discoveryKey': r.get('discoveryKey'),
        'runId': r['runId'], 'state': r['state'], 'parentArtifact': c.get('parentArtifact'), 'createdAt': c.get('createdAt'), 'updatedAt': c.get('updatedAt')
    }, ensure_ascii=False, indent=2)
    content=f"""---
title: {yaml_str(title)}
type: hapa_dev_proto_card
card_id: {yaml_str(cid)}
retrieval_id: {yaml_str(retrieval_id)}
core_name: {yaml_str(r['coreName'])}
core_key: {yaml_str(r.get('coreKey'))}
discovery_key: {yaml_str(r.get('discoveryKey'))}
run_id: {yaml_str(r['runId'])}
state: {yaml_str(r['state'])}
card_type: {yaml_str(r['type'])}
parent_artifact: {yaml_str(r['parentArtifact'])}
topics: {json.dumps(r['topics'], ensure_ascii=False)}
source: hapa-dev-proto hypercore + SQLite projection
---

# {title}

Retrieval ID: `{retrieval_id}`

App retrieval pointer:

- SQLite projection: `$HAPA_HOME/Library/Application Support/hapa-ag/persistence.db`, table `cards`, id `{cid}`
- Live Hypercore storage: `$HAPA_HOME/Library/Application Support/hapa-ag/storage/{r['coreName']}`
- Hypercore core key: `{r.get('coreKey')}`
- Discovery key: `{r.get('discoveryKey')}`
- Retrieval logic: `p2pRead('{r['coreName']}')`, parse JSON records, use latest record with `type === "card-state"` and `card.cardId === "{cid}"`.

Topics: {topic_links}

Related node anchor: {', '.join(wikilink(NODE_LINKS[t], t) for t in r['topics'] if t in NODE_LINKS)}

## Why this card matters

This card is part of the Hapa Dev Proto card-forging run. It captures a unit of canon, design logic, operational wisdom, or test-run residue from the period when Hapa nodes and supporting systems were being built. It is useful as a retrieval object because it preserves not only a name and lore surface, but also parent artifact, run lineage, generated skills, state transitions, and a Hypercore pointer that an app can dereference later.

## Lore

{esc(r['lore']) or 'No generated lore field recorded in the latest card state.'}

## Skills / capabilities encoded

{skill_md}

## Source blob preview

{esc(one_line(r['blob'], 1200))}

## Lineage metadata

```json
{obj_md}
```
"""
    Path(r['wiki_path']).write_text(content)

# topic pages
for topic, items in sorted(by_topic.items(), key=lambda kv: (-len(kv[1]), kv[0])):
    top=items[:80]
    counts=Counter(i['type'] for i in items)
    runs=Counter(i['runId'] for i in items)
    lines='\n'.join(f"- [[{Path(i['wiki_path']).stem}|{i['name']}]] — {i['type']}, {i['state']}, run `{i['runId']}`. {one_line(i['lore'],180)}" for i in top)
    node=NODE_LINKS.get(topic)
    content=f"""---
title: {yaml_str(topic + ' Cards')}
type: hapa_dev_proto_card_topic
topic: {yaml_str(topic)}
card_count: {len(items)}
---

# {topic} Cards

Linked node/page: {wikilink(node, topic) if node else 'No fixed node anchor yet.'}

Purpose: this page collects Hapa Dev Proto cards that elaborate `{topic}` as canon, implementation logic, lore, test residue, and/or future app retrieval material.

Why useful: these cards can become a RAG/vector slice for apps that need to answer “what did we already decide or imagine about {topic}?” without flattening every card into the main canon pages.

Card types: {', '.join(f'{k}: {v}' for k,v in counts.most_common())}

Major runs: {', '.join(f'{k}: {v}' for k,v in runs.most_common(8))}

## Representative cards

{lines}

## App retrieval pattern

Use `Raw/hapa-dev-proto-card-snapshot/hapa_dev_proto_card_manifest.json` and filter `topics` contains `{topic}`. The manifest gives SQLite ids, Hypercore core names, core keys, and wiki paths.
"""
    (TOPIC_DIR/(slug(topic)+'.md')).write_text(content)

# run pages
for run, items in sorted(by_run.items(), key=lambda kv: -len(kv[1])):
    if not run: continue
    parents=Counter(i['parentArtifact'] for i in items)
    topics=Counter(t for i in items for t in i['topics'])
    types=Counter(i['type'] for i in items)
    lines='\n'.join(f"- [[{Path(i['wiki_path']).stem}|{i['name']}]] — {i['type']}; topics: {', '.join(i['topics'][:3])}" for i in items[:120])
    content=f"""---
title: {yaml_str('Run ' + run)}
type: hapa_dev_proto_card_run
run_id: {yaml_str(run)}
card_count: {len(items)}
---

# Run {run}

Parent artifacts: {', '.join(f'{k}: {v}' for k,v in parents.most_common())}

Dominant topics: {', '.join(f'{k}: {v}' for k,v in topics.most_common(12))}

Card types: {', '.join(f'{k}: {v}' for k,v in types.most_common())}

## Cards

{lines}
"""
    (RUN_DIR/(slug(run)+'.md')).write_text(content)

# index and synthesis pages
topic_table='\n'.join(f"- [[{slug(t)}|{t}]] — {len(items)} cards. Linked anchor: {wikilink(NODE_LINKS[t], t) if t in NODE_LINKS else 'none'}" for t,items in sorted(by_topic.items(), key=lambda kv:-len(kv[1])))
type_table='\n'.join(f"- {k}: {len(v)}" for k,v in sorted(by_type.items(), key=lambda kv:-len(kv[1]))[:40])
run_table='\n'.join(f"- [[{slug(k)}|{k}]] — {len(v)} cards; parents: {', '.join(f'{a} ({c})' for a,c in Counter(i['parentArtifact'] for i in v).most_common(3))}" for k,v in sorted(by_run.items(), key=lambda kv:-len(kv[1])) if k)
index=f"""---
title: Hapa Dev Proto Card Vector Index
type: card_vector_index
source_repo: $HAPA_DEV_PROTO_ROOT
sqlite_db: $HAPA_HOME/Library/Application Support/hapa-ag/persistence.db
hypercore_storage: $HAPA_HOME/Library/Application Support/hapa-ag/storage
hypercore_snapshot: Raw/hapa-dev-proto-card-snapshot/storage_snapshot_20260519
hypercore_cards_extracted: {len(records)}
sqlite_projection_cards: {len(sql_cards)}
---

# Hapa Dev Proto Card Vector Index

This is the wiki vector for the cards created inside `hapa-dev-proto`.

## What exists

- SQLite projection cards: {len(sql_cards)} rows in `persistence.db.cards`.
- Hypercore card-state cards extracted: {len(records)} latest card states.
- Card-library index records: see `Raw/hapa-dev-proto-card-snapshot/card_library_records.jsonl`.
- Retrieval manifest: `Raw/hapa-dev-proto-card-snapshot/hapa_dev_proto_card_manifest.json`.
- Per-card pages: `Cards/Hapa Dev Proto Cards/Cards/`.
- Topic pages: `Cards/Hapa Dev Proto Cards/Topics/`.
- Run pages: `Cards/Hapa Dev Proto Cards/Runs/`.

## Where the cards live

The live app stores cards in two layers:

1. Hypercore source of truth: `$HAPA_HOME/Library/Application Support/hapa-ag/storage`.
2. SQLite projection/cache: `$HAPA_HOME/Library/Application Support/hapa-ag/persistence.db`.

The code path is defined in `hapa-dev-proto/electron/p2p.ts`, `electron/cardManager.ts`, `electron/persistence.ts`, and `electron/SqliteAdapter.ts`. `cardManager.persistCard()` writes each Hell Week card to a named Hypercore `hell-week-card-${{cardId}}`; `appendToCore()` projects `card-library` index updates into SQLite; `SqliteAdapter` maintains the cards table and FTS table.

Important implementation note: the live Electron process had Hypercore RocksDB locks open, so I created a local snapshot under the wiki raw folder and removed copied `CORESTORE` device guard files from the snapshot only. The live card store was not modified.

## Topic slices

{topic_table}

## Card type distribution

{type_table}

## Forge/run slices

{run_table}

## Why this vector is useful

This vector turns the Hapa Dev Proto card runs into navigable memory. The cards are not just decorative: they encode system laws, constraints, failure lessons, node design ideas, lore metaphors, companion identities, and app architecture proposals. For future apps, this gives a stable bridge between wiki pages, SQLite ids, Hypercore core names/keys, and retrieval queries.
"""
(OUT/'Index.md').write_text(index)

# Operational synthesis
synthesis=f"""---
title: Hapa Dev Proto Cards - Operational Synthesis
type: synthesis
---

# Hapa Dev Proto Cards - Operational Synthesis

## Core observation

The Hapa Dev Proto card corpus is a forge log. It captures the transformation of raw conversations and build attempts into card-shaped operational concepts. The strongest logic pattern is:

Raw artifact → Leo context → blob chunks → Thor sorting → card lore/skills/stats → Hypercore card ledger → card-library index → SQLite projection → future RAG/wiki retrieval.

This makes the cards useful as both canon and engineering telemetry. They are evidence of what the system believed it was building while the nodes were being created.

## Main connection points

1. Wormhole and Cards are inseparable. Wormhole supplies source ingestion; Cards are the compressed, navigable memory units.
2. Roll the Tapes is the accountability layer. Hypercore card ledgers preserve lineage, timestamps, parent artifacts, and state transitions.
3. Phamiliars emerge as named operators inside the card process: Thor sorts/forges, Leo contextualizes, Blue/Aethel/others become identity-bearing retrieval surfaces.
4. Silicon Nexus / Singularity cards encode the hardware thesis: Apple Silicon unified memory, AMX, Metal, MLX, NPU/GPU/CPU co-design.
5. The Anvil/Forge metaphor is operational, not only lore. The card lifecycle is a literal forging pipeline with quests, states, and generated capabilities.
6. Janus and Cymatica connect to the world-simulation/media layer: cards become prompts, mechanics, lore atoms, and scene/asset seeds.
7. Agent Registry, Telemetry, Open Tasks, Keys, and Crypto are the missing operational mesh around card execution: who made a card, which agent acted, what task it satisfied, which trust boundary applies.

## Highest-value app behaviors enabled by the manifest

- Load all cards for a topic slice, e.g. `Apple Silicon / Singularity`, by filtering manifest topics.
- Retrieve authoritative card state by Hypercore `core_name` and `core_key`.
- Use SQLite for fast search and Hypercore for source-of-truth recovery.
- Link a node page to cards that explain its reasoning, constraints, and lore.
- Promote selected cards into canonical pages while leaving raw/test-run cards as provenance.

## Priority promotion queues

- Promote to Canon: cards about Hapa Protocol, Partnership OS, sovereign memory, Name-Card, Roll the Tapes, Phamiliars.
- Promote to Systems: cards about Wormhole, Card Library, Hypercore, SQLite projection, Anvil, Agent Registry, Telemetry, Keys/Crypto.
- Promote to Worldbuilding: cards about Thor, Leo, Blue, Aethel, the Architect, Singularity, Dragon Glass, Janus, Carrack, Council/Five motifs.
- Keep as Test/Provenance: video/image placeholder cards, empty projection rows, incomplete blob-state cards.
"""
(OUT/'Operational Synthesis.md').write_text(synthesis)

# sqlite projection inventory md
sqlite_counts=Counter((r.get('type'), r.get('media_kind')) for r in sql_cards)
sqlite_md='\n'.join(f"- {k[0] or 'null'} / {k[1] or 'null'}: {v}" for k,v in sqlite_counts.most_common(40))
(OUT/'SQLite and Hypercore Storage Map.md').write_text(f"""---
title: SQLite and Hypercore Storage Map
type: storage_map
---

# SQLite and Hypercore Storage Map

Live storage:

- Repo: `$HAPA_DEV_PROTO_ROOT`
- Electron user data: `$HAPA_HOME/Library/Application Support/hapa-ag`
- Hypercore storage: `$HAPA_HOME/Library/Application Support/hapa-ag/storage`
- SQLite projection: `$HAPA_HOME/Library/Application Support/hapa-ag/persistence.db`
- Snapshot used for extraction: `$HAPA_WIKI_ROOT/Raw/hapa-dev-proto-card-snapshot/storage_snapshot_20260519`

SQLite rows: {len(sql_cards)}
Hypercore latest card states: {len(records)}

## SQLite projection counts

{sqlite_md}

## Retrieval contract for future app

For fast UI/search, query SQLite `cards` and/or `card_fts`. For authoritative state, read the Hypercore named by `core_name` or `hell-week-card-${{card_id}}`, parse JSON records, and choose the latest `card-state` event.

The generated manifest file gives a direct bridge:

`Raw/hapa-dev-proto-card-snapshot/hapa_dev_proto_card_manifest.json`
""")

# manifests and graph
(RAW/'hapa_dev_proto_card_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2))
(RAW/'sqlite_projection_cards.json').write_text(json.dumps(sql_cards, ensure_ascii=False, indent=2))

nodes=[]; edges=[]
for t,items in by_topic.items(): nodes.append({'id':'topic:'+t,'label':t,'type':'card_topic','count':len(items)})
for r in records:
    cid='card:'+r['card']['cardId']; nodes.append({'id':cid,'label':r['name'],'type':'hapa_dev_proto_card','card_type':r['type']})
    for t in r['topics']: edges.append({'from':cid,'to':'topic:'+t,'relation':'classified_as'})
    if r['runId']: edges.append({'from':cid,'to':'run:'+r['runId'],'relation':'created_in_run'})
for run,items in by_run.items():
    if run: nodes.append({'id':'run:'+run,'label':run,'type':'card_run','count':len(items)})
(RAW/'hapa_dev_proto_cards_graph_seed.json').write_text(json.dumps({'nodes':nodes,'edges':edges}, ensure_ascii=False, indent=2))

# append link sections to selected existing wiki pages
updates={
 'Nodes/Existing/hapa-dev-proto.md': ['Card System','Anvil / Forge','Agent Operations / Overwatch','Sovereign Memory / Roll the Tapes'],
 'Nodes/Proposed/Card-Library-Node.md': ['Card System','Anvil / Forge'],
 'Nodes/Proposed/Wormhole-Ingestion-Node.md': ['Wormhole','Card System'],
 'Nodes/Proposed/Roll-The-Tapes-Node.md': ['Sovereign Memory / Roll the Tapes','Card System'],
 'Nodes/Proposed/Phamiliars-Companion-Node.md': ['Phamiliars / Companions','Card System'],
 'Nodes/Proposed/Silicon-Nexus-Node.md': ['Apple Silicon / Singularity','Janus / World Simulation'],
 'Nodes/Existing/hapa-janus-world-node.md': ['Janus / World Simulation','Apple Silicon / Singularity'],
 'Nodes/Existing/hapa-anvil-node.md': ['Anvil / Forge','Governance / Axioms'],
 'Nodes/Proposed/Overwatch-Node.md': ['Agent Operations / Overwatch','Sovereign Memory / Roll the Tapes'],
 'Systems/Taxonomy v2.md': ['Card System','Wormhole','Sovereign Memory / Roll the Tapes','Phamiliars / Companions'],
 'Cards/Index of Cards.md': ['Card System','Hapa Protocol','Governance / Axioms'],
 'Development/Desktop Repository Node Scan Synthesis.md': ['Agent Operations / Overwatch','Card System','Wormhole'],
}
marker='<!-- HAPA_DEV_PROTO_CARD_VECTOR_LINKS -->'
for rel, topics in updates.items():
    p=WIKI/rel
    if not p.exists(): continue
    txt=p.read_text()
    links='\n'.join(f"- [[{slug(t)}|{t} Cards]] — {len(by_topic.get(t,[]))} linked Hapa Dev Proto cards. Useful because these cards preserve the operational logic, lore, and retrieval handles behind this page's node/function." for t in topics)
    section=f"\n\n{marker}\n## Hapa Dev Proto card-vector links\n\n{links}\n\nSee also: [[Index|Hapa Dev Proto Card Vector Index]] and [[Operational Synthesis|Hapa Dev Proto Cards - Operational Synthesis]].\n"
    if marker in txt:
        txt=txt.split(marker)[0].rstrip()+section
    else:
        txt=txt.rstrip()+section
    p.write_text(txt)

print(json.dumps({'hypercore_card_pages':len(records),'sqlite_projection_cards':len(sql_cards),'topics':{k:len(v) for k,v in by_topic.items()},'out':str(OUT)}, indent=2))
