#!/usr/bin/env bash
# Verify (and optionally repair) that every place that reads skills sees the repo versions.
# Usage: scripts/sync-skills.sh          # report only
#        scripts/sync-skills.sh --apply  # overwrite app-folder copies with the repo versions
set -uo pipefail

APPLY=0
[ "${1:-}" = "--apply" ] && APPLY=1

REPO="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS="$REPO/skills"
APP_ROOT="$HOME/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin"
HERMES_CFG="$HOME/.hermes/config.yaml"
problems=0

say() { printf '%s\n' "$*"; }
bad() { problems=$((problems + 1)); say "PROBLEM: $*"; }

say "Repo: $SKILLS"

# 1. Claude Code reads ~/.claude/skills; it must point at the repo.
link="$HOME/.claude/skills"
if [ -L "$link" ] && [ "$(readlink "$link")" = "$SKILLS" ]; then
  say "ok  ~/.claude/skills -> repo"
else
  bad "~/.claude/skills is not a symlink to $SKILLS"
  if [ "$APPLY" = 1 ] && { [ ! -e "$link" ] || [ -L "$link" ]; }; then
    ln -sfn "$SKILLS" "$link" && say "fixed ~/.claude/skills"
  fi
fi

# 2. Every repo skill needs SKILL.md whose name matches its folder.
for d in "$SKILLS"/*/; do
  name="$(basename "$d")"
  if [ ! -f "$d/SKILL.md" ]; then bad "$name has no SKILL.md"; continue; fi
  fm="$(sed -n '2,/^---$/p' "$d/SKILL.md" | sed -n 's/^name: *//p' | head -1)"
  [ "$fm" = "$name" ] || bad "$name: frontmatter name is '$fm'"
done

# 3. Claude app copies must match the repo (repo wins).
shopt -s nullglob
for app in "$APP_ROOT"/*/*/skills; do
  for d in "$SKILLS"/*/; do
    name="$(basename "$d")"
    [ -d "$app/$name" ] || continue
    if diff -rq "$d" "$app/$name" >/dev/null 2>&1; then
      say "ok  app copy matches: $name"
    else
      bad "app copy differs from repo: $name"
      if [ "$APPLY" = 1 ]; then
        rsync -a --delete "$d" "$app/$name/" && say "synced $name -> app"
      fi
    fi
  done
done

# 4. Hermes should list the repo as an external skills dir.
if [ -f "$HERMES_CFG" ]; then
  if grep -v '^\s*#' "$HERMES_CFG" | grep -q "$SKILLS"; then
    say "ok  Hermes external_dirs includes repo"
  else
    bad "Hermes config does not list $SKILLS under skills.external_dirs"
  fi
fi

# 5. No obvious secrets in the repo.
if grep -rIlE '(ghp_|gho_|github_pat_|sk-[A-Za-z0-9]{20,}|api[_-]?key[[:space:]]*[:=]|password[[:space:]]*[:=])' "$SKILLS" "$REPO/README.md" 2>/dev/null; then
  bad "possible secret in the files listed above"
fi

if [ "$problems" -eq 0 ]; then say "All clear."; else say "$problems problem(s) found."; fi
exit $(( problems > 0 ))
