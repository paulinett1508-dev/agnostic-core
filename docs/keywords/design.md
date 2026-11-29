# Keywords — Design

Skills tecnicas exigem anuncio + confirmacao antes de executar (protocolo em [keywords-map.md](../keywords-map.md)).

---

[paper-mcp-workflow]
- keywords: paper mcp, design no paper, criar wireframe, wireframe claude, paper tool, design tool mcp, ferramenta de design mcp, criar mockup, fluxo paper, design antes de codar, wireframe primeiro, design system paper, paper figma
- path: skills/design/paper-mcp-workflow.md
- tipo: tecnica
- descricao: Fluxo bidirecional Paper MCP: criar designs no Paper e implementar frontend a partir deles

[nano-banana-canva-workflow]
- keywords: nano banana, canva mcp, gerar imagem, editar imagem, imagem com ia, canva claude, canva workflow, nano banana canva, criar banner, editar foto, canva integration, geracao de imagem, imagem de produto
- path: skills/design/nano-banana-claude-workflow.md
- tipo: tecnica
- descricao: Claude Code + Nano Banana + Canva MCP: geracao e edicao de imagens com separacao de camadas

[visual-baseline]
- keywords: baseline visual, camadas visuais, imagens do projeto, tipografia do projeto, icones do projeto, projeto profissional, visual profissional, polish visual, polimento visual, acabamento visual, camada de imagem, camada de tipografia, aparencia profissional
- path: skills/design/visual-baseline.md
- tipo: tecnica
- descricao: 3 camadas visuais (imagem, tipografia, icones) que separam projetos funcionais de profissionais

[sem-cara-de-ia]
- keywords: cara de ia, cara de feito em ia, parece gerado por ia, design generico, visual generico, ai look, ai generated design, parece template, cara de template, gradiente roxo, gradiente indigo, glassmorphism, tudo centralizado, design sem personalidade, nao parecer ia, evitar visual de ia, ai slop, generic ui, cara de ia no frontend
- path: skills/design/sem-cara-de-ia.md
- tipo: tecnica
- descricao: Protocolo anti-generico: tells, causa-raiz e correcoes para frontend/UI nao parecer gerado por IA

[fontes-de-referencia-de-ui]
- keywords: fontes de referencia de ui, referencia de design, repertorio de design, onde buscar referencia, inspiracao de ui, componente pronto, biblioteca de componentes react, galeria de landing pages, referencia de animacao, curadoria de sites, 21st.dev, react bits, motionsites, godly, awwwards, nao comecar do zero, comecar do zero no design, moodboard de ui
- path: skills/design/fontes-de-referencia-de-ui.md
- tipo: tecnica
- descricao: Mapa de onde buscar componente, movimento, curadoria e acabamento antes de desenhar tela, separando referencia de ponto de partida

[design-system]
- keywords: design system, sistema de design, biblioteca de componentes, component library, tokens de design, design tokens, planejar design system, criar design system, atomic design, figma tokens, storybook, componentes reutilizaveis
- path: skills/design-system/SKILL.md
- tipo: tecnica
- descricao: Planejamento colaborativo de design system antes de execucao visual

[design-grounding]
- keywords: melhorar o visual, padronizar a ui, revisar o design, revisao de design, esta feio, esta inconsistente, visual inconsistente, critica de tela, critica visual, auditoria de acessibilidade, criar design system, documentar design system, extrair design system, handoff para dev, handoff de design, nao tenho repertorio de design, nao sei avaliar o design, design.md, DESIGN.md, ancorar em design system, shadcn ui base, radix themes, auditar contra design system, plugin design canvas, usar o plugin de design, revisar antes do pr visual, design ja implementado inconsistente, sistema visual implicito, tokens de design ja existentes no codigo
- path: skills/design/design-grounding/SKILL.md
- tipo: tecnica
- descricao: Extrai o design system real do codigo (com contagem de uso) pra DESIGN.md, ancora em referencia madura distinguindo desvio de deriva, fecha o loop com screenshot e so entao habilita auditoria via subagent

[contraste-nao-mede-pulso]
- keywords: contraste WCAG, razao de contraste, delta L, CIELAB, lightness percebida, flash perceptivel, piscar nao aparece, mudanca de estado imperceptivel, contraste sobre gradiente, amostrar pixel renderizado
- path: skills/design/contraste-nao-mede-pulso.md
- tipo: tecnica
- descricao: Razao WCAG mede legibilidade, nao percepcao de mudanca — para pulso use delta L*

[pincel-generativo-p5brush]
- keywords: p5.brush, p5 brush, pincel generativo, animacao desenhada a mao, desenho a mao por codigo, traco manual em canvas, aquarela em canvas, carvao e lapis em codigo, arte generativa com pincel, hachura generativa, brush.set, animacao de lapis, ilustracao generativa, p5.js brush, build p5, build standalone, brush.render, p5 webgl, animacao em canvas webgl, exemplo p5.brush, paisagem animada, pincel de carvao, aquarela generativa, p5.brush react, canvas em react, animacao de canvas react, useEffect requestAnimationFrame, brush.load canvas
- path: skills/design/pincel-generativo-p5brush.md
- tipo: tecnica
- descricao: Ilustracao e animacao com aparencia de midia natural (lapis, carvao, aquarela, hachura) via p5.brush: builds (p5 e standalone), 11 pinceis nativos, API, armadilhas e exemplo animado nas duas builds e em React

[redesenho-anti-slop]
- keywords: redesenhar tela, redesenho de tela, refazer a tela, refazer a landing, refazer a lp, redesign de tela existente, tela pronta com cara de ia, tirar cara de ia de tela pronta, unslop, anti slop redesenho, auditoria de sinais de ia, direcao em 5 linhas, nove passadas, teste de ausencia, tela nua, pagina so com texto, pagina sem imagem, sem icone e sem animacao, lp muito ruim, movimento com proposito, modo polimento, polir tela existente
- path: skills/design/redesenho-anti-slop/SKILL.md
- tipo: tecnica
- descricao: Processo para redesenhar tela existente: auditoria de sinais, direcao em 5 linhas com aprovacao, 9 passadas ordenadas, verificacao e revisao; cobre tambem a pagina nua, movimento com proposito e verificacao em producao
