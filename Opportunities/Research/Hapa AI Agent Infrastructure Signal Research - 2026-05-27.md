---
title: "Hapa AI Agent Infrastructure Signal Research - 2026-05-27"
type: source-research-note
status: imported
tags: [hapa, opportunities, research, ai-credits, ai-agents]
source_path: "$HAPA_HOME/hapa_ai_agent_infra_research.md"
updated: "2026-05-27"
related: [[Opportunities/Funding/Hapa Funding and Frontier AI Opportunity Map - 2026-05-27]]
---

# Hapa AI Agent Infrastructure Signal Research - 2026-05-27

Imported source research used to create the Hapa opportunity map.

# Hapa / AI-agent infrastructure research notes

## Karpathy: exact/closest signals
- Andrej Karpathy (@karpathy), home/links: https://karpathy.ai/ ; X: https://x.com/karpathy ; GitHub: https://github.com/karpathy
- YC AI Startup School 2025 talk, "Software Is Changing (Again)": https://www.youtube.com/watch?v=LCEmiRjPEtQ
  - Verified transcript excerpts via YouTube transcript: "LLMs are kind of like a new operating system... the LLM is a new kind of a computer... CPU equivalent... context windows are kind of like the memory... orchestrating memory and compute... using all of these capabilities."
  - Agent infra quote: "agents are... computers but they are humanlike... people spirits on the internet and they need to interact with our software infrastructure... can we build for them... you can have maybe llm.txt... telling LLMs what this domain is about... directly speak to the LLM."
  - Product design ask: build GUIs/apps that package context, expose sources/audit trails, and include an autonomy slider.
- Dwarkesh podcast 2025 with Karpathy: https://www.youtube.com/watch?v=lXUZvyajciY
  - Quote: "It's the decade of agents" not the year; "we have some very early agents... Claude and Codex... but... so much work to be done."
  - Bottlenecks: intelligence, multimodality, computer use, continual learning/memory.
  - Coding works first because "we have a lot of infrastructure pre-built for handling code and text... Visual Studio Code... diff... pre-built... infrastructure for code." Other domains like slides lack this agent-friendly substrate.
- Karpathy/autoresearch: https://github.com/karpathy/autoresearch
  - README: "The idea: give an AI agent a small but real LLM training setup and let it experiment autonomously overnight... modifies the code... checks if the result improved... repeats." It explicitly links two Karpathy X posts: https://x.com/karpathy/status/2029701092347630069 and https://x.com/karpathy/status/2031135152349524125
  - I could verify the repo/README and X URLs, but not retrieve the exact tweet text from X unauthenticated; X rendered login/loading only. These are the closest verified Karpathy-linked tweet URLs found.
- Karpathy coauthored early web-agent substrate work: World of Bits, linked on his site: https://karpathy.ai/ -> "World of Bits: An Open-Domain Platform for Web-Based Agents". Relevant as early public signal that browser/computer-use environments are core agent infra.

## Other leaders/institutions/signals
- Bill Gates (@BillGates), "AI is about to completely change how you use computers" (Nov 9 2023): https://www.gatesnotes.com/AI-agents
  - Quote: "You won’t have to use different apps for different tasks. You’ll simply tell your device, in everyday language, what you want to do." Agents will have "rich understanding of your life" and "upend the software industry."
  - Mapping: personal assistant / personal AI OS with memory, permissions, cross-app action.
- Anthropic (@AnthropicAI), Model Context Protocol (MCP), Nov 25 2024: https://www.anthropic.com/news/model-context-protocol
  - Quote: MCP is an "open standard for connecting AI assistants to the systems where data lives" and replaces "fragmented integrations with a single protocol." Prebuilt servers include Google Drive, Slack, GitHub, Git, Postgres, Puppeteer.
  - Mapping: protocol layer for memory/context/tools; Hapa can be an agent OS/client/server around MCP.
- Anthropic Computer Use (Claude 3.5 Sonnet, Oct 2024): https://www.anthropic.com/news/3-5-models-and-computer-use
  - Public ask: models use computers like people: screenshots, mouse/keyboard actions, browser/app workflows. Mapping: Hapa should expose safe local computer-use rails, permissions, logs, rollback.
- OpenAI Operator / Computer-Using Agent (CUA), Jan 2025: https://openai.com/index/introducing-operator/
  - Public ask: agents that can operate browser UIs for users. Mapping: Hapa can be the local/private shell around Operator-style capability.
- OpenAI Responses API / Agents SDK, Mar 2025: https://openai.com/index/new-tools-for-building-agents/
  - Public ask: standard app infra primitives: web/file search, computer use, function calls, traces. Mapping: Hapa can be model-agnostic app/memory/tool runtime.
