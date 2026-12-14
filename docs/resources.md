Recursos Externos

Referencias e ferramentas externas que complementam o agnostic-core.
Este arquivo lista apenas links — nenhum conteudo dessas fontes foi reproduzido aqui sem permissao explicita.

---

CURADORIA DE RECURSOS PARA CLAUDE CODE

awesome-claude-code
  URL: https://github.com/hesreallyhim/awesome-claude-code
  Descricao: Lista curada de 400+ ferramentas, skills, agents, hooks e workflows para Claude Code.
    Categorias: slash commands, CLAUDE.md templates, hooks, agents, workflows, MCP servers, editores.
  Licenca: CC BY-NC-ND 4.0
  Nota: a licenca proibe uso comercial e obras derivadas. Nao copie nem adapte o conteudo.
    Use como referencia para descobrir recursos; avalie a licenca de cada recurso individualmente.

---

SISTEMA DE WORKFLOW PARA DESENVOLVIMENTO COM IA

get-shit-done
  URL: https://github.com/gsd-build/get-shit-done
  Descricao: Sistema completo de context engineering para Claude Code. Previne context rot com
    contextos frescos por tarefa, goal-backward planning, wave-based parallelization e 12 agents.
    Inclui 38 slash commands NPX e protocolo de checkpoint para decisoes criticas.
  Licenca: MIT
  Incorporado ao agnostic-core:
    - skills/behavioral/goal-backward-planning.md (metodologia goal-backward e wave-based parallelization)
    - skills/behavioral/project-workflow.md (ciclo de 6 fases e artefatos por fase)
    - skills/behavioral/context-management.md (estrategia de contextos frescos e handover)
    - agents/generators/project-planner.md (gera ROADMAP.md e PLAN.md)
    - agents/reviewers/codebase-mapper.md (gera STACK.md, ARCHITECTURE.md, CONVENTIONS.md, CONCERNS.md)

---

DESIGN E UX

ui-ux-pro-max-skill
  URL: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
  Descricao: Base de dados de design intelligence com 99 UX guidelines em 17 categorias,
    68 estilos visuais, 96 paletas de cores, 57 combinacoes de fontes. Inclui CLI Python
    com BM25 search engine para descoberta de padroes de design.
  Licenca: MIT
  Incorporado ao agnostic-core:
    - skills/frontend/ux-guidelines.md (99 UX guidelines organizados por categoria e severidade)
    - skills/frontend/accessibility.md (WCAG 2.1 AA como baseline obrigatorio)
  Nota: o sistema completo (CLI, CSV databases, search engine) esta disponivel no repo original.
    O agnostic-core incorporou apenas os guidelines em formato Markdown para uso offline.

---

FRAMEWORK DE AGENTS IA

antigravity-kit
  URL: https://github.com/vudovn/antigravity-kit
  Descricao: Framework de templates de agentes IA para Antigravity IDE com
    20 agentes especialistas, 36 skills, 11 workflows e scripts de validacao.
    Cobertura forte em DevOps, mobile, SEO, database design e debugging.
  Licenca: MIT
  Incorporado ao agnostic-core:
    - agents/specialists/devops-engineer.md (metodologia de deploy e operacoes)
    - agents/specialists/database-architect.md (design de schema e selecao de plataforma)
    - agents/specialists/mobile-developer.md (desenvolvimento mobile touch-first)
    - agents/specialists/seo-specialist.md (SEO e otimizacao para IA generativa)
    - skills/devops/deploy-procedures.md (workflow de deploy em 5 fases)
    - skills/testing/e2e-testing.md (testes E2E com Playwright/Cypress)
    - skills/database/schema-design.md (design de schema e selecao de ORM)
    - skills/frontend/seo-checklist.md (checklist SEO e Core Web Vitals)
    - skills/frontend/tailwind-patterns.md (Tailwind v4 CSS-first)
    - skills/audit/systematic-debugging.md (debugging em 4 fases)
    - skills/security/penetration-testing.md (teste de penetracao PTES/OWASP)
    - skills/audit/validation-checklist.md (checklist de validacao consolidado)
    - commands/workflows/ (templates de workflow: brainstorm, debug, deploy, create)
    - docs/agent-routing-guide.md (guia de roteamento de agents)
  Nota: o agnostic-core incorporou apenas ideias e metodologias em formato Markdown.
    Scripts, CLI, configuracoes de IDE e conteudo de ui-ux-pro-max (ja incorporado
    de outra fonte) foram omitidos.

---

REMOCAO DE MARCAS DE ESCRITA DE IA

