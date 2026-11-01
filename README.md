# claude-skills

All custom skills for SODT Digital live in this repo. It is the single source of truth.

- **Local path:** `/Volumes/Jered1T SSD/LLM/claude-skills`
- **GitHub (private):** `jeredsodt/claude-skills`
- **Skills:** `skills/<skill-name>/SKILL.md` plus optional `references/`, `scripts/`, `assets/`

## How each tool sees the skills

| Tool | How it reads this repo |
|---|---|
| Claude Code | `~/.claude/skills` is a symlink to `skills/` here. Edits are live immediately. |
| Hermes | `skills.external_dirs` in `~/.hermes/config.yaml` lists `skills/` here (read-only for Hermes). |
| Claude desktop / Cowork | Reads its own app folder. `scripts/sync-skills.sh --apply` overwrites those copies with the repo versions. |

## Rules

1. Edit skills only in this repo. Never edit the app-folder copies.
2. One skill, one folder, and the `name:` in its frontmatter matches the folder name.
3. No secrets, tokens, or passwords in any file. Credentials are entered locally in each tool's own setup.
4. Commit after each change, then push.

## Routine

```bash
scripts/sync-skills.sh            # check everything, change nothing
scripts/sync-skills.sh --apply    # repair: re-link, and overwrite app copies with repo versions
git add -A && git commit -m "message" && git push
```

## Adding a skill

1. Create `skills/<skill-name>/SKILL.md` with `name` and `description` frontmatter.
2. Run `scripts/sync-skills.sh` to confirm the name matches and nothing conflicts.
3. Commit and push.

## If something breaks

- **Duplicate or stale skill in Claude:** run `scripts/sync-skills.sh --apply`. The repo version wins.
- **Skill missing in Claude Code:** `ls -l ~/.claude/skills` should show an arrow to this repo. The script re-creates it if the path is free.
- **Hermes doesn't see a skill:** check `skills.external_dirs` in `~/.hermes/config.yaml`. Hermes' own skills win on a name clash.
- **Push rejected:** run `git pull --rebase`, resolve any conflict, and push again. Don't force-push.

## Memory

Mem0 holds non-secret facts and preferences (for example, which Why statement was confirmed). Skills hold procedures. Don't put one in the other.
