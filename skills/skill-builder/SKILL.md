---
name: skill-builder
description: "Turn a workflow, conversation, SOP, transcript or idea into a finished, ready-to-save skill. Use whenever the user says make/build/create a skill, turn this into a skill, save this workflow, or automate this process for next time."
---

# Skill Builder

Builds production-ready skills fast: mine what already exists, ask only what's missing, draft a tight SKILL.md, sanity-check it, and hand it over as a save-ready card.

Use this for the quick, conversational path. If the user wants formal test runs, baselines and benchmark scoring, hand off to the built-in `skill-creator` skill instead.

## Why skills work (keep this in mind while writing)

A skill is loaded in three layers:
1. **Name + description** sit in context all the time. This is the only thing that decides whether the skill fires.
2. **SKILL.md body** loads when the skill fires. Keep it lean, ideally under 300 lines.
3. **Bundled files** (references/, scripts/, assets/) load only when the body points to them.

So: the description does the triggering, the body does the teaching, and bulky detail lives in reference files.

## Workflow

### 1. Mine before you ask

The best skills come from work that already happened. Before asking the user anything, pull from:
- **This conversation**: steps taken, tools used, corrections the user made, the final output they approved. Corrections are gold; each one is a rule the skill should encode.
- **Past chats**: if the user says "like we did for X" or "the process we built", search past conversations for it.
- **Attached material**: SOPs, transcripts, templates, example outputs, brand docs.
- **Existing skills**: list the user's skills (filter by keywords from the task). If one already covers 70%+ of this job, propose an improvement to that skill instead of a new one, and say so.

### 2. Fill the gaps (one round, max 4 questions)

Only ask what mining didn't answer. The things a skill needs:
- **Job**: what does it produce or do, in one sentence?
- **Triggers**: what would the user actually type when they need it? Get 3+ real phrasings, including lazy ones ("do the thing for Solite").
- **Inputs**: what does it start from? (a file, a transcript, an ad account, a URL, nothing)
- **Output**: exact format and destination (doc, deck, sheet, HTML page, message draft, analysis in chat).
- **Quality bar**: what separates a great result from a mediocre one? What has gone wrong before?
- **Pairings**: which existing skills should it lean on (brand, project status, methodology)?

Use multiple-choice questions where possible so the user can answer in seconds. If the user isn't around, make the most reasonable call and note the assumption at the top of the draft.

### 3. Name it

- kebab-case, 64 characters max, must not contain "claude" or "anthropic".
- Lead with the owner prefix when it's business-specific (e.g. `sodt-` for agency-wide, a client prefix for client-specific work), then the job: `sodt-weekly-client-report`, not `report-helper`.
- Name the verb or deliverable, not the topic.

### 4. Write the description (the most important 1-3 sentences)

Rules:
- Under 1024 characters, ideally under 400. No angle brackets.
- Say what it does AND when to use it. All trigger info lives here, never only in the body.
- Be a little pushy: Claude tends to under-use skills. Include the casual phrasings and the cases where the user won't name the skill: "...even when the user just says 'run the numbers for Air Landline' without asking for a report."
- Name the near-misses it should NOT handle if there's a sibling skill that should win.
- Mention pairings: "Pairs with sodt-digital-brand for visual specs."

### 5. Draft the body

Use this skeleton, dropping sections that don't earn their place:

```markdown
# [Skill Title]

One paragraph: what this produces, for whom, and why it matters.

## Inputs
What to gather first and where it lives. What to do if something is missing.

## Workflow
Numbered steps in imperative voice. Each step says what to do and why.
Put decision points inline: "If the account has under 50 conversions/week, skip X because..."

## Output format
The exact template, structure, or file type. Show it, don't describe it.

## Quality checks
What to verify before handing over: numbers re-run, voice checked, links live, brand rules met.

## Examples
1-2 short input-to-output examples, especially edge cases.

## Gotchas
Things that went wrong before and how to avoid them.
```

Writing style:
- Explain the why behind rules. A model that understands the reason generalizes; one that only sees ALL-CAPS MUSTs follows them rigidly and breaks on edge cases.
- Imperative voice: "Pull the last 14 days", not "You should consider pulling..."
- Encode the user's real method, vocabulary and frameworks, not generic best practice. Generic advice Claude already knows is wasted space.
- Don't hard-code facts that go stale (current spend, this month's client list) unless the skill is explicitly a status snapshot. Point to where to look them up instead.
- If the body passes ~300 lines, move detail into `references/name.md` and add a pointer saying exactly when to read it.
- If every run would write the same helper script, bundle it in `scripts/` instead.

### 6. Self-review (fresh eyes)

Re-read the draft as if you were a different Claude seeing it cold, with only the user's request in hand. Check:
- [ ] Would the description fire on the user's 3 lazy phrasings? Would it wrongly fire on a near-miss?
- [ ] Could someone follow the workflow without having seen this conversation?
- [ ] Is every user correction from the source material encoded?
- [ ] Is anything here generic filler Claude would do anyway? Cut it.
- [ ] Any instruction that conflicts with a paired skill?
- [ ] No secrets, passwords, API keys or account numbers in the file.

### 7. Dry run

Write 2 realistic test prompts (the messy way the user really types). Mentally walk each through the skill, or actually run one if it's cheap. Fix whatever snags. Show the user the test prompts in one line each so they can try them after saving.

### 8. Deliver

- **SKILL.md only**: propose it as a skill card so the user can review and save in one click. For an update to one of the user's own skills, propose it as an improvement and include the complete file, not just the changed parts.
- **With bundled files** (references, scripts, templates): build the folder in the workspace, package it as a .skill file, and send it to the user, where it shows a Save button.
- Close with: what the skill does in one line, the test prompts to try, and one suggestion for what to add after it's been used a few times.

## Improving an existing skill

Read the current SKILL.md in full first. Keep the name unchanged. Carry over everything still working, apply the change, and re-run the self-review. Generalize from feedback rather than patching for one example: if a skill failed once on a specific client, fix the underlying rule, not just that client.

## Gotchas

- A skill that only restates what Claude already knows adds nothing. The value is the user's specific method, voice, frameworks and hard-won corrections.
- Overly narrow descriptions are the #1 reason skills never fire. When in doubt, add more trigger phrasings.
- Don't build one mega-skill. If the workflow has two distinct jobs with different triggers, make two skills that pair.