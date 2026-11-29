# Direita para a esquerda (RTL)

Material de apoio de `skills/design/redesenho-anti-slop/SKILL.md`. Para telas em árabe, persa, urdu ou hebraico, ou qualquer tela com `dir="rtl"`. Leia **antes** das passadas: onde esta nota diverge delas, esta vence.

Resumo próprio, em adaptação. As regras de fundo vêm do Unslop (Damir Sokolovsky, CC BY 4.0, <https://github.com/heydamir/unslop>, arquivo `references/rtl.md`); para as tabelas completas de famílias tipográficas e os casos de texto citado, consulte o original. Nada aqui foi validado com falantes nativos nem em produto real: se o projeto é RTL de verdade, peça revisão a quem lê a língua.

A maior parte do slop em RTL não é decoração: é uma tela da esquerda para a direita com as palavras trocadas. Corrija a direção primeiro; depois rode as passadas.

## Direção

- A raiz leva `dir="rtl"` e o `lang` certo (`<html lang="ar" dir="rtl">`). Sem eles, o navegador alinha à esquerda, escolhe fontes de reserva erradas e quebra a pontuação no fim das linhas.
- **Propriedades lógicas** em tudo (`margin-inline-start`, `padding-inline-end`, `inset-inline-start`, `text-align: start`), para o layout virar sozinho. `left`, `right`, `ml-*`, `mr-*` e `text-left` fixos são um defeito esperando a outra direção.
- A tela espelha por inteiro: barra lateral à direita, logo no canto superior direito, seta de voltar apontando para a direita. Barras de progresso e controles deslizantes enchem pela direita.
- Não espelhe com `transform: scaleX(-1)` num contêiner inteiro: isso espelha o texto junto.

## Ícones

- Espelhe os que mostram **direção ou ordem**: voltar, avançar, setas de migalha de pão, desfazer, refazer, recuo de lista, responder, enviar, abrir barra lateral.
- Não espelhe os que mostram objeto ou sinal universal: reproduzir e pausar, relógio, marca de verificado, lupa, telefone, seta de baixar para baixo, logos e qualquer coisa com letra latina.
- Espelhe só o ícone (por exemplo `[dir="rtl"] .icone-direcional { transform: scaleX(-1) }`) ou use o ícone oposto do conjunto.

## Texto misto

- Palavras latinas, números, código, e-mails e links dentro de uma frase em árabe vão em `<bdi>` ou com `unicode-bidi: isolate`, para a pontuação não ser arrastada para o lado errado.
- Números com sinal (`+12%`, `-3`) vão em `<bdi dir="ltr">`; senão o sinal pula para a ponta e lê `12%+`.
- Conteúdo digitado pelo usuário (nomes, títulos, buscas) vai em `<bdi>`. Use `dir="auto"` em elemento de linha, não em célula de tabela nem em bloco.
- Campos de e-mail, URL, telefone e código ficam `dir="ltr"` com `text-align: end`.

## Números

- Escolha dígitos ocidentais (0 a 9) **ou** arábico-índicos (٠ a ٩) para a tela inteira e nunca misture. Formate com `Intl.NumberFormat` em vez de montar strings à mão. Mantenha `tabular-nums`; colunas de números alinham no fim da coluna.

## Tipografia

- Use uma família **desenhada para a escrita**, com pesos reais, e não uma família latina que cai para a fonte de sistema. Combine com um parceiro latino do mesmo desenho.
- **Espaçamento entre letras em árabe é sempre 0**, inclusive em texto grande: qualquer espaçamento quebra a ligação das letras.
- Árabe não tem caixa-alta nem itálico; o itálico do navegador é uma inclinação falsa e parece quebrado. Hierarquia vem de tamanho, peso e cor.
- Árabe parece menor que o latino no mesmo tamanho: corpo de 15 a 17, legenda nunca abaixo de 13. Precisa de mais entrelinha (1,6 a 1,8 no corpo, 1,3 a 1,4 nos títulos), porque pontos e marcas ficam acima e abaixo da linha.
- Não justifique texto curto de interface nem estique palavras com tatwil.

## Texto

- Pontuação árabe (`،` `؛` `؟`), sem espaço antes e com um depois. As regras da passada de texto valem: sem exclamação, sem saudação no título, sem ponto final em rótulo, sem hype. Texto com cara de tradução (ordem das palavras do inglês) deve ser reescrito num registro só.

## Texto citado e sagrado

- Versos, hadiths, poesia e outras citações são copiados **exatamente** de uma fonte verificada, com as marcas, e nunca reescritos, encurtados no meio nem inventados. Placeholder de escritura se troca por texto real de uma fonte que o dono indique, ou se deixa o espaço exato e se diz no relatório.
- Sem degradê, brilho, contorno ou animação em texto sagrado.
