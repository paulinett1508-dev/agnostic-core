# Changelog

Todas as mudanças notáveis deste projeto são documentadas aqui.

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
versionamento [SemVer](https://semver.org/lang/pt-BR/).

## [Unreleased]

### Adicionado

- **`skills/design/redesenho-anti-slop/references/gates.md`** — gates verificáveis destilados do
  Hallmark (Nutlope, MIT) (#413): só os critérios que `sinais.md` e `verificacao.md` não
  cobriam, com limiar e correção, em três níveis — piso (não publica), reflexo (derrubável com
  motivo escrito) e acabamento (nunca bloqueia). Ficam de fora a ferramenta do Hallmark e, por
  decisão do acervo, a proibição de mono em metadados e de ilustração desenhada. Apontado por
  `sem-cara-de-ia` e pela fase de verificação da `redesenho-anti-slop`.

- **`skills/workflow/sabatina.md`** — entrevista implacável sobre um plano ou decisão (#413,
  primeira seleção do `mattpocock/skills`, MIT: skill `grilling`). O método:
  - o plano vira árvore de decisões;
  - as rodadas perguntam a fronteira inteira, numerada, com a resposta recomendada redigida para
    que "sim" a aceite;
  - fato é trabalho de quem pergunta, decisão é da pessoa;
  - a fronteira é recalculada a cada resposta;
  - termina com a árvore vazia e a confirmação de entendimento comum, antes de qualquer ação;
  - registro opcional de decisões duráveis em ADR.

  A precedência diante de `superpowers:brainstorming` fica escrita na skill e em
  `docs/precedencia-de-skills.md`.
- **`skills/security/repo-security-audit.md`** — auditoria de segurança do repositório inteiro,
  antes de lançamento (#413). Destilada do `cloudflare/security-audit-skill` (MIT), sem o harness:
  nada de agentes, scripts, schema JSON ou CI. O conteúdo:
  - **seis fases:** reconhecimento com mapa e ledger de cobertura; caça por unidade com crítica
    de cobertura; validação adversarial por quem não caçou; registro com campos por veredito;
    reverificação independente; relatório derivado;
  - **o teste do achado:** ator de menor confiança, entrada, controle, fronteira, afetado e
    resultado;
  - **vereditos:** confirmado, rejeitado e precisa validar (sem severidade, nunca estacionamento
    de especulação);
  - **severidade ancorada no impacto demonstrado;**
  - **10 anti-padrões;**
  - **exemplos:** um confirmado e um rejeitado.

  A `security-review` ganha o teste do achado e a refutação, e as keywords "auditar seguranca" e
  "security audit" passam para a skill nova.
- **`skills/audit/escada-de-decisao.md`** — a escada do Ponytail (MIT) vira skill técnica própria
  (#413; spec de julho revista em `docs/superpowers/specs/2026-07-24-ponytail-ladder-audit-design.md`).
  O conteúdo:
  - escopo antes de escrever;
  - os 6 degraus, com componente da casa vencendo o nativo;
  - "preguiça na solução, nunca na mudança";
  - o que nunca se corta;
  - níveis lite/full/ultra como texto;
  - exemplos.

  Sai da `pre-implementation`, que fica com modularidade e impacto. Assim a escada continua ativa
  quando o `superpowers` substitui a `pre-implementation`. A `repo-overengineering-audit` passa a
  usá-la como critério, e ela entra na seleção base de `install.sh`/`install.ps1`.
- **`skills/frontend/modern-web-guidance.md`** — Modern Web Guidance (Google Chrome, com Mozilla e
  Microsoft) destilado no formato da casa (#412): Baseline como critério de adoção (Widely
  available por padrão, alvo declarado no arquivo de instruções do agente), API de plataforma antes
  de reimplementação, fallback leve em vez de polyfill, pares legado → nativo do fluxo oficial de
  modernização e o método de **legacy scan** em 6 passos (delimitar, varrer, verificar no contexto,
  planejar antes de editar, trocar com fallback, revarrer e testar), com ou sem a CLI oficial. Os
  guias e a CLI não são vendorizados: ficam como referência opcional. Entra na seleção
  `.agnostic-skills` de projetos com frontend gerada por `install.sh`/`install.ps1`.
- **`skills/mcp/email-agentico-mcp.md`** — padrão para projetos que precisam de e-mail próprio
  com assistente de IA e/ou servidor MCP: a IA só propõe rascunho e o envio é sempre aprovado por
  pessoa (aprovação vinculada a hash do payload, expiração, uso único, deduplicação), nove
  ferramentas sem envio, chave MCP com escopo (caixas ∩ ferramentas ∩ permissões do dono), rate
  limit e checagem de `Origin`/`Host`, rascunho automático desligado por padrão e idempotente,
  defesa contra prompt injection por autoridade no código. Referência: `hieunc229/mailflare`
  (AGPL-3.0), só o padrão, sem cópia de código. **Não testado:** leitura de README, `AGENTS.md`,
  `AGENTIC.md`, doc de MCP e rota `/mcp`; `server.ts`, `auth.ts` e `tools.ts` não foram lidos.
- **`skills/design/redesenho-anti-slop/SKILL.md`** (+ `references/`: `sinais`, `passadas`,
  `verificacao`, `rtl`) e **`skills/workflow/redesenhar-tela.md`** (comando) — processo para
  **redesenhar uma tela que já existe** e tem cara de IA, de template ou está nua:
  auditoria de sinais, direção em 5 linhas com **pausa obrigatória de aprovação**, as 3 prévias
  claro/escuro só quando o layout muda (e como tratar refinamento de layout já escolhido), nove
  passadas ordenadas com critério de pronto mensurável (espaçamento, cor, ícones, texto,
  tipografia, layout, detalhes, visuais, movimento), verificação (capturas por largura × tema ×
  movimento, axe, teclado) e revisão do diff. Complementa `sem-cara-de-ia.md` (gerar do zero);
  esta é o processo sobre o que já existe. Método base adaptado do **Unslop** (Damir Sokolovsky,
  CC BY 4.0, <https://github.com/heydamir/unslop>), reescrito em português, com crédito, link e
  indicação das alterações. Acrescenta o que o original não cobre: **o erro oposto** (página só
  texto, sem imagem, ícone ou movimento, com o teste de ausência), **movimento com propósito**
  (regra que reconcilia o "sem loops" do Unslop com o pedido de animação: entrada única, exceção
  só se for o conceito da marca, sempre atrás de `prefers-reduced-motion`), **referência real do
  domínio** (abstração que perde o que define o objeto, com o teste de leitura cega),
  **fidelidade à identidade e ao material do cliente** antes dos do estúdio, **medir desempenho
  sem GPU por contagem de operações** (e sprites pré-renderizados em canvas) e **verificar em
  produção** (assets que dão 404 só no ambiente publicado). **Não testado:** a skill original não
  foi instalada nem executada por quem escreveu esta adaptação (os scripts dela não foram
  rodados), e a síntese não foi validada em outro projeto além daquele em que nasceu. Entry em
  `docs/skills-index.md`, `docs/keywords/design.md` (e contador em `docs/keywords-map.md`),
  `docs/resources.md` e `docs/como-auditar-uma-tela.md`.
- **`skills/design/design-grounding/SKILL.md`** + **`agents/reviewers/design-review.md`**
  (autoria propria) — extrai o design system real do codigo (com contagem de
  uso por cor/tipografia/espacamento/componente) pra um `DESIGN.md`, ancora
  numa referencia madura (shadcn/ui, Radix, Carbon...) distinguindo desvio
  deliberado de deriva, fecha o loop com screenshot cobrindo estados
  vazio/erro/loading/breakpoint estreito, e so entao delega auditoria
  continua a um subagent que audita contra o `DESIGN.md` (nunca contra gosto
  pessoal) e e explicitamente autorizado a devolver "sem violacoes". Resolve
  o problema de critica de design generica e inacionavel quando nao ha
  baseline documentada — complementa `skills/design-system/SKILL.md`
  (aquela e greenfield, esta e brownfield). Entry em `docs/skills-index.md`
  e `docs/keywords/design.md`.
- **`skills/audit/humanizer.md`** — remove marcas de escrita de IA
  (contrastes nao-X-mas-Y, fechamentos de uma linha, triades forcadas,
  travessoes em excesso, palavras infladas, formatacao decorativa, residuos
  de chatbot) em texto user-facing (README, PR, commit, docs, comentarios)
  sem alterar o conteudo. Adaptado de blader/humanizer (MIT). Entry em
  `docs/skills-index.md`, `docs/resources.md`,
  `docs/keywords/auditoria-e-qualidade.md` e `docs/agent-routing-guide.md`
  (secao Documentacao).
- **`metadata/skills.catalog.json` + `scripts/build-skill-catalog.js`** —
  catálogo compacto gerado (não escrito à mão) das 112 skills de `skills/`:
  `tags` extraídas de `docs/keywords/*.md`, `related` extraído das seções
  `## Skills Relacionadas` de cada skill (9 hoje), `superpowers_equivalent`
  extraído de `docs/precedencia-de-skills.md`. Existe pra selecionar skills de
  um projeto consumidor por stack/feature sem abrir os 112 arquivos nem
  depender de síntese externa — complementa, não substitui, o NotebookLM
  (que resolve pergunta de arquitetura/histórico sobre o acervo, não seleção
  mecânica). Uso documentado em `docs/skill-selection.md`; `npm run
  build-catalog` regenera após mudar skills/keywords/precedência.
- **`skills/mcp/notebooklm-harness.md` conectado e testado de ponta a ponta** —
  notebook "agnostic-core" criado, 187 fontes curadas (quase o acervo inteiro,
  já que aqui skill *é* o produto, não código de implementação separado),
  consulta de teste confirmou citações corretas. Achados registrados na skill:
  criação de notebook é sempre manual (nenhuma tool do MCP cria do zero,
  confirmado por teste ao vivo); fonte que cai em `status: "error"` não deve
  ser reenviada mais de uma vez (herda o erro em vez de corrigir, e o MCP não
  expõe `remove_source` — só `remove_notebook`, que apaga tudo). Mapa completo
  e hierarquia de fontes de verdade em
  `docs/references/notebooklm-knowledge-base.md`.
- **`docs/precedencia-de-skills.md`** — sete skills daqui cobrem o mesmo processo
  que skills do plugin `superpowers` do Claude Code (debugging sistemático, TDD,
  brainstorming, plano prévio, verificação antes de concluir, code review), e
  nenhuma delas mencionava o plugin. Com os dois ativos, "debugga isso" não tinha
  resposta definida. A regra: com o plugin ativo, as skills de processo dele têm
  precedência, porque são acopladas ao harness (plan mode, subagentes, worktree);
  sem o plugin, as daqui valem integralmente. Traz o bloco de exclusões pronto
  para o `.agnostic-skills`, porque precedência declarada não tira a skill
  preterida do system prompt. Cada uma das sete ganha a nota no corpo — depois do
  parágrafo de abertura, para não virar a `description` gerada.
- **`scripts/agnostic-router/parity.sh` + job `router-parity` no CI** — 38 casos
  comparando `router.py` e `router.js` em tier, fase e confiança. Enquanto houver
  dois motores mantidos à mão, é o que torna a duplicação defensável.
- **`.github/workflows/check-scripts.yml`** — parse de todo `.sh` (`bash -n`),
  `.ps1` (`Parser::ParseFile`) e `.js` (`node --check`) em `scripts/`. Os
  instaladores são a única coisa aqui que roda na máquina de outra pessoa, na
  raiz do repositório dela, e erro de sintaxe neles não aparecia em nenhum check.
- **`install.ps1` escreve `.agnostic-skills`** e chama o gerador bash quando acha
  `bash` no PATH; sem bash, avisa que a camada nativa não foi gerada e diz os
  comandos que resolvem. Antes o `.ps1` simplesmente não gerava — em silêncio.

### Corrigido

- **`templates/hermes/embassy_poller.py` falhava em silêncio.** Três defeitos, achados na
  investigação da `Amilcar-Constellation#289` (o poller ficou ~3 meses sem criar nenhuma issue
  `[embassy]` e ninguém percebeu): (1) criava a issue com a CLI `gh`, que o roteiro de deploy
  nunca checou — nem `--dry-run` nem a rodada de baseline a chamam, então o caminho real nunca era
  exercitado; agora usa a API REST (só biblioteca padrão). (2) em `push` e `release` o estado
  avançava **antes** de criar a issue e era salvo mesmo com falha, perdendo o evento para sempre;
  agora só avança depois do sucesso (e as issues fechadas registram a chave logo após cada
  despacho, sem duplicar no retry). (3) qualquer falha — token expirado/sem permissão, manifest
  ausente ou vazio, estado ilegível — saía com código 0; agora sai com 1 e grava
  `heartbeat.json` (`status` ok|error, `last_run`) a cada ciclo. Novo `--check` valida token,
  permissão de escrita no repo agregador e acesso a cada repo do manifest, sem criar issue.
  Testado contra um servidor GitHub simulado (16 cenários) em Python 3.11 e 3.14; **não testado**
  em Python 3.9 (mínimo declarado) nem contra a API real do GitHub.
- **Injeção de comando no template `.github/workflows/update-agnostic-core.yml`.**
  `VERSION` e as mensagens de commit do submódulo eram interpoladas com `${{ }}`
  direto no script bash e no `--body` do `gh pr create` — um commit ou `VERSION`
  com `"`, `$( )` ou crase executava no runner com `contents: write`. Agora os
  valores entram só via `env` e variável entre aspas, o log do git vai para
  arquivo em `$RUNNER_TEMP`, o corpo do PR vai por `--body-file` e `VERSION` é
  validada por regex antes do uso. Projetos que copiaram o template devem
  recopiar.
- **Os dois motores do agnostic-router decidiam diferente.** `\b` em JavaScript é
  ASCII-only: em `\bo que (é|e|significa)\b` não existe fronteira de palavra
  depois do `é`, então o marcador de maior peso do `explore` estava morto no motor
  JS — que é o que os hooks executam. `"o que é esse erro?"` ia para `sonnet/debug`
  no JS e `haiku/explore` no Python. Segundo caso: desempate de fase seguia a ordem
  de iteração, e as duas ordens diferiam (`_PHASE_LEXICON` no Python,
  `Object.values(WorkPhase)` no JS). Comportamento do Python inalterado nos dois
  fixes.
- **Poda alcança skill que mudou de categoria.** `skills/ai/fact-checker.md` virou
  `skills/behavioral/fact-checker.md`, e o diretório `ai-fact-checker` não é
  derivável de nenhum caminho existente hoje — ficava vivo no system prompt ao
  lado de `fact-checker`, com o texto de meses atrás. 13 por consumidor. O conjunto
  `OWNED` passa a incluir `git log --all --diff-filter=A -- 'skills/*'`.
- **`sk-ant-api03-real-key-here`** em `behavioral/ai-problems-detection` tinha forma
  de chave Anthropic completa e fez o pre-push de um consumidor abortar por
  detecção de segredo. Passa a usar a convenção de reticências que o acervo já
  adota em outros dois arquivos.
- **Nome próprio do ecossistema do autor em três arquivos distribuídos.** No
  `templates/github-workflows/embassy.yml` era bug, não só vazamento: a org fixa no
  `if:` que barra forks fazia o workflow nunca disparar para quem copiasse.
  `templates/hermes/embassy_sentinel.py` passa a ler `EMBASSY_REPO` do ambiente.
  `behavioral/agnostic-core-obrigatorio.md` troca a atribuição pelo racional
  genérico.

### Alterado

- **`docs/resources.md`** — registra o Hallmark (incorporado em `gates.md`) e o Impeccable
  (pbakaus, Apache-2.0) como **só referência**: o detector roda por hook e o catálogo tem
  telemetria, o que fere "nada roda sozinho"; adotar o detector é decisão de ferramenta do
  projeto (#413).

- **`skills/workflow/fecharsessao.md`** — passo 8 (handoff) ganha o delta da skill `handoff` de
  Matt Pocock (MIT) (#413):
  - **redigir segredos e dados pessoais antes de gravar,** porque o handoff é commitado e, em
    repositório público, é publicado;
  - **referenciar spec, issue, PR e commit** por caminho ou URL, em vez de copiar;
  - **aviso de retrato datado** no topo do modelo;
  - **seção opcional "Skills sugeridas".**

- **`skills/audit/systematic-debugging.md`** — delta da skill `diagnosing-bugs` de Matt Pocock
  (MIT) (#413), dentro das 4 fases que a skill já tem:
  - **Fase 1:** laço de feedback que fica vermelho no sintoma exato, montado antes de qualquer
    teoria, com o critério de pronto, o tratamento de bug intermitente, a redação de segredos e o
    "sem laço, não há hipótese".
  - **Fase 2:** minimizar um elemento por vez.
  - **Fase 3:** 3 a 5 hipóteses falseáveis e ranqueadas; instrumentação com uma variável por vez
    e log de debug com tag.
  - **Fase 4:** teste de regressão só na costura certa, e a limpeza.
  - Um anti-padrão novo.

- **`skills/testing/tdd-workflow.md`** — delta da skill `tdd` de Matt Pocock (MIT) (#413):
  - **costuras combinadas antes do primeiro teste**, cada uma com o que pega e o que deixa passar;
  - **anti-padrões:** preso à implementação, tautológico, mock que deriva da dependência real,
    fatia horizontal em vez de vertical;
  - **2 itens no checklist.**

  O ciclo red-green-refactor da skill fica como está. O "refactor fora do laço" do upstream não
  entrou.

- **`skills/audit/pre-implementation.md`** — delta do Ponytail (#413). A escada já tinha sido
  curada em julho, in-place, por decisão registrada em
  `docs/superpowers/specs/2026-07-24-ponytail-ladder-audit-design.md`. Agora entra só o que a
  versão atual do upstream tem a mais:
  - nunca adicionar dependência por poucas linhas;
  - componente da casa vence widget nativo (com ponte para `modern-web-guidance.md`);
  - "preguiça na solução, nunca na mudança": chamadores, testes e fixtures; causa corrigida uma
    vez no código compartilhado; código movido mantém erro e validação; lógica não trivial com
    teste ou assert;
  - atalho consciente comentado como `shortcut: <limite>, <quando evoluir>` e levado ao ledger.

  Crédito ao upstream (MIT) nas referências.
- **`skills/behavioral/advisor-checkpoints.md` + `skills/behavioral/model-routing.md`**
  — as duas skills passam a funcionar em conjunto para gastar menos token sem perder
  poder de resolução. O advisor encaminha a conversa inteira ao revisor, então o custo
  da chamada cresce com o contexto: `advisor-checkpoints` ganha **ECONOMIA DE TOKENS**
  (chamar cedo com contexto enxuto, declarar a decisão em aberto antes de chamar,
  evidência barata primeiro, orçamento por tarefa de 2 chamadas base mais 1 por
  travada, uma revisão do plano em vez de uma por subagent, handover antes da chamada
  final) e a matriz **QUANTO CHAMAR, POR TIER E POR RISCO**. `model-routing` ganha
  **JULGAMENTO OU EXECUÇÃO** (advisor para dificuldade de julgamento, tier e effort
  para dificuldade de execução, as duas quando há área obrigatória) e **ECONOMIA DE
  TOKENS NO ROTEAMENTO** (rotear por fase ou subagent porque o cache de prompt é por
  modelo, delegar o ruidoso ao Tier 3, brief curto e completo). Guarda-corpos
  explícitos: segurança, dados de produção, deploy, arquitetura e as chamadas em área
  obrigatória nunca são cortados. Os percentuais de custo do `model-routing` agora
  levam a ressalva de que são ordem de grandeza, não medição. Orçamento e matriz são
  política, a medir na conta de quem usa antes de apertar.
- **README assume que o acervo tem opinião.** Prometia "Navegue livremente",
  "Nenhum fluxo imposto", "o projeto se adapta ao acervo" — enquanto o `CLAUDE.md`
  abre com "Regra #0", "Proibido por default" e "Caveman ativo por padrão". A regra
  não estava errada; o README estava. Também documenta o rótulo **"Escopo:
  específica de ecossistema"**, hoje em `skills/automacao/sol-aquece-planetas.md`:
  o vocabulário dela (`/sol`, "planeta") é a interface de quem usa, então foi
  rotulada em vez de traduzida.
- **Regra #0 ganha o mecanismo que faltava.** Dizia valer "aqui ou em projetos que
  consomem este acervo" — reivindicação sem meio de execução, já que o `install.sh`
  usa os modelos neutros de `templates/project-bootstrap/` e nunca copia esse
  `CLAUDE.md`.
- **`docs/keywords-map.md` fatiado em `docs/keywords/<categoria>.md`** (19
  categorias, 100 skills). O `keywords-map.md` continua sendo o ponto de entrada
  — e continua no mesmo path, então nenhum consumidor precisa mudar o próprio
  `CLAUDE.md` — mas virou índice: protocolo de invocação + tabela categoria →
  arquivo, de **41 KB para 3 KB**. As categorias são lidas sob demanda. Um repo
  cujo `CLAUDE.md` manda ler o mapa no início de cada sessão deixa de pagar
  ~10k tokens por sessão para carregar 100 blocos de keywords, 99% deles sem
  relação com o assunto em pauta.
- `CLAUDE.md` e os três templates de `project-bootstrap` descrevem o novo
  carregamento sob demanda.

### Corrigido

- **`install.sh` grava `.agnostic-skills` pré-preenchido pelo stack detectado.**
  O gerador só filtra o que espelha quando esse arquivo existe, e nada o criava:
  na prática quase nenhum consumidor tinha um, e o acervo inteiro ia para o
  system prompt de toda sessão. Nunca sobrescreve um arquivo existente — seleção
  é decisão do projeto. Efeito medido num projeto React+Tailwind+Vitest+Vercel:
  51 skills espelhadas em vez de 112.
- **`generate-claude-skills.sh`: a poda agora alcança o legado.** Um diretório é
  removido quando não foi gerado agora e é comprovadamente nosso, por qualquer
  das três provas: está no manifesto anterior, carrega a marca
  `agnostic-core:generated` no corpo (nova, gravada em toda skill gerada), ou o
  nome é derivável de um arquivo do acervo sob o esquema atual (basename) ou o
  legado (caminho completo, até `e9fa143`). Fecha os dois vazamentos que o
  manifesto sozinho não cobria — troca de esquema de nomes e adoção tardia de
  `.agnostic-skills`. Num repo real: 223 diretórios espelhados, 112 deles órfãos
  do esquema antigo (`caveman` **e** `behavioral-caveman`, `code-review` **e**
  `audit-code-review`, …) consumindo 8,4 KB de descrição duplicada em cada
  sessão. Skill escrita à mão não satisfaz nenhuma das três provas e não é
  tocada.
- **`generate-claude-skills.sh` ignora material de apoio de skill-diretório.**
  Arquivo dentro de um diretório que tem `SKILL.md` (`references/`, `assets/`)
  é suporte da skill, não skill. Sem isso,
  `skills/audit/dead-code-auditor/references/checklist.md` virava uma skill de
  topo chamada `checklist` no prompt de todo consumidor.
- **`generate-claude-skills.sh` normaliza a description extraída.** Marcação
  Markdown crua (blockquote, marcador de lista, negrito, crase, espaço duplo)
  vazava para dentro do frontmatter e ocupava os 130 caracteres úteis sem
  informar o roteamento.

### Adicionado

- **Hooks técnicos do agnostic-router** (`UserPromptSubmit` + `Stop`) —
  `scripts/hooks/user-prompt-router.js` declara `[router: <tier> | fase=<fase> |
  conf=<conf>]` via `systemMessage` a cada prompt; `scripts/hooks/stop-router-update.js`
  fecha o ciclo lendo o transcript (resposta do assistente + arquivos tocados via
  `Edit`/`Write`/`NotebookEdit`) e chamando `update_session`. Implementa a lacuna
  que a própria skill do agnostic-router já apontava ("hooks tornam isso visível",
  antes só aspiracional). Estado de sessão persiste em
  `<tmp>/agnostic-router-state/<session_id>.json` entre os dois hooks.
- **`scripts/agnostic-router/router.js`** — porte 1:1 de `router.py` pra Node.js,
  sem dependências externas. Necessário porque os hooks do Claude Code rodam no
  processo local do usuário, que pode não ter `python3` instalado (Node é garantido,
  já que o próprio Claude Code roda sobre ele). Mesmo léxico, mesmos limiares,
  mesma lógica de fase/pressão/histerese/escalada forçada — validado rodando os
  casos de demo de `router.py` e comparando os tiers resultantes.
- Registrado automaticamente por `install.sh`/`install.ps1` em
  `~/.claude/settings.json` (respeita `--no-hook`).

## [1.2.0] - 2026-07-14

### Adicionado

- **Nova skill `skills/ai/agnostic-router.md`** — roteamento comportamental de
  modelo: decide o tier (haiku/sonnet/opus) pela **fase de trabalho**
  (explore/design/implement/debug/review/operate) + sinais + estado de sessão,
  em vez de keyword map. Determinístico, provider-agnostic, roda no orquestrador
  antes da chamada à API. Motor de referência em `scripts/agnostic-router/`
  (`router.py` + harness `eval.py`); racional e casos de borda em
  `docs/agnostic-router-design.md`.
- Roteamento **mesclado** nos comandos de sessão existentes
  (`skills/workflow/abrirsessao.md`, `fecharsessao.md`) — sem duplicar comandos.
- Protocolo de roteamento declarado no `CLAUDE.md` (o repo dogfooda a skill).
- Entradas em `docs/skills-index.md` e `docs/keywords-map.md`.

### Corrigido

- **`scripts/generate-claude-skills.sh`** — um comentário `# ...` dentro de um
  bloco ``` não é mais tratado como heading Markdown H1 ao extrair
  título/descrição (gerava descrição lixo na camada nativa).

### Alterado

- `npm run lint` exclui `.claude/skills` (camada gerada; o source-of-truth é
  `skills/`), evitando falsos positivos MD003 herdados.

## [1.1.1] - 2026-04-20

### Corrigido

- **CLAUDE.md curado para consumo público** — removido conteúdo autoral
  específico (lista de projetos pessoais em rollout de Eruda, workflow
  hardcoded nos orgs `paulinett1508-dev`/`Lab-Sobral-Dev`). Mantidas as
  regras genéricas (convenção de branch, uso de subagents, verificação
  antes de concluir, elegância). Conteúdo pessoal movido para
  `CLAUDE.internal.md` (gitignored, não distribuído).

## [1.1.0] - 2026-04-20

### Adicionado

- **Nova categoria `skills/communication/`** com `response-contract.md` —
  contrato de resposta para IA em desenvolvimento profissional: conciso,
  decisivo, sem firulas, anuncia antes de executar. Inclui bloco de
  instalação pronto pra copiar em `~/.claude/CLAUDE.md` com marcadores
  BEGIN/END idempotentes. Aplicável a Claude Code, Cursor, Copilot e similares.
- Entry em `docs/skills-index.md`, `commands/claude-code/COMMANDS.md` e
  `README.md` referenciando a nova categoria.

## [1.0.0] - 2026-04-18

Primeira versão pública distribuível.

### Adicionado

- **Instalador universal** `scripts/install.sh` com detecção automática de stack,
  flags `--template`, `--no-hook`, `--no-commit`, `--no-claude-skills`.
- **Instalador PowerShell** `scripts/install.ps1` (espelho do `.sh` para Windows).
- **Wrapper npm** `package.json` + `scripts/npx-entry.js` — permite
  `npx agnostic-core@latest init` em qualquer projeto Node.
- **Gerador de camada nativa** `scripts/generate-claude-skills.sh` — cria
  `.claude/skills/<nome>/SKILL.md` com frontmatter YAML para autodescoberta
  no Claude Code, mantendo os Markdown em `skills/` como fonte única da verdade.
- **Validação de integridade** `scripts/check-refs.sh` — verifica paths
  referenciados e frontmatter de `SKILL.md`.
- **CI GitHub Actions**:
  - `lint-markdown.yml` — markdownlint-cli2 em todo `**/*.md`.
  - `check-links.yml` — lychee para links internos e externos.
  - `check-refs.yml` — roda `check-refs.sh` a cada push/PR.
- **Convenções de projeto**: `.gitattributes`, `.editorconfig`, `.markdownlint.json`.

### Conteúdo

- 81+ skills em 18 categorias (security, frontend, backend, devops, audit, ai…).
- 16 agents especializados (reviewers, validators, generators, specialists).
- 18+ commands para Claude Code + 4 workflows (brainstorm, create, debug, deploy).
- 3 templates de bootstrap (`api-backend`, `frontend`, `fullstack`).
- 1 skill nativa Claude Code (`.claude/skills/eruda`).

### Corrigido

- Refs quebradas para `.agnostic-core/compliance/checklists/pre-deploy.md` em
  templates e commands — apontadas agora para
  `skills/devops/pre-deploy-checklist.md` (local canônico).
- Caminho `templates/project-bootstrap/CLAUDE.md` sem subpasta (não existia) —
  `docs/integration-guide.md` agora aponta para `fullstack/CLAUDE.md`.
- Referência `docs/CONTRIBUTING.md` em `skills-index.md` corrigida para
  `CONTRIBUTING.md` na raiz.
