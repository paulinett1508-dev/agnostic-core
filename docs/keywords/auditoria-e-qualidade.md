# Keywords — Auditoria e Qualidade

Skills tecnicas exigem anuncio + confirmacao antes de executar (protocolo em [keywords-map.md](../keywords-map.md)).

---

[code-review]
- keywords: audite, auditar, revisar codigo, revisao de codigo, code review, rever o codigo, olhar o codigo, checar o codigo, dar uma olhada no codigo, passar o pente fino, review antes de mergear, revisao antes do pr, auditar pr, auditar diff
- path: skills/audit/code-review.md
- tipo: tecnica
- descricao: Checklist de revisao de codigo por categoria (logica, seguranca, performance, testes, legibilidade)

[instagram-e-ativos-do-cliente]
- keywords: falta conteudo do cliente, cliente nao mandou, aguardando o cliente, sem foto do produto, sem imagem, site vazio, secao em breve, placeholder no site, dado provisorio, precisa de banco de imagem, comprar foto, stock photo, cadê as fotos, instagram do cliente, catalogo do cliente, catalogo em pdf, linktree, endereco do cliente, cnpj do cliente, coletar material do cliente, enriquecer conteudo
- path: skills/audit/instagram-e-ativos-do-cliente.md
- tipo: tecnica
- descricao: Antes de inventar dado ou comprar banco de imagem, colher o que o cliente ja publicou (Instagram, Linktree, catalogo PDF, Google Meu Negocio) — endereco, CNPJ, fundacao, marcas e fotografia real

[systematic-debugging]
- keywords: debugar, depurar, investigar bug, nao consigo achar o bug, bug estranho, comportamento inesperado, erro que nao faz sentido, rastrear erro, investigar problema, bug hunting, caca ao bug, cacada de bugs, nao entendo o erro, reproduzir bug, isolar problema
- path: skills/audit/systematic-debugging.md
- tipo: tecnica
- descricao: Debugging em 4 fases: reproduzir, isolar, entender, corrigir

[refactoring]
- keywords: refatorar, refactoring, limpar codigo, codigo sujo, divida tecnica, technical debt, reorganizar codigo, reestruturar, simplificar codigo, codigo legado, melhorar estrutura, refactor seguro, codigo confuso
- path: skills/audit/refactoring.md
- tipo: tecnica
- descricao: 7 fases de decomposicao segura com plano incremental

[pre-implementation]
- keywords: antes de implementar, pre-implementation, verificar antes de codar, ja existe isso, duplicacao, checar antes, procurar antes de criar, existe algo parecido, verificar duplicidade, modularidade, impacto da mudanca
- path: skills/audit/pre-implementation.md
- tipo: tecnica
- descricao: Checklist pre-implementacao: duplicacao, modularidade e impacto (a escada de quanto codigo escrever vive em escada-de-decisao)

[escada-de-decisao]
- keywords: escada de decisao, yagni, solucao mais simples, menor mudanca, overengineering, nao reinventar a roda, preciso de dependencia, adicionar biblioteca, ponytail, codigo minimo, lazy senior, shortcut
- path: skills/audit/escada-de-decisao.md
- tipo: tecnica
- descricao: Menor mudanca completa: precisa existir? ja existe? stdlib/nativo? uma linha? so entao o minimo; preguica na solucao, nunca na mudanca

[repo-overengineering-audit]
- keywords: auditoria de repo inteiro, auditar overengineering, overengineering do projeto, debito tecnico, debt ledger, ledger de debito, auditoria retrospectiva, varredura do repo, auditoria de todo o codigo
- path: skills/audit/repo-overengineering-audit.md
- tipo: tecnica
- descricao: Varredura retrospectiva do repo inteiro por overengineering, com ledger de debito tecnico

[validation-checklist]
- keywords: checklist de validacao, validar implementacao, quick check, full check, verificacao completa, avaliacao completa, validacao rapida, verificar entregavel, pronto para review, ready to review, validar antes de enviar, checklist final
- path: skills/audit/validation-checklist.md
- tipo: tecnica
- descricao: Checklist consolidado de validacao: quick check e full assessment

