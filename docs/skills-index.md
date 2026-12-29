Skills Index

Indice completo de todas as skills, agents e commands do agnostic-core.

Cada skill listada abaixo e um Markdown puro em `skills/`. Apos instalar o acervo
em um projeto, rode `bash .agnostic-core/scripts/generate-claude-skills.sh` (ou
deixe o `install.sh` rodar automaticamente) para gerar a camada nativa
`.claude/skills/<nome>/SKILL.md` com frontmatter YAML valido — o Claude Code
ira autodescobrir as skills e abrir o arquivo-fonte quando acionadas.

**Escolha o que espelhar.** Cada skill gerada ocupa uma linha no system prompt de
TODA sessao do projeto, relacionada ou nao a stack dele. A selecao vive em
`.agnostic-skills` na raiz do projeto — um padrao por linha (`backend/*`,
`frontend/react-*`, `!frontend/seo-checklist`).

O `install.sh` cria esse arquivo pre-preenchido pelo stack detectado, e nunca
sobrescreve um que ja exista: a selecao e decisao do projeto. Rodando o gerador
direto, sem passar pelo instalador e sem `.agnostic-skills`, o acervo inteiro e
espelhado (comportamento historico).

O acervo continua completo no submodulo: a selecao controla apenas o que e
pre-carregado, nao o que esta disponivel.

**Poda.** O gerador remove diretorios que ele mesmo criou e que nao pertencem
mais a selecao — inclusive os nomeados sob o esquema antigo (caminho completo,
ate `e9fa143`) e os que sobraram ao adotar `.agnostic-skills` depois de ja ter
espelhado tudo. Skill escrita a mao pelo projeto nunca e tocada; se sobrar algo
que o gerador nao reconhece, ele apenas avisa.

---

SKILLS (104)

Seguranca
  skills/security/api-hardening.md          Hardening de endpoints: autenticacao, headers, rate limiting, validacao de input
  skills/security/owasp-checklist.md        OWASP Top 10 com checklist por categoria e exemplos de correcao
  skills/security/penetration-testing.md    Teste de penetracao: PTES, OWASP ofensivo, priorizacao de vulnerabilidades
  skills/security/security-review.md        Revisao de seguranca diff-aware com filtragem de falsos positivos
  skills/security/repo-security-audit.md    Auditoria do repositorio inteiro pre-lancamento: 6 fases, teste do achado, validacao adversarial (destilada da Cloudflare)
  skills/security/politica-de-seguranca.md Principios para projetos seguros: diretrizes, politicas, governanca

Frontend
  skills/frontend/html-css-audit.md              Semantica HTML, qualidade de CSS, acessibilidade basica
  skills/frontend/css-governance.md              Variaveis CSS, escopo de seletores, prevencao de CSS global
  skills/frontend/accessibility.md               WCAG 2.1 AA: contraste, teclado, ARIA, formularios, movimento
  skills/frontend/ux-guidelines.md               17 categorias UX com severidade por item (adaptado de ui-ux-pro)
  skills/frontend/tailwind-patterns.md           Tailwind CSS v4: configuracao CSS-first, responsivo, dark mode, cores
  skills/frontend/react-performance.md           58 regras de performance React: waterfalls, bundle, SSR, re-renders
  skills/frontend/seo-checklist.md               SEO tecnico, Core Web Vitals, E-E-A-T, Schema Markup, GEO
  skills/frontend/internacionalizacao.md        i18n: externalizacao de strings, formatacao por locale, RTL, pseudo-localizacao
  skills/frontend/react-task-checklists.md      Checklists por tipo de tarefa React: CSS, componente, data fetching, estado, tipos, rotas, testes
  skills/frontend/dark-mode-tokens.md           Dark mode por padrao com CSS custom properties: tokens light/dark e implementacao next-themes
  skills/frontend/responsive-breakpoint-table.md  Tabela de responsividade por componente: regras explicitas mobile vs desktop
  skills/frontend/menos-e-mais.md               Protocolo de auditoria para reduzir poluicao visual: hierarquia, redundancia, espaco em branco
  skills/frontend/pwa-offline-patterns.md       Service worker, cache de shell, o que nunca cachear (dados sensiveis) e manifest.json
  skills/frontend/contraste-superficie-translucida.md  Contraste WCAG sobre painel translucido/overlay em imagem: por elemento, pior pixel, metodo junto do valor
  skills/frontend/eruda-mobile-debug.md      Debug mobile em projetos Vite via Eruda: console, network e DOM no dispositivo
  skills/frontend/css-cache-busting.md       Padrao ?v=X para CSS servido diretamente sem bundler: quando incrementar, diagnostico
  skills/frontend/modern-web-guidance.md     Nativo dentro do alvo Baseline antes de biblioteca/legado; legacy scan em 6 passos (destilado do MWG/Google)

