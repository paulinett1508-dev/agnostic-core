---
name: pre-implementation
description: "Pré-Implementação — Perguntas úteis para fazer antes de escrever código novo. Ajudam a evitar os problemas"
---

<!-- agnostic-core:generated — não editar; a fonte é .agnostic-core/skills/ -->

# Pré-Implementação

Perguntas úteis para fazer antes de escrever código novo. Ajudam a evitar os problemas
mais comuns: overengineering, duplicação, reinvenção da roda e arquivos monolíticos.
Vale consultar ao receber uma tarefa de implementação ou quando a solução parece complexa demais.

> **Precedência:** com o plugin `superpowers` do Claude Code ativo, use
> `superpowers:writing-plans` no lugar desta skill — a de lá é acoplada ao harness (plan mode,
> subagentes, worktree). Esta versão existe para quem não tem o plugin: Cursor,
> Copilot, Codex, ou Claude Code sem ele. Regra e exclusões prontas em
> [docs/precedencia-de-skills.md](../../docs/precedencia-de-skills.md).

## Escada de decisão (pare no primeiro degrau que resolve)

A escada roda depois de entender o problema (ler o código que a mudança toca,
traçar o fluxo real) — nunca no lugar disso. Ela decide *quanto código escrever*,
não substitui modularidade, testes ou análise de impacto (seções 4 e 5 abaixo).

1. Precisa existir? (YAGNI) — não: não escrever.
2. Já existe no codebase? — buscar (Grep por nome/comportamento) e
   reusar/estender em vez de duplicar.
3. Stdlib ou lib já instalada resolve? — consultar documentação oficial
   antes de implementar; confirmar versão da lib. Nunca adicionar dependência
   nova para meia dúzia de linhas.
4. Recurso nativo da linguagem/plataforma resolve? — usar o nativo. A ordem
   importa: componente da casa (degrau 2) vence widget nativo. No frontend, o
   critério de quando o nativo entra está em
   [`modern-web-guidance.md`](../frontend/modern-web-guidance.md).
5. Cabe em uma linha? — uma linha.
6. Só então: o mínimo necessário que resolve o problema, proporcional à
   sua complexidade real.

Nunca pular por economia: validação de trust-boundary, tratamento de erro,
segurança e acessibilidade. A escada é sobre preguiça na solução, nunca
sobre negligência.

Preguiça na solução, nunca na mudança:

- A mudança termina em tudo o que ela quebra: chamadores, testes, fixtures,
  configuração, exports. Diff curto que deixa chamador quebrado não é curto.
- Correção de bug: buscar todos os chamadores da função antes de editar e
  corrigir a causa uma vez, no código compartilhado.
- Código movido ou fundido leva junto o tratamento de erro e a validação.
- Lógica nova não trivial (ramo, laço, parser, dinheiro, segurança, script
  novo) sai com um teste pequeno ou um assert. Mudança trivial dispensa.
- Atalho consciente com limite conhecido vira comentário no código, no formato
  `shortcut: <o limite>, <quando evoluir>`, e entra no ledger de débito
  descrito em [`repo-overengineering-audit.md`](repo-overengineering-audit.md).

## Checklist detalhado (aprofunda os primeiros degraus da escada)

1 - Simplicidade (Anti-Overengineering)
- [ ] Existe uma solucao mais simples que resolve o mesmo problema?
- [ ] Estou criando abstracao para um unico caso de uso?
- [ ] A solucao e proporcional a complexidade do problema?
- [ ] Posso resolver com menos de 30 linhas usando o que ja existe?

2 - Reutilizacao (Sem Duplicacao)
- [ ] Busquei no projeto se funcao similar ja existe (Grep por nome/comportamento)
- [ ] Verifiquei se o modulo/utilitario ja resolve isso
- [ ] Encontrei codigo identico copiado de outro lugar no projeto?
- [ ] Se existe: estender/reusar em vez de duplicar

3 - Documentacao (Nao Reinventar a Roda)
- [ ] Consultei documentacao oficial da linguagem/framework antes de implementar
- [ ] Verifiquei se existe metodo nativo que faz o mesmo
- [ ] Confirmei que a biblioteca ja instalada nao resolve isso
- [ ] Versao da lib verificada (nao usar sintaxe de versao desatualizada)

## Checklist pós-decisão (não entra na escada — nunca é pulado)

4 - Modularidade (Sem Monolitos)
- [ ] Arquivo alvo tem menos de 300 linhas? (acima disso: considerar split)
- [ ] A funcao tem responsabilidade unica e clara?
- [ ] Estou misturando responsabilidades (ex: query + logica de negocio + resposta HTTP)?
- [ ] A funcao pode ser testada de forma isolada?

5 - Impacto (Sem Efeitos Colaterais)
- [ ] Identifiquei todos os arquivos que usam o que vou modificar (Grep)
- [ ] Mudanca quebra alguma funcionalidade existente?
- [ ] Testes existentes cobrem o que vou alterar?
- [ ] Existe rollback simples se der errado?

Checklist de Verificacao Antes de Criar Arquivo Novo
- [ ] Existe arquivo existente que poderia receber esse codigo?
- [ ] O novo arquivo tem nome em kebab-case e localizado no diretorio correto?
- [ ] Ha pelo menos um teste cobrindo o novo codigo?
- [ ] Dependencias necessarias ja estao instaladas (sem adicionar sem necessidade)?

## Padrões que pedem uma pausa
- "Vou criar uma classe base generica para..." → pode ser overengineering
- "Vou copiar esse bloco aqui e ajustar..." → duplicacao, extrair funcao
- "Acho que a sintaxe e assim..." → verificar documentacao primeiro
- "Esse arquivo esta ficando grande, vou colocar tudo aqui..." → avaliar split
- "Funciona, vou deixar o teste pra depois..." → testes agora, nao depois

## Comandos rápidos de verificação
- Buscar funcao similar: grep -rn "nomeFuncao\|comportamento" src/
- Ver tamanho do arquivo alvo: wc -l arquivo.js
- Verificar quem usa o que vou alterar: grep -rn "nomeDoQueVouAlterar" .
- Checar lib nativa: documentacao da linguagem/framework

Referencias
- https://martinfowler.com/bliki/Yagni.html (YAGNI - You Ain't Gonna Need It)
- https://en.wikipedia.org/wiki/Don%27t_repeat_yourself (DRY)
- https://en.wikipedia.org/wiki/Single-responsibility_principle (SRP)
- https://github.com/DietrichGebert/ponytail (Ponytail, MIT — origem da escada e das regras de "preguiça na solução")