[revisao-texto-ptbr]
- keywords: revisar texto, revisao de texto, ortografia, concordancia, acentuacao, texto em portugues, revisar conteudo, corrigir texto, erro de portugues, copy review, ptbr review, texto errado, revisar copia
- path: skills/audit/revisao-texto-ptbr.md
- tipo: tecnica
- descricao: Revisao de textos PT-BR: ortografia, concordancia, acentuacao e consistencia factual

[post-implementation-conformity]
- keywords: conformidade pos implementacao, codigo vs documentacao, consistencia cruzada, codigo igual a spec, implementacao conforme, codigo bate com docs, auditoria de conformidade, implementation matches spec, codigo conforme requisito
- path: skills/audit/post-implementation-conformity.md
- tipo: tecnica
- descricao: Auditoria de consistencia cruzada: codigo vs documentacao vs regras do projeto

[refactor-monolith]
- keywords: refatorar monolito, decomposicao de monolito, quebrar monolito, extrair modulo, separar responsabilidades, modularizar, decompor sistema, monolito para servicos, strangler fig, sistema legado modular
- path: skills/audit/refactor-monolith.md
- tipo: tecnica
- descricao: Decomposicao segura de monolito: incremental e sem interromper producao

[detect-hardcodes]
- keywords: hardcode, valor hardcoded, constante magica, magic number, magic string, valor fixo no codigo, credencial hardcoded, url hardcoded, detectar hardcode, remover hardcode, checar hardcodes, variavel de ambiente
- path: skills/audit/detect-hardcodes.md
- tipo: tecnica
- descricao: Identificar e classificar valores hardcoded no codigo-fonte

[senior-verification-protocol]
- keywords: senior aprovaria, senior review, regra dos 3 arquivos, pausa de elegancia, senior would approve, diff elegante, qualidade de senior, revisao senior, production ready, pronto para producao, codigo production-ready, um senior aprovaria isso
- path: skills/audit/senior-verification-protocol.md
- tipo: tecnica
- descricao: "Um senior engineer aprovaria esse diff?" + regra dos 3 arquivos para pausa de elegancia

[humanizer]
- keywords: humanizar texto, humanizar, texto com cara de ia, parece texto de ia, soa como chatbot, remover marcas de ia, tira cheiro de ia, ai writing tells, humanize text, sounds like ai, ai-generated prose, revisar texto gerado por ia, deixar o texto mais natural, tirar formalidade excessiva do texto, texto robotico, texto robotizado, tom de chatbot, residuo de chatbot
- path: skills/audit/humanizer.md
- tipo: tecnica
- descricao: Remove marcas de escrita de IA (encenacao, ritmo por regra, inflacao, formatacao decorativa, sobras de chat) sem alterar o conteudo

[dead-code-auditor]
- keywords: dead code, codigo morto, codigo orfao, orphan code, unused code, arquivo nao usado, funcao nunca chamada, dependencia nao usada, css nao usado, rota morta, env var nao usada, limpar codebase, vasculhar codigo nao usado
- path: skills/audit/dead-code-auditor/SKILL.md
- tipo: tecnica
- descricao: Varredura por codigo com ZERO referencias — funcao, arquivo, dependencia npm, CSS, rota ou env var nunca usados, seguro remover

[zombie-code-auditor]
- keywords: codigo zumbi, zombie code, bug que voltou, flag ainda ativa, fix que nao pegou, revert silencioso, kill incompleto, resurreicao de bug, por que isso ainda roda, incidente recorrente, causa raiz nao morta, handoff orfao
- path: skills/audit/zombie-code-auditor/SKILL.md
- tipo: tecnica
- descricao: Codigo/config/doc com referencia ATIVA que ainda executa ou e lido mas nao devia — kill incompleto com 2o caminho vivo, flag que substitui em vez de somar, revert por build/geracao automatica, doc orfao ainda alcancavel, incidente recorrente

[modular-audit-system]
- keywords: sistema de auditoria modular, dry audit, auditar modulo, auditoria de modulo, modular audit, auditoria sem duplicacao, orquestrador de auditoria, regras de auditoria, rules de auditoria, audit rules, registry de modulos, modules registry, auditoria escalavel, audit orchestrator
- path: skills/audit/modular-audit-system.md
- tipo: tecnica
- descricao: Padrao DRY de auditoria: skill orquestradora + rules files por dominio + registry JSON para escalar sem duplicacao