UX/UI
  skills/ux-ui/principios-de-interface.md   Hierarquia visual, tipografia, cores, responsividade, estados de interface
  skills/ux-ui/ui-ux-quality-gates.md       5 quality gates obrigatorios para entrega de interface frontend
  skills/ux-ui/navegacao-sem-redundancia.md Padroes de navegacao sem redundancia: hierarquia, acesso direto, consistencia

Design
  skills/design/paper-mcp-workflow.md            Fluxo bidirecional Paper MCP: Claude Code cria designs no Paper e implementa frontend a partir deles
  skills/design/nano-banana-claude-workflow.md   Fluxo Claude Code + Nano Banana + Canva: geracao e edicao de imagens via MCP com separacao de camadas no Canva
  skills/design/visual-baseline.md               As tres camadas visuais (imagem, tipografia, icones) que separam projetos funcionais de profissionais
  skills/design/sem-cara-de-ia.md                Protocolo anti-generico: tells, causa-raiz e correcoes para frontend/UI nao parecer gerado por IA
  skills/design/design-grounding/SKILL.md        Extrai o design system real do codigo pra DESIGN.md, ancora em referencia madura e so entao habilita critica verificavel
  skills/design/fontes-de-referencia-de-ui.md    Onde buscar componente, movimento, curadoria e acabamento antes de desenhar tela; referencia nao e ponto de partida
  skills/design/pincel-generativo-p5brush.md     Ilustracao/animacao com traco de midia natural via p5.brush: builds incompativeis, 11 pinceis nativos, API e armadilhas
  skills/design/redesenho-anti-slop/SKILL.md     Processo para redesenhar tela existente: auditoria de sinais, direcao em 5 linhas com aprovacao, 9 passadas, verificacao; cobre pagina nua, movimento com proposito e producao
  skills/design/contraste-nao-mede-pulso.md     Razao WCAG mede legibilidade, nao percepcao de mudanca — para pulso use delta L*

Design System
  skills/design-system/SKILL.md             Planejamento colaborativo de design antes de execucao visual

Backend
  skills/backend/rest-api-design.md              Nomenclatura, HTTP methods, status codes, paginacao, versionamento
  skills/backend/error-handling.md               Hierarquia de erros, middleware centralizado, log vs expose
  skills/backend/financial-operations.md         Idempotencia, atomicidade e trilha de auditoria em operacoes financeiras
  skills/backend/domain-driven-design.md        DDD: bounded contexts, aggregates, domain events, linguagem ubiqua
  skills/backend/event-sourcing.md              Event Sourcing e CQRS: eventos imutaveis, projections, versionamento
  skills/backend/estrategias-de-migracao.md     Strangler Fig, Parallel Run, Branch by Abstraction, migracao de dados
  skills/backend/cdn-asset-validation.md        Detectar soft-404 em CDNs externas (HTTP 200 com corpo vazio) via curl -sI

Banco de Dados
  skills/database/query-compliance.md       Queries seguras, indices, transacoes, migrations
  skills/database/schema-design.md          Design de schema, normalizacao, selecao de ORM, indices, migrations seguras
  skills/database/orcamento-de-leituras-banco.md  Estimar leituras diarias de banco com cota (ex.: Firestore Spark): contagem do servidor, lote, falha isolada
  skills/database/migration-aplicada-nunca-se-edita.md  Editar migration ja aplicada trava a esteira inteira por checksum; a resposta e migration nova

Testes
  skills/testing/unit-testing.md            Padrao AAA, coverage 80%, mocking, casos de borda
  skills/testing/integration-testing.md     Banco isolado, testes de API, contratos, gerenciamento de dados
  skills/testing/tdd-workflow.md            Ciclo Red-Green-Refactor, quando aplicar, comportamentos vs linhas
  skills/testing/e2e-testing.md             Testes E2E: piramide, Page Object Model, Playwright/Cypress, CI
  skills/testing/gates-em-camadas.md        Prova por classe de risco: merge parcial, deploy completo, hotfix, main vermelha

