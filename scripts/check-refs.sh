#!/usr/bin/env bash
# ============================================================
# check-refs.sh
#
# Valida a integridade do acervo:
#   1. Todos os paths @.agnostic-core/... referenciados em docs/,
#      exemplos/, templates/, commands/ e agents/ apontam para
#      arquivos que existem.
#   2. Todos os paths listados em docs/skills-index.md existem.
#   3. Todo SKILL.md em .claude/skills/ tem frontmatter válido
#      (name + description).
#   4. Os índices batem com a árvore de skills/: o catálogo
#      (metadata/skills.catalog.json), docs/skills-index.md e o
#      espelho .claude/skills/ listam exatamente as skills que existem.
#      E os números escritos à mão que sobraram (contagem por categoria
#      em docs/keywords-map.md, por área em site/index.html) batem com o
#      que contam.
#
# Saída não-zero se qualquer verificação falhar.
# ============================================================

set -u

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
NC='\033[0m'

errors=0
warnings=0

echo "=== 1/4 Verificando @.agnostic-core/ refs ==="
# Procura por padrões @.agnostic-core/<path> ou `.agnostic-core/<path>`
# em docs, exemplos, templates, commands, agents e CLAUDE.md/README.md
while IFS= read -r match; do
  file="${match%%:*}"
  line_rest="${match#*:}"
  # Extrai caminhos .agnostic-core/... (com ou sem @ prefixo)
  refs=$(echo "$line_rest" | grep -oE '\.agnostic-core/[A-Za-z0-9_./\-]+\.md' || true)
  for ref in $refs; do
    # Remove prefixo .agnostic-core/ — o arquivo real está em $REPO_ROOT/<resto>
    path="${ref#.agnostic-core/}"
    if [ ! -f "$REPO_ROOT/$path" ]; then
      echo -e "  ${RED}FALTA${NC} $file -> $ref"
      errors=$((errors + 1))
    fi
  done
done < <(grep -RInE '\.agnostic-core/[A-Za-z0-9_./\-]+\.md' \
  docs exemplos templates commands agents CLAUDE.md README.md ONBOARDING.md CONTRIBUTING.md 2>/dev/null || true)

echo ""
echo "=== 2/4 Verificando paths em docs/skills-index.md ==="
if [ -f "docs/skills-index.md" ]; then
  while IFS= read -r raw; do
    # Considerar apenas paths no início da linha (possivelmente indentados),
    # ignora paths que são parte de caminhos maiores (ex: .claude/skills/...)
    path=$(echo "$raw" | grep -oE '^[[:space:]]*(skills|agents|commands|templates|docs|exemplos|\.claude)/[A-Za-z0-9_./\-]+\.md' | head -1 | sed 's/^[[:space:]]*//')
    [ -z "$path" ] && continue
    if [ ! -f "$REPO_ROOT/$path" ]; then
      echo -e "  ${RED}FALTA${NC} docs/skills-index.md -> $path"
      errors=$((errors + 1))
    fi
  done < docs/skills-index.md
else
  echo -e "  ${YELLOW}AVISO${NC}: docs/skills-index.md não encontrado"
  warnings=$((warnings + 1))
fi

echo ""
echo "=== 3/4 Verificando frontmatter de SKILL.md ==="
while IFS= read -r -d '' skill; do
  # Verifica frontmatter YAML com name e description
  if ! head -15 "$skill" | grep -qE '^name:[[:space:]]*[A-Za-z0-9_-]+'; then
    echo -e "  ${RED}SEM name${NC} $skill"
    errors=$((errors + 1))
  fi
  if ! head -15 "$skill" | grep -qE '^description:'; then
    echo -e "  ${RED}SEM description${NC} $skill"
    errors=$((errors + 1))
  fi
done < <(find .claude/skills -name 'SKILL.md' -type f -print0 2>/dev/null)

echo ""
echo "=== 4/4 Verificando índices × árvore de skills/ ==="
# Mesma regra de scripts/generate-claude-skills.sh e scripts/build-skill-catalog.js:
# skill é todo .md em skills/, menos README/INDEX/_* e menos o material de apoio
# que mora dentro de um diretório-skill (o que tem SKILL.md). Sem este passo, cada
# índice derivava sozinho e as contagens só batiam por compensação.
idx_tmp="$(mktemp -d)"
trap 'rm -rf "$idx_tmp"' EXIT

idx_slug() {
  echo "$1" | tr '[:upper:]' '[:lower:]' | sed 's/[^a-z0-9-]/-/g; s/--*/-/g; s/^-//; s/-$//'
}

while IFS= read -r f; do
  base="$(basename "$f")"
  case "$base" in README.md|INDEX.md|_*) continue;; esac
  if [ "$base" != "SKILL.md" ]; then
    d="$(dirname "$f")"; support=0
    while [ "$d" != "skills" ] && [ "$d" != "." ]; do
      [ -f "$d/SKILL.md" ] && support=1
      d="$(dirname "$d")"
    done
    [ $support -eq 1 ] && continue
  fi
  echo "$f"
done < <(find skills -type f -name '*.md') | LC_ALL=C sort > "$idx_tmp/tree"

tree_count=$(wc -l < "$idx_tmp/tree" | tr -d ' ')
echo "  árvore: $tree_count skills"

