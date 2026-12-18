**English** · [Português (Brasil)](README.pt-BR.md)

# Raoni Barbalho

**Applied AI Engineer · Solutions Architect · Founder of [HyperBoosters](https://hyperboosters.com/)**

I build AI agents for business operations. One question shapes my work — how can we tell when the agent has actually finished the job?

[About me](#about-me) · [Projects](#projects) · [Engineering loop](#engineering-loop) · [Field guide](#open-source-field-guide) · [Stack](#stack) · [LinkedIn](https://www.linkedin.com/in/raoni-barbalho-9064b0a4/)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/profile-v2/hero.webp">
  <img src="assets/profile-v2/hero.gif" width="100%" alt="AI that ships. Systems you can trust. Raoni's engineering lab, with an animated AI core and orbital data signals.">
</picture>

## About me

<img align="right" width="188" src="assets/inside-my-engineering.webp" alt="Raoni Barbalho · Inside My Engineering">

I'm based in Montes Claros, Brazil. I studied civil engineering and started working in IT in 2010. Over **16+ years in IT**, I've worked across infrastructure, service management and automation, including **7+ years in regulated environments** in healthcare and life sciences.

Validating computer systems taught me to define what counts as evidence before a change goes live. Today I apply that habit to agents, from deciding which tools they can use to checking what they deliver.

<br clear="right">

## Projects

- **[HyperBoosters](https://hyperboosters.com/) · Ravi** — I'm building an assistant that retrieves business knowledge and coordinates specialist agents for customer service workflows.
- **[AnotaMeu](https://anotameu.com/)** — Software for food service teams to manage orders from intake to the kitchen.
- **Content Factory** — My internal lab for video production, from scripting and voice generation to rendering and quality checks.

## Engineering loop

| Step | What I check |
| --- | --- |
| 01 · **Define** | Which outputs would prove the task is complete? |
| 02 · **Plan** | Which steps depend on each other or need human approval? |
| 03 · **Execute** | Which tools, permissions and spending limits does the task require? |
| 04 · **Verify** | Do tests and independent checks confirm the result? |
| 05 · **Release** | Who approves the change and how can we roll it back? |
| 06 · **Observe** | Which production failures should become regression tests? |

### Content Factory · 18/20 → 20/20

A run requested 20 clips and produced 18 usable files. I compared the output directory with the expected filenames, kept the 18 valid clips and retried only the two missing ones. The same check then found all 20.

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="assets/recovery-light-mobile.svg">
  <source media="(max-width: 600px)" srcset="assets/recovery-dark-mobile.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/recovery-light.svg">
  <img src="assets/recovery-dark.svg" width="100%" alt="Eighteen of twenty clips verified on the first pass. The targeted retry recovered the remaining two.">
</picture>

That check established **file completeness**. Visual quality still needed a separate review.

## Open-source field guide

*In progress* · Working notes from my experiments with agents.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/still.webp">
  <img src="assets/duo.webp" width="100%" alt="Raoni waves while Ravi types on a holographic keyboard.">
</picture>

[Skills](#skills) · [Open-source tools](#open-source-tools) · [Tested practices](#tested-practices)

### Skills

**Check a batch** · Give the agent a list of expected filenames and an output directory. Ask it to report missing or empty files before generating anything else.

```python
from pathlib import Path

folder = Path("clips")
expected = [folder / f"clip-{i:02}.mp4" for i in range(1, 21)]
retry = [p.name for p in expected if not p.is_file() or p.stat().st_size == 0]
print(retry)
```

### Open-source tools

[HyperAgents](https://github.com/raonibarbalhox/agents-mcp) connects MCP clients to specialist agents through OpenClaw. For video batches, [ffprobe](https://ffmpeg.org/ffprobe.html) can check duration and stream metadata before visual review.

### Tested practices

Keep valid outputs, retry only the missing items, then run the **original check against the full batch**. If the retry budget runs out, hand the remaining list to a person for review.

## Stack

| Area | Technologies |
| --- | --- |
| AI | MCP · OpenClaw · LangGraph · RAG · OpenRouter · Ollama |
| Software | Python · TypeScript · Next.js · React · Node.js |
| Data | PostgreSQL · Supabase · Qdrant |
| Automation | Docker · GitHub Actions · n8n · Linux · WSL2 |
| Quality | Playwright · Vitest · LLM evals · GxP · CSV/CSA · ITSM |
| Media | Remotion · Blender · FFmpeg |

## Connect

I'm open to roles and collaborations in **applied AI, solutions architecture and automation for regulated operations**.

[LinkedIn](https://www.linkedin.com/in/raoni-barbalho-9064b0a4/) · [HyperBoosters](https://hyperboosters.com/) · [Instagram](https://www.instagram.com/hyperboostersbr/) · [Public repositories](https://github.com/raonibarbalhox?tab=repositories)
