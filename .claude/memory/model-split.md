---
name: model-split
description: Standing rule — Sonnet agents (health-data / health-ops / health-writer) do execution, data gathering and report writing; Opus main thread does analysis and decisions only
metadata:
  type: feedback
---

**Sonnet does the execution, data gathering and report writing. Opus does the analysis and
decision-making.** Darren, 2026-10-09: "to be more token efficient, make sure use sonnet agents to do
execution and information gathering and report writing. the analyse and descision making can use opus
model" — and then: "write this as a rule or a skill".

- **`health-data`** (**Haiku**, pinned since 2026-10-10): sync, prepare-week, DB queries. Returns a ≤60-line digest.
- **Pulling Garmin data → Haiku (Darren, 2026-10-10):** "make sure to use Haiku agent for pulling data from garmin". Routine
  sync/re-pull/status runs use `health-ops` with `model: "haiku"`; sync *troubleshooting* (login, 429, launchd, pin) stays on Sonnet.
- **`health-ops`** (Sonnet): `/log` recording, `/sync` operations and diagnosis, commits.
- **`health-writer`** (Sonnet): writes the 繁中 report from the verdict Opus decided, records it, commits.
- **Opus (main thread):** reads memory, asks Darren the review questions, reads the digest, decides the
  verdict and changes, and updates memory.

**Images go to Sonnet too (Darren, 2026-10-09):** "when doing any images parsing, use sonnet agent. do not use
opus. it will be overkilled". `health-ops` reads InBody, bloodwork and meal photos by file path and returns the values.
Opus checks the returned numbers and makes the judgment calls. Photos come in through the Telegram
inbox (`data/inbox/`). If one is pasted into chat, ask him to resend it via the bot.

**Revised 2026-10-09, after Darren asked whether Haiku would be accurate:**
- **Meal photos → `health-ops` on Haiku** (`model: "haiku"`). The kcal is an estimate anyway.
- **InBody and bloodwork photos stay on Sonnet.** One misread digit (e.g. SMM) could matter, and they are rare.
- **InBody numbers go through `healthgo add inbody --check`** (internal consistency) before recording. InBody was gone
  2026-10-10 → 2026-11-30 ([[data-sources]]); the old one-time Haiku-vs-Sonnet comparison was not revived.
- **Voice notes:** no Claude model takes audio. Workers AI Whisper transcribes them in the Worker, and the transcript is
  text like any note.

**Research and the knowledge base (Darren, 2026-10-26):** "use lower tier agents to do the data pulling, instead of
using Opus doing everything. this project need to be token efficient. Opus is for data analyse and reporting." And:
research accumulates and science overturns itself, so "the area and knowledge need to be lean". Applied as: PubMed
pulls are a script (`healthgo pubmed`), Sonnet `health-research` agents screen one sector each from a title index,
Opus only decides and rewrites evidence in place; `/review` opens evidence files on demand instead of loading all of
them; numbers that Garmin can produce are computed by `prepare-week`, never hand-copied into memory.

**Long-running sessions dispatch only (Darren, 2026-10-27, for /ask):** "only analyze/making decisions using Opus, and
any data polling, information gathering, PubMed polling done by Sonnet. Maximize the sub-agent so the main thread does
not consume a lot of tokens, because the main thread builds up but the sub-agent cleans itself up." Applied in `/ask`:
the main thread never opens files and writes one-line briefs (instructions live in `.claude/agents/ask-*.md`); Sonnet
`ask-intake` / `ask-check` do the gathering, and the decisions run in an **Opus sub-agent** (`ask-judge`), not in the
main thread.

**Sending a message is the lowest tier (Darren, 2026-10-27): "use Haiku to send message instead of Sonnet."** Applied
one step further: a send needs no model at all, so it is a script (`healthgo ask status`, `healthgo ask file`), which
costs nothing, where even a Haiku agent costs a few thousand tokens to start. Rule: **mechanical steps (send, file,
commit) are scripts; if a model is truly needed for a low-tier step, it is Haiku, never Sonnet.**

**Why:** token cost. The main thread is the expensive, long-lived context, so raw Garmin JSON and table
dumps must stay out of it.

**How to apply:** the rule is in `CLAUDE.md` (Model split) and wired into `/review`, `/log` and `/sync`. When
adding a new skill, follow the same split. Never let a worker make or alter a decision.

Related: [[review-preferences]]