# Catálogo: mesmo conjunto de paths e "count" igual à árvore.
catalog="metadata/skills.catalog.json"
if [ -f "$catalog" ]; then
  grep -oE '"path": "[^"]+"' "$catalog" | sed 's/"path": "//; s/"$//' | LC_ALL=C sort > "$idx_tmp/catalog"
  while IFS= read -r p; do
    echo -e "  ${RED}FORA DO CATÁLOGO${NC} $p  (rode: npm run build-catalog)"
    errors=$((errors + 1))
  done < <(LC_ALL=C comm -23 "$idx_tmp/tree" "$idx_tmp/catalog")
  while IFS= read -r p; do
    echo -e "  ${RED}CATÁLOGO LISTA O QUE NÃO É SKILL${NC} $p  (rode: npm run build-catalog)"
    errors=$((errors + 1))
  done < <(LC_ALL=C comm -13 "$idx_tmp/tree" "$idx_tmp/catalog")
  catalog_count=$(grep -oE '"count": [0-9]+' "$catalog" | grep -oE '[0-9]+' | head -1)
  if [ "${catalog_count:-}" != "$tree_count" ]; then
    echo -e "  ${RED}CONTAGEM${NC} $catalog diz ${catalog_count:-?}, árvore tem $tree_count"
    errors=$((errors + 1))
  fi
else
  echo -e "  ${RED}FALTA${NC} $catalog"
  errors=$((errors + 1))
fi

# docs/skills-index.md: toda skill da árvore listada (o passo 2 já cobre o inverso).
if [ -f "docs/skills-index.md" ]; then
  grep -oE '^[[:space:]]*skills/[A-Za-z0-9_./-]+\.md' docs/skills-index.md \
    | sed 's/^[[:space:]]*//' | LC_ALL=C sort -u > "$idx_tmp/index"
  while IFS= read -r p; do
    echo -e "  ${RED}FORA DO SKILLS-INDEX${NC} $p"
    errors=$((errors + 1))
  done < <(LC_ALL=C comm -23 "$idx_tmp/tree" "$idx_tmp/index")
fi

# Espelho .claude/skills/: um diretório por skill, com o nome que o gerador dá.
if [ -d ".claude/skills" ]; then
  while IFS= read -r f; do
    if [ "$(basename "$f")" = "SKILL.md" ]; then
      idx_slug "$(basename "$(dirname "$f")")"
    else
      idx_slug "$(basename "$f" .md)"
    fi
  done < "$idx_tmp/tree" | LC_ALL=C sort > "$idx_tmp/expected"
  find .claude/skills -mindepth 2 -maxdepth 2 -name SKILL.md -type f \
    | sed 's#^\.claude/skills/##; s#/SKILL\.md$##' | LC_ALL=C sort > "$idx_tmp/mirror"
  while IFS= read -r s; do
    echo -e "  ${RED}FORA DO ESPELHO${NC} .claude/skills/$s  (rode: npm run generate-skills)"
    errors=$((errors + 1))
  done < <(LC_ALL=C comm -23 "$idx_tmp/expected" "$idx_tmp/mirror")
  while IFS= read -r s; do
    echo -e "  ${RED}ESPELHO SEM FONTE${NC} .claude/skills/$s  (rode: npm run generate-skills)"
    errors=$((errors + 1))
  done < <(LC_ALL=C comm -13 "$idx_tmp/expected" "$idx_tmp/mirror")
fi

# Números escritos à mão que sobraram: cada um conferido contra o que conta.
# docs/keywords-map.md — coluna de contagem por categoria × blocos do arquivo.
if [ -f "docs/keywords-map.md" ]; then
  while IFS='|' read -r _ _ file n _; do
    f=$(echo "$file" | grep -oE 'keywords/[a-z0-9-]+\.md' | head -1)
    [ -n "$f" ] || continue
    n=$(echo "$n" | tr -d ' ')
    real=$(grep -cE '^- path:' "docs/$f" 2>/dev/null || echo 0)
    if [ "$n" != "$real" ]; then
      echo -e "  ${RED}CONTAGEM${NC} docs/keywords-map.md diz $n para docs/$f, que tem $real"
      errors=$((errors + 1))
    fi
  done < <(grep -E '^\| .*keywords/[a-z0-9-]+\.md' docs/keywords-map.md)
fi

# site/index.html — número de cada área × itens que a área lista.
if [ -f "site/index.html" ]; then
  while IFS= read -r line; do
    echo -e "  ${RED}CONTAGEM${NC} site/index.html: $line"
    errors=$((errors + 1))
  done < <(awk '
    /<span class="area">/ { area=$0; sub(/.*<span class="area">/,"",area); sub(/<.*/,"",area)
                            num=$0; sub(/.*<span class="num">/,"",num); sub(/<.*/,"",num); n=0; inarea=1 }
    inarea && /<li class="skill">/ { n++ }
    inarea && /<\/details>/ { if (n != num) print "área \"" area "\" diz " num ", lista " n; inarea=0 }
  ' site/index.html)
fi

echo ""
if [ $errors -eq 0 ] && [ $warnings -eq 0 ]; then
  echo -e "${GREEN}OK${NC} - nenhum problema encontrado."
  exit 0
elif [ $errors -eq 0 ]; then
  echo -e "${YELLOW}$warnings aviso(s)${NC} - nenhum erro bloqueante."
  exit 0
else
  echo -e "${RED}$errors erro(s)${NC} e ${YELLOW}$warnings aviso(s)${NC}."
  exit 1
fi
