# Gates verificáveis

Material de apoio de `skills/design/redesenho-anti-slop/SKILL.md` e de `skills/design/sem-cara-de-ia.md`. Critérios **medíveis** que completam `sinais.md` (o que procurar) e `verificacao.md` (como medir): cada linha diz o sinal, o limiar e a correção. Só entra aqui o que os outros dois arquivos ainda não cobriam.

Destilado dos gates do Hallmark (Nutlope/hallmark, MIT, <https://github.com/Nutlope/hallmark>), reescrito em português, sem a ferramenta dele (linter, carimbo no CSS, log de builds, catálogo de temas). Dois gates do original ficam de fora **por decisão do acervo**: a proibição de fonte mono em rótulos e metadados (aqui ela continua recomendada para meta e números, ver `passadas.md`) e a proibição de ilustração desenhada (a ilustração da marca continua válida para a página nua, ver `sinais.md` § 10).

## Como os níveis funcionam

| Nível | Pode discordar? | O que é |
|---|---|---|
| **Piso** | Nunca | Correção, acesso, honestidade. Se falha, não publica. |
| **Reflexo** | Sim, com motivo escrito | O padrão em que um modelo cai por omissão. Uma tela com razão real derruba o gate — e registra o motivo, específico desta tela, no relatório ou no `DESIGN.md`. Três derrubadas do mesmo gate viram estilo da casa, não exceção: documentar. |
| **Acabamento** | Sempre, com resposta | Detalhe de ofício. Reportado e respondido, nunca bloqueia. |

Medidas de largura assumem a matriz de `verificacao.md` § 1 (320 a 1920px). "A 1440" significa viewport de 1440 × 900.

---

## Cor e superfície

| Nível | Sinal | Correção |
|---|---|---|
| Piso | Preto ou branco absoluto (`#000`, `#fff`) usado como cor fora do bloco de tokens | tingir na direção do matiz âncora |
| Reflexo | Token de superfície que resolve em branco ou preto puro | papel tingido; minimalismo declarado pode usar branco |
| Reflexo | Acento cobrindo mais de ~5% de qualquer viewport (falha clara acima de 8%) sem postura declarada | recuar o acento, ou declarar a postura (superfície colorida assumida) |
| Reflexo | O "visual editorial pronto": papel creme + serifa de alto contraste + acento terracota, sem que o projeto tenha pedido | mudar um eixo: primeiro o acento, depois o papel, por último a serifa |

## Tipografia

| Nível | Sinal | Correção |
|---|---|---|
| Piso | Uma palavra em itálico dentro de um título romano | quebra de linha, ou o título inteiro num estilo só |
| Reflexo | A palavra acentuada: uma palavra ou trecho do título destacado por cor, peso, marca-texto ou sublinhado | título num estilo só; quebra de linha; segunda linha num segundo tamanho |
| Reflexo | Texto que força a vista: corrido abaixo de 12px, funcional abaixo de 11px, prosa de várias linhas com entrelinha abaixo de 1,3 | corpo 16px com 1,5 a 1,65; rótulos um degrau menor |
| Piso | Título em caixa-alta que pode quebrar linha com entrelinha abaixo de 1,0 | 1,0 no mínimo; 1,02 a 1,08 recomendado |

## Estrutura e layout

| Nível | Sinal | Correção |
|---|---|---|
| Piso | Cartão dentro de cartão | uma camada de contenção |
| Piso | Herói dimensionado em `vh` (quebra com a barra do navegador móvel) | `dvh` ou `svh` |
| Piso | Rolagem horizontal em qualquer largura de 320 a 1920; `overflow-x` ausente em `html` e `body`; larguras em `100vw` | `overflow-x: clip` nos dois; `width: 100%` |
| Piso | A 1280 × 800, título, lede, ação principal e o foco do visual não cabem todos sem rolar | reduzir o título, apertar a entrelinha, lede de duas linhas, menos padding |
| Reflexo | A 1440 × 900, a próxima seção começa acima de y 760 ou abaixo de y 900, ou o visual do herói está deslocado do bloco de texto | o herói ocupa a sua tela, e só ela; visual ao lado do texto |
| Piso | A 1920 × 1080, o container não tem `max-width`, as margens laterais ficam abaixo de 120px, o grid ganha colunas, ou o herói não cabe mais | limitar o container (1360 a 1520) e centralizar; manter o número de colunas |
| Piso | Faixa de grid com imagem em `1fr` puro; título sem `overflow-wrap: break-word; min-width: 0` | `minmax(0, 1fr)`; `break-word` |
| Piso | Abas só em CSS (radio) posicionadas em `absolute; top: 0`, sem guarda: a página pula a cada clique | radios no fluxo com tamanho zero, ou handler com `preventScroll` |
| Piso | Dois elementos `sticky; top: 0` empilhados (o cabeçalho da seção desliza sob a navegação) | o segundo com `top` igual à altura do primeiro |
| Piso | Mais de ~80 palavras em qualquer janela de 900px a 1440; herói com mais de dois blocos de texto antes das ações | título, uma frase, ações |
| Reflexo | Todas as seções separadas do mesmo jeito, com o mesmo espaço | variar o degrau: respiro, filete, fundo tingido, cartão |
| Reflexo | Espaço entre seções abaixo de 120px a 1440 (64px quando o fundo muda), ou todos iguais | 120px no mínimo, variado; layout denso que separa por filete e cor está dispensado |
| Reflexo | Caixa com fundo ou borda lateral com texto a menos de max(8px; 0,5em) das laterais ou max(4px; 0,3em) de cima e de baixo; texto corrido a menos de 8px da borda do celular | preencher a caixa; margem de 16px no celular |
| Reflexo | Seção fina: abaixo do herói, corpo ocupando menos de 3/4 do container a 1440 sem ser uma declaração, ou seção sem massa (nenhum visual de 300px, nenhum trio, nenhuma lista ou tabela de três linhas) | alargar o corpo, acrescentar visual, fundir a seção |
| Reflexo | `h2` abaixo do herói renderizando abaixo de 40px a 1440 | tamanho de seção nos `h2`; documento longo ou carta estão dispensados |
| Reflexo | Banda morta: mais de 160px de vazio entre o último conteúdo do herói e a dobra, a 1440 × 900 | centralizar o conteúdo e crescer visual ou título — nunca encher com texto |
| Reflexo | Imagem vazia: bloco de 300 × 200px ou mais mostrando só um degradê ou um placeholder | imagem do cliente, foto de banco creditada, ou o produto em fidelidade total |
| Reflexo | Página-wireframe: mais de cinco placeholders vazios na página, ou quatro na mesma linha (time de retratos em branco) | o conjunto vira texto (nomes, cargos, fatos em lista ou tabela) |
| Reflexo | Contador por marcas: 24 ou mais marcas idênticas (pontos, traços, quadrados) representando uma quantidade | o número em tipografia |
| Reflexo | Parede de fotos: abaixo do herói, fotos cobrem mais de ~1/3 da página a 1440 e ela lê como banco de imagem | as melhores, grandes; o resto em tipografia, números, tabela, produto. Portfólio do próprio cliente está dispensado |
| Reflexo | Produto falso: a página mostra um mock construído de um produto que existe e poderia ser capturado, ou uma interface desenhada onde cabia um screenshot | rodar o produto num estado que conta a história e capturar. Dispensado se ainda não roda ou se a captura mostraria dado privado |
| Reflexo | Fecho de catálogo: a última seção antes do rodapé é um cadastro de e-mail numa página cuja função não é lista de e-mails | terminar no que o visitante veio fazer (comprar, agendar, baixar, a próxima data) |

## Cromo e texto

| Nível | Sinal | Correção |
|---|---|---|
| Piso | Segunda ação genérica ao lado da principal ("Saiba mais", "Começar", "Agendar demo") | uma ação, ou a segunda com verbo próprio |
| Piso | Eyebrow em qualquer forma: linha curta e inerte antes do título anunciando-o — empilhada, ao lado, numerada, tag de categoria sobre cartão, "CONFIAM EM NÓS" sobre logos. Permitido: legenda de figura, cabeçalho de tabela, label de campo, aba, byline, data, unidade depois do número | abrir a seção de outro jeito |
| Piso | Pontuação de template: metadados unidos por pontos médios (`A · B · C`), seta colada no texto do link ("Saiba mais →"), ponto de status decorativo antes de rótulo | quebra de linha, colunas, filetes; um verbo como rótulo |
| Piso | Envio falso: formulário ou controle que mostra sucesso ("Enviado", "Obrigado", "Você está na lista") sem requisição real por trás | sem estado de sucesso até o formulário estar ligado; o relatório nomeia o endpoint que falta |
| Piso | Barra de navegador (bolinhas, pílula de URL) ou barra de janela de sistema desenhada à mão | screenshot real numa `<figure>`, ou sem moldura |
| Reflexo | Moldura de celular, laptop, terminal ou editor | uma moldura no máximo, com conteúdo real dentro |
| Reflexo | Material de imitação: "UI do produto" feita de divs estilizadas, `clip-path` de muitos vértices imitando borda de foto, bisel ou relevo em CSS, grade ou listra decorativa sem nada por cima | o produto real, um asset real, ou nada |
| Reflexo | Navegação e rodapé por reflexo: logo à esquerda + links + botão à direita + filete; rodapé de quatro colunas + redes + copyright — sem decisão registrada | decidir e registrar o formato, ou construir outro |
| Reflexo | Número solto como único título do herói | junto da linha que diz o que ele significa, com fonte |
| Reflexo | Texto-decoração: texto girado sem nada a dizer, dica de rolagem, faixa de clima ou localização, faixa em mono sob o herói, contador "01 / 4" em cartões | apagar; fato perdido vira legenda ou linha de rodapé |
| Reflexo | Eco: o mesmo fato (preço, data, contagem) impresso em quatro ou mais seções, ou a última linha da seção repetindo o título | dizer cada fato uma vez, onde ele trabalha |

## Movimento e interação

| Nível | Sinal | Correção |
|---|---|---|
| Piso | Anel de foco que aparece com fade | instantâneo |
| Piso | Anel de foco abaixo de 3:1 contra o que está por baixo, ou `outline` removido sem substituto | anel de 3:1 ou mais, instantâneo |
| Reflexo | Controle sem estado `:active` ou `:disabled` | todos os estados |
| Piso | Tooltip com o mesmo atraso para foco e para hover | hover 800 a 1000ms; foco 0 |
| Piso | Conteúdo que gira sozinho sem pausar em hover e foco | pausa em hover e foco, e controle visível de pausa em tudo que se mexe por mais de 5 segundos |
| Reflexo | Toast comemorativo para um efeito que a pessoa já está vendo | sucesso silencioso; toast só para falha ou efeito invisível |
| Piso | Vídeo com autoplay sem `muted`; `loading="lazy"` no elemento LCP | `autoplay muted loop playsinline`; prioridade alta no LCP |
| Reflexo | Vídeo sem `poster` | acrescentar; dispensado abaixo da dobra e fora do LCP |
| Piso | Estados de campo que quebram: borda que muda de espessura entre estados, foco feito com `border`, campo mais alto ou mais baixo que o botão vizinho, desabilitado só por opacidade | borda constante, foco por `outline`, altura igual, desabilitado por três canais (opacidade, cursor, atributo nativo) |
| Piso | Conteúdo escondido em repouso: classe de revelação com `opacity: 0` que depende de JavaScript para aparecer — a página sai em branco se o script falhar | visível por padrão; esconder só sob uma classe que o JS acrescenta |

## Assets e acesso

| Nível | Sinal | Correção |
|---|---|---|
| Piso | SVG, canvas ou arte em CSS decorativos sem `aria-hidden="true"` e sem rótulo | esconder ou nomear |
| Piso | Texto coberto por outro elemento (caixa opaca, imagem, outro texto) — não só por cabeçalho fixo | dar ao texto seu espaço, ou superfície própria acima |
| Piso | Rótulo de botão ou link principal de navegação quebrando linha em qualquer largura de 320 a 1920 | encurtar; `white-space: nowrap` |
| Reflexo | Link de rodapé, aba ou breadcrumb quebrando linha | encurtar; frase real que não encurta pode ter duas linhas |

---

## Acabamento (nunca bloqueia)

Responder cada um com o motivo, quando não for corrigido.

- Aspas retas e `...` em prosa (usar aspas tipográficas e reticências).
- Título de destaque sem `text-wrap: balance`; parágrafo que termina com uma palavra sozinha, a 375 ou a 1280 (`text-wrap: pretty`, ou reescrever).
- Texto justificado sem `hyphens: auto`.
- Mais de uma receita de botão primário na página, ou dois botões preenchidos lado a lado.
- Uma receita de container carimbada em seis ou mais seletores; raio de pílula em cinco ou mais elementos que não são controle, tag ou selo.
- Invariantes quebradas: mais de um estilo de botão primário, de largura de container, de gap entre colunas, ou de raio por nível de aninhamento.
- Animação em Lottie onde CSS ou SVG resolviam.
- Marca-texto na linha de base em vez de atrás da altura-x; sublinhado com mais de 2px ou deslocado mais de 0,25em.
- Linha flex de alturas desiguais sem `align-items: center`.
- Espaço de texto auxiliar de campo sem altura reservada (`min-height: 1lh`), fazendo o layout pular.
- Superfícies do navegador sem tema: sem `::selection`, `caret-color` ou `scrollbar-color` numa paleta assumida.
- Bloco de texto espremido a 1440: menos de ~16 caracteres por linha ao longo de quatro linhas ou mais.
- Grid que deixa um item sozinho na última linha, abaixo de uma linha cheia.
- Filete de borda sob sombra larga e suave na mesma superfície.
- Conteúdo que o celular nunca vê: ~40 palavras ou mais visíveis a 1440 e escondidas a 375.
- Documento sem `lang`, `<title>` ou meta description.