Performance
  skills/performance/performance-audit.md   N+1 queries, indices, caching, render blocking
  skills/performance/load-testing.md        Tipos de teste, SLA (p95/p99), k6, Artillery, analise de resultados

Cache
  skills/cache/estrategias-de-cache.md     Cache por tipo de problema: camadas L1-L3, cache-aside, TTL, invalidacao, Redis keys, trade-offs

DevOps
  skills/devops/pre-deploy-checklist.md     Checklist de pre-deploy: testes, seguranca, migracao, rollback
  skills/devops/deploy-procedures.md        Procedimentos de deploy: plataformas, 5 fases, rollback, zero-downtime
  skills/devops/observabilidade.md         Observabilidade: logs estruturados, metricas RED/USE, tracing, alertas
  skills/devops/containerizacao.md         Containerizacao: Dockerfile, multi-stage, Docker Compose, seguranca
  skills/devops/monorepo.md                Monorepo: workspaces, dependencias internas, CI seletivo, CODEOWNERS
  skills/devops/claude-code-statusline.md  Statusline customizada do Claude Code: projeto, modelo, contexto%, session ID
  skills/devops/restricted-shell-scripting.md  Automatizar SSH em appliances com menu restrito (pfSense etc): PTY sem sshpass, tcsh sem redirect POSIX, base64 p/ evitar escaping, API nativa > edicao manual de config
  skills/devops/deploy-script-hardening.md  Deploy script em host compartilhado: lock PID+staleness, script que se automodifica no proprio git pull (exec self-reexec, trap nao sobrevive), verificar escopo da credencial antes de automatizar escrita
  skills/devops/nginx-https-host-compartilhado.md  HTTPS em nginx com varios sites na mesma VPS: listen com IP explicito igual aos vizinhos, certbot webroot, reversao automatica, verificar vizinhos
  skills/devops/monitor-site-estatico-email.md  Relatorio semanal e alertas por e-mail a partir do log do nginx: cron, alerta so em mudanca de estado, SMTP Workspace com senha de app e alias, sem IPs (LGPD)

Git
  skills/git/commit-conventions.md          Conventional Commits, tipos, breaking changes, commitlint
  skills/git/branching-strategy.md          Trunk-based vs GitFlow, nomenclatura, protecao de branch
  skills/git/pr-template.md                 PULL_REQUEST_TEMPLATE.md, processo de review, boas praticas
  skills/git/github-profile/SKILL.md       GitHub user profiles: stats, repositorios, atividade recente
  skills/git/delete-merged-branches.md     Higienizacao de branches remotas mergeadas via PR: dry-run, protegidas, gh CLI
  skills/git/git-commit-push.md            Protocolo operacional de 6 fases: analise, validacoes, mensagem, staging, push, merge
  skills/git/subagentes-paralelos-e-git.md     Paralelizar edicao sim, commit nao — um working tree e um indice do git so

Documentacao
  skills/documentation/technical-docs.md    README, ADR, JSDoc, CHANGELOG (Keep a Changelog)
  skills/documentation/openapi-swagger.md   Schema OpenAPI 3.1, autenticacao, validacao no CI

Auditoria
  skills/audit/code-review.md                      Checklist de revisao de codigo por categoria
  skills/audit/instagram-e-ativos-do-cliente.md    Colher Instagram, Linktree e catalogo do cliente antes de inventar dado
  skills/audit/pre-implementation.md               Verificar antes de implementar: duplicacao, modularidade, impacto
  skills/audit/escada-de-decisao.md                Menor mudanca completa: escada YAGNI → reuso → stdlib/nativo → uma linha → minimo; niveis lite/full/ultra (destilada do Ponytail)
  skills/audit/refactoring.md                      7 fases de decomposicao segura com plano incremental
  skills/audit/systematic-debugging.md             Debugging em 4 fases: reproduzir, isolar, entender, corrigir
  skills/audit/validation-checklist.md             Checklist consolidado de validacao (quick check + full check)
  skills/audit/revisao-texto-ptbr.md              Revisao de textos PT-BR: ortografia, concordancia, acentuacao, consistencia factual
  skills/audit/post-implementation-conformity.md  Auditoria de consistencia cruzada: codigo vs documentacao vs regras do projeto
  skills/audit/refactor-monolith.md               Decomposicao segura de monolito: incremental, sem interromper producao
  skills/audit/detect-hardcodes.md                Identificar e classificar valores hardcoded no codigo-fonte
  skills/audit/senior-verification-protocol.md    "Um senior engineer aprovaria esse diff?" + regra dos 3 arquivos para pausa de elegancia
  skills/audit/humanizer.md                       Remover marcas de escrita de IA em texto user-facing sem alterar o conteudo
  skills/audit/documentation-hygiene.md           Auditoria/limpeza de docs: limbo invertido, 5 vereditos, fonte-unica, ondas
  skills/audit/repo-overengineering-audit.md      Varredura retrospectiva do repo inteiro por overengineering, com ledger de debito tecnico
  skills/audit/dead-code-auditor/SKILL.md         Codigo/arquivo/dependencia com ZERO referencias: funcao nunca chamada, import morto, CSS nao usado
  skills/audit/zombie-code-auditor/SKILL.md       Codigo/config/doc com referencia ATIVA que ainda roda mas nao devia: kill incompleto, flag que substitui em vez de somar, revert por geracao automatica
  skills/audit/modular-audit-system.md            Padrao DRY de auditoria: skill orquestradora + rules separados + registry JSON

