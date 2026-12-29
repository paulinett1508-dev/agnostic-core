---
name: gates-em-camadas
description: "Gates em Camadas — verificação proporcional ao risco — Uso: qualquer repositório com gate local (sem CI hospedado ou com CI"
---

<!-- agnostic-core:generated — não editar; a fonte é .agnostic-core/skills/ -->

# Gates em Camadas — verificação proporcional ao risco

**Uso:** qualquer repositório com gate local (sem CI hospedado ou com CI caro/limitado) em que a bateria completa é desproporcional à maioria das mudanças. Esta skill guarda **só princípios reutilizáveis**. Caminhos, comandos, SLAs, cotas e a tabela de classificação de cada repo vivem no **anexo local** do repo — nunca aqui.

**Tese:** tudo-ou-nada é certo para o deploy e errado para o merge. A certeza total pertence ao commit que vai pra produção; o merge pede prova proporcional ao que o diff toca.

## Invariantes (não negociáveis em nenhum repo)

1. **Prova amarrada ao SHA exato** e a um formato único, lido por uma ferramenta externa somente-leitura. Quem escreve a prova e quem lê mudam **na mesma mudança coordenada** — formato novo sem leitor novo é prova invisível.
2. **Deploy só com o gate completo verde do SHA exato que será publicado**, com cada suíte rodada inteira, naquele SHA, com o banco de teste **recriado do zero**.
3. **Classificação pelo diff, nunca pela opinião de quem implementa.** O que não se classifica cai na classe mais alta.
4. **Nenhuma camada afrouxa a si mesma.** Mudança na regra é mudança de regra: registrada, versionada e aprovada pelo dono.
5. **Merge não publica.** Publicação é ato separado e deliberado (script local, ordem expressa). Se um repo violar isto (deploy automático no merge), esta skill não se aplica até corrigir.

## Classes de prova

- **merge-local** — mudança confinada: tipos do repo inteiro + testes relacionados (grafo de imports) + testes do módulo + núcleo crítico.
- **merge-ampla** — mudança que toca contrato compartilhado (pacotes internos, lockfile, configs, migrations/schema, autenticação, setup de testes, o próprio gate, contrato entre camadas, ou caminho não classificado): suítes completas dos apps afetados.
- **deploy-completo** — os passos todos, inteiros, sobre o SHA congelado do lote.

Regras das classes:
- **Completo substitui parcial do mesmo SHA; parcial nunca substitui completo.**
- **Prova parcial nunca pode aparecer como verde para um leitor antigo que ignore a classe.** Isso se garante com teste automatizado do formato, não com boa intenção.
- **No mesmo SHA, a falha de uma suíte não invalida a outra já verde** — a prova é por passo, dentro do mesmo SHA.
- **Reuso por hash de conteúdo só para passos puros e determinísticos** (build de pacotes, checagem de tipos). Suítes de teste **não** compõem prova entre execuções: o hash não captura estado do banco, ordem entre testes nem relógio.
- **Geografia da prova:** um arquivo por SHA, num **lar canônico que sobrevive à remoção de worktrees**, definido no anexo local. Prova que morre com o worktree é prova que some.

## Merge

- **Sem lock.** Monta-se o **commit candidato** (main atual + branch), testa-se o candidato e publica-se **esse** commit — o verde da branch sozinho não prova o resultado do merge.
- Se a main andou, o push falha e o candidato é refeito. No refazer: **build e tipos sempre**; testes só se repetem se o que entrou na main tocar os mesmos módulos ou a área ampla. O restante é coberto pelo completo do lote.
- Mudança só de documentação: basta a classificação do diff.

## Deploy

- Em **lote**: os merges seguem entrando e vão pro próximo lote, sem invalidar o SHA congelado do lote em verificação.
- **Migration é ensaiada** antes, em cópia do schema de produção com dados representativos.
- Execução completa periódica **sem cache** (ao menos semanal) contra falso-verde de cache.

## Emergência (hotfix)

1. **Primeiro avaliar rollback.** Hotfix é o plano B, não o A.
2. Se rollback não resolve: hotfix **a partir do commit em produção**, com **autorização nomeada** registrada e o **gate completo rodando em paralelo desde o início** — nunca "em seguida".
3. Mínimo antes de publicar: gate de merge + suíte completa do app afetado.
4. Completo vermelho depois = **rollback ou correção imediata**.
5. Existe **cota de emergências** (o número vive no anexo local). Estourada a cota, **congelam-se features — nunca o hotfix**.

## Main vermelha

- **Reverter primeiro.** Há um SLA local de reversão (valor no anexo).
- Janela curta e limitada pra achar o culpado, rodando **só os testes que falharam**. Não achou: **reverte todos os merges desde o último verde**. A investigação continua **fora da main**.
- **Migration já aplicada não se reverte às cegas**: avalia-se correção para frente.
- O último commit com completo verde **continua publicável** enquanto a main se normaliza.

## Núcleo crítico

- **Derivado do código**: boot da aplicação + rotas principais + testes marcados por módulo. Lista mantida à mão apodrece e está proibida como mecanismo principal.
- **O gate falha se um módulo não tiver teste marcado** — o conjunto se mantém sozinho.
- Autenticação e permissões são **piso obrigatório** em qualquer desenho local.

## Migração (nesta ordem, com flag de retorno em cada passo)

0. **Medir** o tempo por passo a partir das provas que o gate já grava. Premissa sem medição não vira desenho.
1. **Paralelizar** as suítes (shards com **um banco por shard**) e corrigir desperdícios conhecidos de cache/incremental.
2. **Reavaliar**: se o completo cair pra perto de ~20 min, parar e repensar — o seletor por impacto pode ser desnecessário.
3. **Seletor em modo sombra** (sugere a classe; o completo ainda roda; compara) por um período definido no anexo.
4. **Virar a regra** de merge; depois formalizar o lote de deploy e o reverter-primeiro.

## Anti-padrões (nomear quando aparecerem)

- Compor "completo" com provas de teste de execuções diferentes.
- Lock serializando merges (a fila vira o novo gate).
- Núcleo crítico curado por memória.
- Via de emergência sem cota, sem simultaneidade do completo e sem autorização nomeada.
- Bissectar na main enquanto todos os deploys esperam.
- Formato de prova novo sem o leitor atualizado na mesma mudança.
- Seletor por impacto adotado antes de medir e paralelizar.