- LangChain / LangGraph, Harrison Chase (@hwchase17): https://www.langchain.com/langgraph
  - Signal: durable, controllable, stateful agent workflows are needed, not just chat prompts. Mapping: Hapa can provide local-first state/memory and human-in-loop UI.
- LlamaIndex, Jerry Liu (@jerryjliu0): https://www.llamaindex.ai/
  - Signal: data framework for LLM apps/agents; retrieval, workflow, memory/connectors. Mapping: Hapa as personal data/context graph + agent UI.
- Microsoft Copilot / Windows AI, Satya Nadella (@satyanadella): Microsoft has framed Copilot as a new UI/orchestration layer across Windows/M365/GitHub. Mapping: validates "AI as OS" but leaves opening for open/local-first alternative.
- a16z AI application/agent stack, Olivia Moore (@omooretweets), Martin Casado (@martin_casado), Sarah Wang (@sarahdingwang): recurring thesis that AI-native apps need new infrastructure around evals, orchestration, memory, tool use, workflow, auth/permissions, and vertical UX.
- Sequoia AI, Sonya Huang (@sonyatweety), Pat Grady (@gradypb): AI agents as labor/application layer; need workflow distribution and AI-native systems of record.
- Conviction, Sarah Guo (@saranormous), Elad Gil (@eladgil), Nat Friedman (@natfriedman), Daniel Gross (@danielgross): frequent investors/commentators on agents, open source models, developer tools, personal productivity and AI apps.
- Creator economy / AI apps: Runway (@runwayml), Pika (@pika_labs), Suno (@suno_ai_), ElevenLabs (@elevenlabsio), Captions (@getcaptionsapp), Hedra (@hedra_labs). Signal: AI agents/tools shift creation from skill execution to direction, workflows, and distribution. Mapping: Hapa can be a creator OS: memory of brand/assets, local project graph, multi-tool automations.

## Why Hapa maps to the ask
Assuming Hapa is positioned as open/local-first personal AI OS + agent infrastructure:
1. Karpathy ask: build software infrastructure for "people spirits on the internet"; Hapa = agent-friendly desktop/workspace with files, memory, tools, audit UI, autonomy slider, and llms.txt/MCP-like context surfaces.
2. Gates/Satya ask: one natural-language assistant across apps; Hapa = user-owned alternative that coordinates apps without locking memory into one cloud platform.
3. Anthropic/OpenAI ask: protocols and computer-use need runtime, permissions, and observability; Hapa = local control plane for MCP/tools/computer-use.
4. Open-source/local-first wedge: users and creators want private memory + model choice; Hapa can run with local/open models when possible and route to frontier APIs when needed.
5. Creator economy: creators need agents that remember style/assets/audience and operate across editing/publishing tools; Hapa can package workflows and reusable agent skills.

## Outreach strategy
- Primary target: Karpathy. Best angle: concise demo video and repo link, not a pitch. Reference exact language from YC talk: "software infrastructure for people spirits" + "autonomy slider" + local/open agent OS. Ask for 1-sentence feedback: "does this match the infra you meant?" Channels: X reply/DM to @karpathy, GitHub issue/discussion if open-source artifact is relevant, warm intro via AI/devtools founders.
- Protocol/platform targets: Anthropic MCP team (@AnthropicAI, Alex Albert @alexalbert__), OpenAI devrel (@OpenAIDevs), LangChain Harrison Chase, LlamaIndex Jerry Liu. Offer Hapa as MCP-first local client / reference UX; publish MCP servers/connectors.
- Investor targets: Conviction/Sarah Guo, a16z AI infra team, Sequoia AI, Elad Gil/Nat Friedman/Daniel Gross. Send thesis memo: "Agent infra is moving from model calls to OS/runtime: memory, permissions, computer-use, evals, distribution." Attach 90-sec demo and 3 design partners.
- Creator targets: AI creators using Runway/Pika/Suno/ElevenLabs. Offer a workflow pack: brand memory + asset retrieval + publishing automations. Use case-led cold outreach beats platform language.
- Content strategy: publish "Building software infrastructure for people spirits" with screenshots: memory, MCP connectors, local computer-use sandbox, trace/audit, autonomy slider, creator workflow templates. Quote/cite Karpathy YC, Gates agents post, Anthropic MCP.

## Caveats
- Exact "viral Karpathy tweet about AI-agent infrastructure" text could not be retrieved from X unauthenticated. The best verified Karpathy-linked artifacts are the YC talk quote and autoresearch README, which links two Karpathy tweet URLs. X pages loaded but did not expose tweet bodies without login.
