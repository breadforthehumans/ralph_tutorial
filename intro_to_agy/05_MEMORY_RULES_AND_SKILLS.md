# 5. Memory, Rules, Skills & Running in the Cloud

Once you start using AGY regularly, two questions pop up right away:
1. *"How do I stop repeating my preferences in every new chat?"*
2. *"Do I have to keep my laptop open?"*

---

## Teaching AGY Once: `/learn`, Rules & Skills

AGY remembers things in two clean ways — and **`/learn`** writes them for you automatically!

| Type | What It Is | Plain-English Example |
| :--- | :--- | :--- |
| **Rules** (`AGENTS.md` / `GEMINI.md`) | Short always-on preferences & guardrails | *"Keep explanations jargon-free."* · *"Always cite official sources, never sponsored blogs."* · *"Format budgets in USD with totals."* |
| **Skills** (`.agents/skills/<name>/SKILL.md`) | Step-by-step reusable recipes loaded on demand (also runnable as `/<skill-name>`) | *"How to write our weekly family newsletter."* · *"How to compare two hotel options using our personal checklist."* |

### Using `/learn`
Whenever you correct AGY or solve a tricky setup together, just type:

```text
/learn Save how we format our weekly meal plans so you do it this way next time.
```

AGY will figure out whether it belongs as a **Rule** or a **Skill** and save it for future sessions!

---

## Laptop Closed vs. Laptop Open: Remote Agents vs. Remote Control

If you want your agents working while you sleep or travel, it helps to know the two "remote" options in AGY:

| Feature | **Remote Agents** *(Cloud)* | **Remote Control** *(Your Computer)* |
| :--- | :--- | :--- |
| **Where it runs** | Isolated, Google-managed cloud VM | Your own desktop, laptop, or server |
| **Laptop must stay on?** | **No!** Close your laptop and walk away | Yes — must stay powered on and online |
| **Where files live** | Attached GitHub repos, Google Drive files, or uploads | Local folders on your machine |
| **Best for** | Async loops, mobile check-ins, background runs while away | Tasks needing local hardware, local files, or local apps |

> **Tip for non-programmers:** Attach a **GitHub repo** (like this `ralph_tutorial` repo!) or **Google Drive files** to an AGY **Project** — then every Remote Agent conversation starts with your files, rules, and skills automatically!

---

**Official Docs:** [`/learn`](https://antigravity.google/docs/commands/learn/) · [Rules](https://antigravity.google/docs/rules/) · [Agent Skills](https://antigravity.google/docs/skills/) · [Remote Agents](https://antigravity.google/docs/remote-agents/)