humanizer
  URL: https://github.com/blader/humanizer
  Descricao: Skill de Markdown puro que reescreve texto com "cara de IA" (contrastes
    nao-X-mas-Y, fechamentos de uma linha, triades forcadas, travessoes em excesso,
    palavras infladas, formatacao decorativa, residuos de chatbot) preservando 100%
    do conteudo. Baseado em "Signs of AI writing" (WikiProject AI Cleanup).
  Licenca: MIT
  Incorporado ao agnostic-core:
    - skills/audit/humanizer.md (25 padroes condensados em 5 categorias + fluxo de
      4 passos + regras de quando nao agir)
  Nota: o original tem antes/depois para todos os 25 padroes e modos de instalacao
    especificos de CLI/plugin; o agnostic-core manteve so o framework agnostico de
    deteccao/correcao, no formato checklist usado pelas demais skills de audit/.

---

REDESENHO DE TELAS COM CARA DE IA

unslop
  URL: https://github.com/heydamir/unslop
  Autor: Damir Sokolovsky (@heydamir)
  Descricao: Skill que audita uma tela com cara de IA, escreve uma direcao em 5 linhas,
    espera aprovacao e refaz em nove passadas ordenadas (espacamento, cor, icones,
    texto, tipografia, layout, detalhes, visuais, movimento).
  Licenca: CC BY 4.0 (uso e adaptacao permitidos, inclusive comercial, com credito ao
    autor, link do repositorio e indicacao das alteracoes)
  Incorporado ao agnostic-core (adaptacao propria em portugues, com alteracoes):
    - skills/design/redesenho-anti-slop/SKILL.md + references/ (sinais, passadas,
      verificacao, rtl)
    - skills/workflow/redesenhar-tela.md (comando com pausas de aprovacao)
  Acrescentado pela adaptacao: o erro oposto (pagina nua), movimento com proposito,
    ancoragem em referencia real do dominio, fidelidade a identidade do cliente,
    medicao de desempenho sem GPU e verificacao em producao.
  Nota: a skill original nao foi instalada nem executada por quem escreveu a
    adaptacao; os scripts de captura de pagina e de video "story" nao foram incorporados
    nem rodados. Repositorio com pouco mais de tres semanas de existencia na data da
    leitura; o plugin acompanha a branch main, sem versao fixa.

hallmark
  URL: https://github.com/Nutlope/hallmark
  Autor: Nutlope
  Descricao: Skill de build, redesign e audit de paginas contra os sinais de feito por
    maquina, com 71 gates em niveis (piso, reflexo, acabamento), linter proprio
    (sloplint) e catalogo de 50 temas.
  Licenca: MIT
  Incorporado ao agnostic-core (#413):
    - skills/design/redesenho-anti-slop/references/gates.md (so os criterios que o
      acervo nao cobria, reescritos em portugues, nos tres niveis)
  Nao incorporado: o linter, o carimbo no CSS, o log de builds, os temas e as revisoes
    em contexto novo (ferramenta). Por decisao do acervo, os gates que proibem mono em
    metadados e ilustracao desenhada.
  Nota: a issue #413 citava 57 gates e um verbo "study"; na leitura de 2026-12-14 sao
    71 gates e o verbo nao existe.

impeccable
  URL: https://github.com/pbakaus/impeccable
  Autor: Paul Bakaus
  Descricao: Vocabulario de design para o agente: 24 comandos (critique, audit, polish,
    bolder e afins), arquivos de contexto PRODUCT.md e DESIGN.md, e um detector
    deterministico de 63 regras de slop (CLI, CI com SARIF e hook no agente).
  Licenca: Apache-2.0
  Status: so referencia externa (#413). Nada incorporado.
  Por que nao: o detector e binario, roda por hook a cada edicao e o fluxo de novo
    design consulta um catalogo remoto com telemetria (opt-out). Isso fere "nada roda
    sozinho". Sobrepoe o Hallmark (que o cita como fonte) e as skills de design da casa.
  Se um projeto quiser o detector: e decisao de ferramenta daquele projeto, fora da
    curadoria do acervo. O detector conversa com os criterios de
    skills/design/redesenho-anti-slop/references/gates.md, mas nao os substitui.

---

ORIGEM DAS SKILLS INICIAIS

agnostic-core foi inicialmente alimentado com patterns extraidos de projetos reais.
Skills como api-hardening, owasp-checklist, query-compliance e pre-deploy-checklist foram
derivadas de boas praticas de producao e documentacao tecnica de codigo aberto.

Para contribuir com novas skills, consulte [CONTRIBUTING.md](../CONTRIBUTING.md).
