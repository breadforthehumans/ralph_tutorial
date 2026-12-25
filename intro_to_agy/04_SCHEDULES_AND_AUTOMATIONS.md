# 4. Async Timers & Recurring Jobs (`/schedule` + `/automation`)

This is the magic behind **"it works even while I'm away."** AGY separates timers into two simple tools:

| Feature | Lives Inside... | Best For |
| :--- | :--- | :--- |
| **`/schedule`** | **This conversation only** | One-time reminders, check-ins during a long task, or temporary timers |
| **`/automation`** | **Background / Automations tab** | Standing recurring jobs that outlive any single chat (daily digests, weekly checks) |

---

## `/schedule` — Timers Inside Your Current Chat

When an agent creates a `/schedule`, it **does not sit there wasting time waiting**. It finishes its turn right away, and AGY wakes it back up automatically when the timer fires!

### Good Examples
- *"Remind me in 20 minutes to check the oven."*
- *"While you work on this long `/goal`, check in every 15 minutes with a 2-sentence status update."*
- *"Run this check every weekday morning while we're in this planning thread."*

---

## `/automation` — Recurring Background Jobs

Think of `/automation` as a **standing chore** you hand off once so it runs on autopilot (no hand-editing config files required!).

### How to Set One Up
Type `/automation` with what you want and when:

```text
/automation every Monday at 9am Pacific time, check our shared trip notes and summarize any open questions or missing booking confirmations.
```

*(Or type `/automation` by itself for a guided step-by-step setup!)*

What AGY walks you through:
1. **Schedule & Timezone:** Pins your cadence to a real timezone (e.g., `America/Los_Angeles`).
2. **Self-Contained Prompt:** Rewrites your request so it works cleanly with zero memory of today's chat.
3. **Safety Test Run (Important!):** Unattended background runs automatically deny actions that normally need your approval. Letting AGY do one test run lets it record only the exact permissions that job needs.
4. **Starts Paused:** Every new automation lands under **Paused** in the **Automations** tab so you can review it, inspect its permissions, and flip it on when you're ready! *(You can also click **Run Now** to test it anytime.)*

> **Availability note:** Local automations run in the Antigravity App (requires your computer to stay on). **Cloud automations** run on **Remote Agents** in the cloud so your laptop can stay closed — available on Google AI Pro, Google AI Ultra, or eligible work plans with Hosted remote agents enabled.

---

**Official Docs:** [`/schedule`](https://antigravity.google/docs/commands/schedule/) · [`/automation`](https://antigravity.google/docs/commands/automation/)
