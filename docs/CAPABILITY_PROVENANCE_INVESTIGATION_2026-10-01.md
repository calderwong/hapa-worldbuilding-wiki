# Capability provenance investigation — 2026-10-01

Status: retained output/consumer trace verified; original generator not recovered.

The retained manifest has 114 node-capability rows; graph has
365 nodes and 852 edges. Three representative
outputs traced: Keys trust, Janus game/spatial, proposed Silicon Nexus inference.
Manifest rows name profile_path, node_page, source_path and Card IDs; each sampled
profile points to that same node page. This verifies navigation lineage only.
No generator path, revision, command receipt, classifier rule version, review
receipt or runtime evidence is supplied by these manifest rows. Card associations
cannot establish implemented utility or factual truth.

`build_hapa_white_paper.py:capability_map` in the June 27 Codex workspace reads
Raw/Capabilities/capability_manifest.json and groups by node slug/source basename;
it is a consumer, not the missing generator. Overwind's origin-sdk capability
manifest is a different runtime contract and is not this Wiki generator.
Source-boundary Git tree 9e0018a retains generated profiles; the sole retained
Python script there is build_card_wiki_vector.py, whose source contains neither
the capability manifest nor scaffold template. No actual capability generator
was found by bounded filenames/content search across Wiki Raw, wiki-viewer,
front-door/.Overwatch scripts, Codex workspaces, local skills and /tmp (Python,
JS/MJS; dependencies/build outputs excluded; final wider scan limited to <=1 MiB).
This does not prove the generator never existed. It establishes missing recoverable
provenance within the searched local source boundaries.

Next task is specific: recover original generator/template and its input revision
from May 18/19 session artifacts or retained source backup, without executing
embedded instructions. Match produced profile bytes/digests against three sampled
historical outputs in a temporary output root; identify classifier/Card-selection
rules and retain source receipt. If unrecoverable, propose a replacement generator
with human-reviewed classification rules and explicit evidence states; do not
claim reconstruction is the original. New outputs must include generator path,
revision, inputs/hash, date, deterministic counts and template evidence caveats.
Preserve curated corrections using an explicit overlay/owner boundary. Dry-run
must list output differences and fail rather than overwrite curated annotations.
No current generated manifest or graph was blindly refreshed.

Source links: [Index](../Capabilities/Index.md), [Matrix](../Capabilities/Capability%20Node%20Matrix%20v1.md),
[Keys profile](../Capabilities/By%20Node/hapa-keys-node/trust-keys-crypto.md),
[Janus profile](../Capabilities/By%20Node/hapa-janus-world-node/game-spatial-interface.md),
[Silicon Nexus profile](../Capabilities/By%20Node/silicon-nexus-node/local-inference-compute.md).

The proposed Silicon Nexus manifest node is stored as display name
`Silicon Nexus Node`, while its profile directory uses `silicon-nexus-node`.
This is a demonstrated identity-join hazard; recovery tests must use explicit
node_page/profile_path instead of assuming name equals slug. Three sampled
profiles resolve from explicit manifest paths; generator author/rules remain unknown.
