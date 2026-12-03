#!/usr/bin/env bash
# EnokFactory — installation locale (symlinks), pour tout agent compatible Agent Skills.
#
#   ./install.sh              lie les skills dans ~/.claude/skills et ~/.agents/skills
#   ./install.sh --copy       copie au lieu de lier (fichiers modifiables, pas de mise à jour par git pull)
#   ./install.sh --check      vérifie seulement les dépendances
#   ./install.sh --uninstall  retire les skills EnokFactory installés par ce script
#
# Préférer le plugin (Claude Code, Codex, Copilot) : il se met à jour seul. Voir README.md.
# Ne pas combiner plugin et install locale : chaque skill apparaîtrait deux fois.
set -euo pipefail

REPO="$(cd "$(dirname "$0")" && pwd)"
DESTS=("$HOME/.claude/skills" "$HOME/.agents/skills")
BACKUP="$HOME/.enokfactory-backup/$(date +%Y%m%d-%H%M%S)"
MODE="link"

case "${1:-}" in
  --copy) MODE="copy" ;;
  --check) MODE="check" ;;
  --uninstall) MODE="uninstall" ;;
  "" ) ;;
  -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
  *) echo "option inconnue : $1" >&2; exit 2 ;;
esac

skills=()
while IFS= read -r -d '' md; do
  skills+=("$(basename "$(dirname "$md")")")
done < <(find "$REPO/skills" -mindepth 2 -maxdepth 2 -name SKILL.md -print0 | sort -z)

has_skill() { # nom → présent comme skill local ou dans un plugin installé
  local n="$1"
  for d in "${DESTS[@]}"; do [ -e "$d/$n/SKILL.md" ] && return 0; done
  [ -d "$HOME/.claude/plugins/cache" ] &&
    find "$HOME/.claude/plugins/cache" -path "*/skills/*" -name SKILL.md -path "*/$n/SKILL.md" 2>/dev/null | grep -q . && return 0
  return 1
}

check_deps() {
  local missing=0
  echo "== Dépendances"
  if command -v gh >/dev/null 2>&1; then
    gh auth status >/dev/null 2>&1 && echo "  ok   gh (connecté)" || { echo "  !!   gh non connecté → gh auth login"; missing=1; }
  else
    echo "  !!   gh absent → https://cli.github.com"; missing=1
  fi
  if has_skill grilling && has_skill domain-modeling; then
    echo "  ok   mattpocock-skills (grilling, domain-modeling)"
  else
    echo "  !!   mattpocock-skills → claude plugin install mattpocock-skills@claude-plugins-official"
    echo "                          (autres agents : npx skills@latest add mattpocock/skills)"; missing=1
  fi
  if has_skill brainstorming && has_skill writing-plans; then
    echo "  ok   superpowers"
  else
    echo "  !!   superpowers → claude plugin marketplace add obra/superpowers-marketplace"
    echo "                     claude plugin install superpowers@superpowers-marketplace"; missing=1
  fi
  if has_skill impeccable; then
    echo "  ok   impeccable"
  else
    echo "  --   impeccable (optionnel, projets avec frontend) → npx skills@latest add pbakaus/impeccable"
  fi
  return $missing
}

case "$MODE" in
  check) check_deps; exit $? ;;
  uninstall)
    for d in "${DESTS[@]}"; do
      for n in "${skills[@]}"; do
        t="$d/$n"
        if [ -L "$t" ] && [[ "$(readlink "$t")" == "$REPO"/* ]]; then rm "$t"; echo "retiré $t"
        elif [ -f "$t/.enokfactory" ]; then rm -rf "$t"; echo "retiré $t"; fi
      done
    done
    exit 0 ;;
esac

for d in "${DESTS[@]}"; do
  mkdir -p "$d"
  for n in "${skills[@]}"; do
    src="$REPO/skills/$n"; t="$d/$n"
    if [ -L "$t" ]; then rm "$t"
    elif [ -e "$t" ]; then
      if [ -f "$t/.enokfactory" ]; then rm -rf "$t"
      else mkdir -p "$BACKUP/$(basename "$d")"; mv "$t" "$BACKUP/$(basename "$d")/$n"; echo "sauvegardé $t → $BACKUP/$(basename "$d")/$n"; fi
    fi
    if [ "$MODE" = copy ]; then cp -R "$src" "$t"; touch "$t/.enokfactory"; else ln -s "$src" "$t"; fi
    echo "installé $n → $t"
  done
done

echo
check_deps || echo "Des dépendances manquent : EnokFactory fonctionnera partiellement tant qu'elles ne sont pas installées."
echo
echo "Ensuite, dans chaque dépôt : /setup-enokfactory, puis /enok <ton idée>."