Node.js
  skills/nodejs/nodejs-patterns.md          Estrutura MVC, graceful shutdown, env validation, connection pooling
  skills/nodejs/express-best-practices.md   Ordem de middleware, CORS, rate limiting, validacao de input

Python
  skills/python/python-patterns.md          venv, src layout, black/ruff/mypy, type hints, logging
  skills/python/python-scripts.md           argparse, --dry-run, idempotencia, exit codes, logs no stderr

AI / LLM
  skills/ai/ai-integration-patterns.md      API keys, retry, cache, prompt injection, PII, fallback
  skills/ai/agnostic-router.md              Roteamento comportamental de modelo (tier barato/medio/caro) por fase de trabalho + estado de sessao, nao por keyword
  skills/ai/system-one-decision-models.md   Decisao estruturada fora do LLM generativo: choice/score/noul, fan-out, confidence-gated routing, composite scoring (ref.: TypeSafe/Jev)
  skills/ai/project-status.md               Painel de contexto do projeto no terminal: ativa no inicio da sessao e sob demanda via /status

MCP / Integracoes
  skills/mcp/ideias-de-mcp.md               Ideias de MCP servers: quando criar, categorias, seguranca, estrutura minima
  skills/mcp/github-app-install.md           GitHub App do Claude Code: /install-github-app, acesso a issues/PRs/branches
  skills/mcp/notebooklm-harness.md           NotebookLM (gemini-notebook-mcp) como base de conhecimento curada: auth, curadoria de fontes, hierarquia de fontes de verdade e roteamento de consulta
  skills/mcp/dependency-health-audit.md      Auditoria mensal via MCP: mudancas de API, deprecations e CVEs antes de virarem bugs
  skills/mcp/email-agentico-mcp.md           E-mail proprio com assistente de IA e servidor MCP: IA propoe rascunho, envio sempre revisado por pessoa (aprovacao com hash, chave MCP com escopo, rascunho automatico)
  skills/browser-mcp/SKILL.md               Browser MCP + Chrome DevTools MCP: automacao de browser e debug tecnico direto do Claude Code

Plataformas
  skills/platforms/cloudflare/cloudflare-patterns.md  Cloudflare Workers, Pages, D1, KV, R2, Durable Objects: padroes e limites
  skills/platforms/replit/replit-patterns.md           Replit: padroes, limites e boas praticas
  skills/platforms/vercel/vercel-patterns.md           Vercel: padroes, limites e boas praticas de deploy

Automacao
  skills/automacao/automacoes-uteis.md       Ideias de automacoes para tarefas repetitivas de desenvolvimento
  skills/automacao/git-auto-push-hook.md     Hook PostToolUse para auto-push apos commit do Claude com backoff exponencial
  skills/automacao/planning-gate-hooks.md    Trio de hooks que bloqueia Edit/Write ate TaskCreate/TodoWrite (planning enforcement)
  skills/automacao/ocr-tabelas-giradas.md    OCR de livro rasterizado: achar paginas giradas (OSD), extrair tabela pela grade com OCR por celula, limpar ruido sem apagar texto
  skills/automacao/sol-aquece-planetas.md    Sequencia de ativacao de repo: agnostic-core + CLAUDE.md + .gitignore + CI + HANDOFF.md
  skills/automacao/transcricao-midia-local.md  Transcrever audio/video localmente (whisper+ffmpeg) sem gastar tokens multimodais nem enviar midia pra nuvem

