# Política de Segurança

## O que este repositório executa

O acervo é Markdown: skills, agents e commands são texto lido por um assistente,
não código que roda sozinho. O que executa na máquina de quem instala é pouco e
está listado aqui, porque é onde um problema de segurança faria estrago:

- **Instaladores** — `scripts/install.sh`, `scripts/install.ps1` e `scripts/npx-entry.js`.
- **Hooks** — `scripts/hooks/`, que o instalador registra nas configurações do
  assistente no projeto consumidor e que rodam a partir do submódulo.
- **Executáveis de skill** — scripts dentro de `skills/` que a própria skill
  manda rodar.
- **Templates com código** — `templates/` (workflows de GitHub Actions, Python).
- **Workflows reutilizáveis** — `.github/workflows/` chamados por outros repositórios.

## Como relatar uma vulnerabilidade

Não abra issue pública. Use o relato privado do GitHub: aba **Security** do
repositório → **Report a vulnerability**.

Inclua o arquivo afetado, o commit ou a versão, o passo a passo para reproduzir
e o impacto esperado (o que um atacante consegue fazer).

## O que conta como vulnerabilidade

- Script, hook ou workflow que executa algo além do que descreve, ou com mais
  permissão do que precisa.
- Instrução escondida numa skill que leve o assistente a vazar dado, executar
  comando ou desativar um freio sem o usuário saber.
- Segredo, credencial ou dado pessoal commitado.

Erro de conteúdo numa skill (recomendação ruim, link quebrado) não é
vulnerabilidade: abra uma issue comum.

## Versões suportadas

Só o branch `master` recebe correção. Quem instalou fixado num commit antigo
corrige atualizando o submódulo `.agnostic-core`.
