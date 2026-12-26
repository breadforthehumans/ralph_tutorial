# 6. Cheat Sheet: Built-In AGY vs. Custom `ralph.py` Loop

So which one should you use — **built-in AGY tools** or the **custom `ralph.py` loop** in the parent folder?

Both are great! Here's the honest breakdown:

| Question | Built-In AGY Tools (`/goal`, `/swarm`, `/teamwork`, `/automation`) | Custom `ralph.py` Loop (Parent Folder) |
| :--- | :--- | :--- |
| **Setup time** | **0 seconds** — just type a `/` command | ~2 minutes (Python script + Markdown files) |
| **Best for learning** | Seeing what AGY can do right out of the box | **Seeing *how* a loop works** (clock, locks, checklists, rotation) |
| **Where the plan lives** | Inside AGY's session / artifacts | Plain `LOOP_CONFIG.md`, `todos.md`, `RUN_LOG.md`, `notes/GUIDE.md` |
| **Can you edit the checklist by hand anytime?** | Via chat / plan comments | Literally open `todos.md` and edit any checkbox! |
| **Custom stage rotation** | Guided by your prompt | **Guaranteed by Python** (`explore → compare → challenge → summarize`) |
| **Multiple separate cloud VMs sharing 1 repo** | Each conversation manages its own workspace | `[~]` lock file lets separate Remote Agents share one GitHub repo |

---

## The "Built-In Only" Recipe (Copy-Paste Workflow)

When friends & family want to tackle a big personal project using **100% built-in AGY tools**:

1. **Step 1 — Align first:**
   ```text
   /grill-me /plan Help me <your big project goal>.
   ```
   *(Answer a few quick questions and click **Proceed** on the plan.)*

2. **Step 2 — Run the loop:**
   - **One big focused job?** → `/goal <approved plan + exact deliverables to verify>`
   - **Independent parallel pieces?** → `/swarm <split across named workers + 1 verifier>`
   - **Massive multi-hour/day sprint?** → `/teamwork <big open-ended objective>`

3. **Step 3 — Keep it running later (optional):**
   - **Check-in timer inside this chat:** `/schedule`
   - **Recurring weekly/daily chore:** `/automation`

4. **Step 4 — Never explain your preferences twice:**
   - `/learn <what you want AGY to remember for next time>`

---

## When to Graduate to Custom Ralph Loops
Build a custom loop like [`../tutorials/starter_kit/ralph.py`](../tutorials/starter_kit/ralph.py) (or your own version of `nectar/research_loop`) when you want **strict repeatable stages**, **human-editable Markdown queues committed to Git**, **hard dollar/time/round caps**, or **multiple independent remote VMs coordinating on one shared backlog**.

Everything else? **AGY already has you covered right out of the box!**