Comportamental
  skills/behavioral/caveman.md                  Compressao de output: ~75% menos tokens mantendo 100% de precisao tecnica
  skills/behavioral/cognitive-modes.md          6 modos cognitivos: STEELMAN, RED TEAM, FORCE MULTIPLIER, DEVIL'S ADVOCATE, RUBBER DUCK, SCAMPER
  skills/behavioral/response-contract.md        Contrato de resposta para IA: conciso, decisivo, sem firulas, anuncia antes de executar
  skills/behavioral/fact-checker.md             Verificar afirmacoes sobre codigo com fontes primarias
  skills/behavioral/prompt-engineering.md       Anatomia de prompt, temperatura, few-shot, versionamento
  skills/behavioral/model-routing.md            Roteamento de modelos por tipo de tarefa: opus, sonnet, haiku; advisor para julgamento, tier para execucao; economia de tokens
  skills/behavioral/advisor-checkpoints.md      Chamar o advisor (revisor mais forte) antes da abordagem e antes de concluir; areas obrigatorias por projeto; orcamento de chamadas e quanto chamar por tier
  skills/behavioral/ai-problems-detection.md    5 anti-patterns de IA ao codar: deteccao e correcao
  skills/behavioral/goal-backward-planning.md   Goal->Truths->Artifacts, waves, checkpoint protocol
  skills/behavioral/project-workflow.md         Ciclo de 6 fases, artefatos por fase, decision fidelity
  skills/behavioral/context-management.md       Context rot, contextos frescos, handover protocol
  skills/behavioral/context-audit.md            Auditoria de contexto automatico: diagnostico, tecnicas de reducao e bloat de tokens
  skills/behavioral/claude-code-productivity.md Produtividade no Claude Code: @mentions, historico, /stats, /init, subagents, LSP
  skills/behavioral/gestao-de-incidentes.md     Resposta estruturada a incidentes em producao: severidade, resposta, postmortem
  skills/behavioral/sais-principle.md           Framework S.A.I.S: Solicitar->Analisar->Identificar->Alterar antes de tocar codigo existente
  skills/behavioral/auto-learning-lessons.md    Documentar correcoes em LESSONS.md e promover erros recorrentes a regras do projeto
  skills/behavioral/planning-mode-enforcement.md Protocolo de planejamento obrigatorio antes de codigo: 3 fases, gate de TaskCreate/TodoWrite
  skills/behavioral/agnostic-core-obrigatorio.md Regra dura: nunca escrever codigo de implementacao num repo sem confirmar que .agnostic-core existe ali como submodulo

---

AGENTS (17)

Reviewers
  agents/reviewers/security-reviewer.md    Revisao de seguranca com severidades CRITICA/ALTA/MEDIA/BAIXA
  agents/reviewers/frontend-reviewer.md    Revisao HTML/CSS/JS com WCAG 2.1 AA e UX guidelines
  agents/reviewers/code-inspector.md       Code review metodologico (SPARC)
  agents/reviewers/test-reviewer.md        Coverage, design de testes, testes sem assertion, status APROVADO/BLOQUEAR
  agents/reviewers/performance-reviewer.md N+1, indices, cache ausente, prioridade por ROI
  agents/reviewers/codebase-mapper.md      Gera STACK.md, ARCHITECTURE.md, CONVENTIONS.md, CONCERNS.md
  agents/reviewers/architecture-reviewer.md Revisao de decisoes arquiteturais: DDD, event sourcing, monorepo, migracoes
  agents/reviewers/design-review.md        Audita diff visual contra o DESIGN.md do projeto (gerado por design-grounding), violacao vs lacuna

Validators
  agents/validators/migration-validator.md Lock risk, reversibilidade, destrutividade, status APROVADO/AJUSTAR/BLOQUEAR

Generators
  agents/generators/boilerplate-generator.md  Estrutura inicial de projeto com submodulo agnostic-core
  agents/generators/project-planner.md        ROADMAP.md + PLAN.md com goal-backward e waves
  agents/generators/docs-generator.md         README, ADR, CHANGELOG, OpenAPI a partir do codigo
  agents/generators/ui-designer.md            Design de UI no Paper via MCP tools (sem escrever arquivos)

Specialists
  agents/specialists/devops-engineer.md       Deploy, infraestrutura, rollback, zero-downtime, emergencia
  agents/specialists/database-architect.md    Schema design, selecao de plataforma/ORM, indices, migrations
  agents/specialists/mobile-developer.md      Mobile touch-first, offline, 60fps, React Native/Flutter
  agents/specialists/seo-specialist.md        SEO tecnico, Core Web Vitals, E-E-A-T, GEO

---

COMMANDS (18)

Claude Code -- commands/claude-code/COMMANDS.md
  Security Audit            -> security-reviewer agent
  Frontend Review           -> frontend-reviewer agent
  Pre-Deploy Check          -> pre-deploy-checklist skill
  Database Review           -> query-compliance skill
  Generate Boilerplate      -> boilerplate-generator agent
  Code Inspector (SPARC)    -> code-inspector agent
  OWASP Security Check      -> owasp-checklist skill
  Performance Audit         -> performance-audit skill
  Pre-Implementation Check  -> pre-implementation skill
  Refactoring Plan          -> refactoring skill
  CSS Governance Check      -> css-governance skill
  Financial Operations Review -> financial-operations skill
  Fact Check                -> fact-checker skill
  Project Planner           -> project-planner agent
  Codebase Mapper           -> codebase-mapper agent
  UX Audit                  -> ux-guidelines skill
  Accessibility Check       -> accessibility skill
  Test Review               -> test-reviewer agent
  Performance Review        -> performance-reviewer agent
  Migration Validate        -> migration-validator agent
  Generate Docs             -> docs-generator agent
  REST API Review           -> rest-api-design skill
  Commit Convention Check   -> commit-conventions skill
  Node.js Review            -> nodejs-patterns + express-best-practices

Cursor -- commands/cursor/COMMANDS.md
  .cursorrules template + 8 prompts de chat

Generic -- commands/generic/scripts.md
  Auditoria de seguranca, diagnostico de banco, analise git, Makefile template, GitHub Actions snippets

---

WORKFLOWS (5)

  commands/workflows/brainstorm.md   Explorar opcoes e tomar decisoes antes de implementar
  commands/workflows/create.md       Criar nova aplicacao ou feature completa do zero
  commands/workflows/debug.md        Investigacao sistematica de bugs
  commands/workflows/deploy.md       Processo de deploy seguro e verificavel
  commands/workflows/liste-pr-github.md   Listar PRs do GitHub com filtros por data (bash+Python, sem dep de gh CLI)

---

TEMPLATES (3)

  templates/project-bootstrap/api-backend/CLAUDE.md  API REST (Node.js / Python)
  templates/project-bootstrap/frontend/CLAUDE.md     Frontend (React / Vue / Svelte)
  templates/project-bootstrap/fullstack/CLAUDE.md    Fullstack (tambem usado como generico)

---

COMPLIANCE

  skills/devops/pre-deploy-checklist.md    Checklist obrigatorio antes de cada deploy
  skills/security/politica-de-seguranca.md Politica de seguranca do projeto

WORKFLOW (3)

  skills/workflow/fecharsessao.md   Encerramento robusto de sessao: git audit+push, fechar issues, handoff automatico, auditoria periodica de overengineering (3+ dias), memórias, zero limbo
  skills/workflow/abrirsessao.md    Retomada robusta de sessao com orcamento de contexto: hora real, git, fila prioritaria, backlog, handoff, briefing
  skills/workflow/redesenhar-tela.md  /redesenhar-tela: redesenho de tela existente em etapas, com pausas obrigatorias de aprovacao (direcao, previas, aceite, publicacao)
  skills/workflow/sabatina.md       Sabatina de plano: arvore de decisoes, rodadas pela fronteira com resposta recomendada, fatos buscados por quem pergunta (destilada do grilling/Pocock)

---

DOCS (7)

  CONTRIBUTING.md                  Como contribuir com novas skills (raiz do repo)
  docs/resources.md                Recursos externos e referencias com notas de licenca
  docs/integration-guide.md        Como adicionar o agnostic-core a qualquer projeto
  docs/agent-routing-guide.md      Guia de roteamento: qual agent/skill usar para cada tarefa
  docs/precedencia-de-skills.md    Quem manda quando o acervo sobrepoe o plugin superpowers
  docs/skills-index.md             Este arquivo
