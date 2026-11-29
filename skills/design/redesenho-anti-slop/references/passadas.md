# As nove passadas

Material de apoio de `skills/design/redesenho-anti-slop/SKILL.md`. Cada passada termina **na tela inteira** antes da próxima. Para cada uma: o que fazer, valores de partida, como verificar de forma mensurável e os erros comuns.

A estrutura em nove passadas e a ordem vêm do Unslop (Damir Sokolovsky, CC BY 4.0, <https://github.com/heydamir/unslop>); o texto, os valores e as verificações abaixo são escritos aqui, em adaptação. **Valores são pontos de partida.** Se o projeto já tem um sistema bom (`DESIGN.md`, tokens), mantenha os valores dele e conserte só o uso.

As verificações usam trechos para rodar no console do navegador (ou via `evaluate` de uma ferramenta de automação). São diagnósticos, não testes: servem para achar o desvio, e quem decide é você.

## 1. Espaçamento

**Fazer**

- Margens, preenchimentos, intervalos e alturas fixas em **múltiplos de 4** (um passo de 2 px é aceitável para ajuste fino dentro de controle pequeno).
- Mesma coisa, mesmo tamanho: linhas de uma lista com uma altura e um intervalo; cartões irmãos com um preenchimento.
- O espaço mostra o agrupamento: dentro do grupo é menor que entre grupos.
- Alinhamento: ícones numa coluna, rótulos começando na mesma linha, números alinhados na coluna.
- Navegação é a parte mais densa do app: linhas de 32 a 36 de altura, 2 a 4 entre elas. Meça a barra lateral depois da passada; é onde o espaçamento mais quebra.
- Troque valores soltos (`13px`, `mt-[7px]`) por degraus da escala.

**Valores de partida**: escala 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128. Dentro de controle 4 a 12; entre itens relacionados 2 a 8; entre grupos 12 a 24; entre seções 32 a 64 (landing 80 a 128). Altura de linha 32 compacta, 36 padrão, 40 a 44 para toque.

**Verificar**

```js
// valores de margin/padding/gap que não são múltiplos de 4 (ignora 0 e frações do navegador)
const fora = new Map();
for (const el of document.querySelectorAll("body *")) {
  const cs = getComputedStyle(el);
  for (const p of ["marginTop","marginBottom","paddingTop","paddingBottom","paddingLeft","paddingRight","rowGap","columnGap"]) {
    const v = parseFloat(cs[p]);
    if (v > 0 && Math.round(v) % 4 !== 0 && Math.round(v) % 2 !== 0) fora.set(`${p}:${Math.round(v)}`, (fora.get(`${p}:${Math.round(v)}`) || 0) + 1);
  }
}
console.table([...fora].sort((a, b) => b[1] - a[1]).slice(0, 20));
```

**Pronto quando**: o resíduo é zero, ou cada valor que sobrou tem motivo (centralizar algo exatamente). **Erro comum**: arredondar de olho em vez de usar a escala; esquecer a barra lateral.

## 2. Cor

**Fazer**

- Uma **rampa de neutros** com leve tom do mundo do produto: fundo, superfícies elevadas, bordas e texto saem dela.
- Em app e painel, fundos, superfícies e bordas ficam neutros (cinza-grafite ou equivalente); o conteúdo carrega a cor. Uma tela cujo fundo parece laranja, marrom, azul ou verde foi longe demais. O mundo aparece no acento, nos gráficos e nos momentos. Landing pode tingir mais as superfícies.
- **Três papéis de texto**: principal, secundário, apagado.
- **Um acento**, raro: ação primária, seleção, o número que importa. Se a marca tem cor real, ela vira o acento e sai das superfícies.
- Os momentos da direção são a exceção: ali a cor pode ser rica, desde que cada cor signifique algo.
- Cores semânticas só carregam sentido (bom, erro) e entram atenuadas na paleta.
- Remova gradiente de matiz, texto em gradiente, brilho e sombra coloridos, lavagens radiais, bordas neon.
- Em tema escuro, profundidade vem de degraus de superfície e filetes, não de sombra. Em tema claro, sombra neutra, suave e pequena.
- Gradiente só como mudança de tom dentro de um neutro, nunca de um matiz para outro.

**Verificar**

- Contraste: texto normal ≥ 4,5:1 e texto grande ≥ 3:1 (`skills/frontend/accessibility.md`); sobre gradiente ou painel translúcido, meça o pixel renderizado (`skills/frontend/contraste-superficie-translucida.md`). Use a ferramenta de acessibilidade (axe) nos dois temas.
- Contagem de matizes:

```js
// cores de texto e de fundo distintas em uso, ordenadas por frequência
const uso = (prop) => {
  const m = new Map();
  for (const el of document.querySelectorAll("body *")) {
    const c = getComputedStyle(el)[prop];
    m.set(c, (m.get(c) || 0) + 1);
  }
  return [...m].sort((a, b) => b[1] - a[1]).slice(0, 12);
};
console.log("texto", uso("color"), "fundo", uso("backgroundColor"));
console.log("gradientes", [...document.querySelectorAll("body *")].filter((e) => getComputedStyle(e).backgroundImage.includes("gradient")).length);
```

**Pronto quando**: texto em ≤ 3 papéis, um acento, nenhum gradiente de matiz, contraste medido. **Erro comum**: o acento com texto branco por cima sem medir; dark mode em preto puro com acento neon.

## 3. Ícones

**Fazer**

- Todo emoji usado como ícone ou enfeite de rótulo vira ícone de linha de **um só conjunto**: o que o projeto já tem; senão, um conjunto aberto e consistente.
- **Um tamanho e um traço** por contexto (por exemplo, 16 ou 18 px com traço 1,5 em listas).
- Ícone na cor do papel de texto (secundário ou apagado), nunca com cor própria.
- Caixa de ícone com a mesma largura em toda linha e intervalo fixo até o rótulo (8 a 10), para os rótulos alinharem.
- Tire ícone que não acrescenta nada (emoji em todo título de cartão). Categoria que precisa de cor ganha um pontinho de status.
- Ícone tem **função** (marcar passo, categoria, ação), não enfeite. Passo, lista e fase sem ícone podem ser sinal de nudez (ver `references/sinais.md`, grupo 10).

**Verificar**

```js
// emoji no texto da interface e tamanhos de ícone SVG em uso
const emoji = /\p{Extended_Pictographic}/u;
console.log("emoji:", [...document.querySelectorAll("body *")].filter((e) => e.children.length === 0 && emoji.test(e.textContent)).map((e) => e.textContent.trim()));
const t = new Map();
for (const s of document.querySelectorAll("svg")) { const r = s.getBoundingClientRect(); const k = `${Math.round(r.width)}x${Math.round(r.height)}`; t.set(k, (t.get(k) || 0) + 1); }
console.table([...t]);
```

**Pronto quando**: zero emoji, poucos tamanhos de ícone com motivo (lista, título, destaque). **Erro comum**: misturar dois conjuntos; ícone com a cor da marca em todo lugar.

## 4. Texto

**Fazer** (passe também por `skills/audit/humanizer.md` e `skills/audit/revisao-texto-ptbr.md`)

- Título diz o que o produto faz e para quem, em palavras simples, de modo que não caiba em outro produto. Use os fatos que já estão na página; não invente.
- Sem ponto de exclamação, nunca duplo. Sem saudação no título ("Bem-vinda de volta, Ana! 👋"): o título nomeia o contexto.
- Rótulos curtos ("Pesquisar", não "Pesquise qualquer coisa..."). Variação diz com o que compara ("+12% em relação ao mês passado").
- Título, subtítulo, rótulo, botão e legenda terminam sem ponto; só parágrafo de várias frases mantém o ponto.
- Sem palavras de hype (turbine, revolucione, mágico, sem esforço, desbloqueie) e sem "com IA" em tudo.
- **Afirmação não verificada** (número, prova social, "casos reais") vira discreta e específica se o dono confirmar, e sai se não confirmar. Pergunte e liste no relatório.
- Dado de exemplo parece real; nunca `[X]` ou `123.456`.
- Selos "PRO", "Novo ✨", "Beta 🚀" saem, a menos que o produto precise deles; aí viram texto discreto.
- Escreva em frases curtas e voz ativa. Vícios de texto de IA para caçar: "não é X, é Y", fechamentos de uma linha, tríades forçadas, travessão em excesso.

**Verificar**

```js
const txt = document.body.innerText;
console.log("exclamações:", (txt.match(/!/g) || []).length);
console.log("hype:", txt.match(/\b(turbine|revolucion\w*|m[aá]gic\w*|sem esfor[cç]o|desbloqueie|incr[ií]vel)\b/gi));
console.log("travessões:", (txt.match(/—/g) || []).length);
```

**Pronto quando**: lista de afirmações revisada com o dono; nenhuma exclamação nem hype; o teste do cartão passa no texto. **Erro comum**: trocar uma afirmação inventada por outra "mais discreta" também inventada.

## 5. Tipografia

**Fazer**

- Escolha pela direção (caráter), não pelo hábito. Mantenha a fonte do projeto quando ela é parte de uma marca real; troque um padrão que ninguém escolheu se outra família servir melhor.
- Uma família para a interface, mais no máximo um parceiro: monoespaçada para números e meta, ou de exibição só para títulos grandes. Serifa de exibição pertence a títulos grandes, nunca a rótulos e botões.
- Poucos tamanhos de uma escala e **2 ou 3 pesos**. Sem título em 800 ou 900; sem texto em gradiente.
- Hierarquia por tamanho e cor, mais que por peso.
- **Caixa de frase**: "NAVEGAÇÃO" vira "Navegação".
- Texto pequeno nunca com espaçamento negativo; se precisa ler melhor, aumente, engrosse um pouco ou abra levemente. Apertar só em exibição grande.
- Números com `font-variant-numeric: tabular-nums` e um formato só.
- Sem itálico de ênfase.

**Valores de partida**: rótulos e meta 12/16; secundário 13 a 14/20; corpo 14 a 16/20 a 24; título de página 28 a 36/1,15; título de herói 56 a 72 no desktop e 36 a 44 no celular, com entrelinha 1,02 a 1,1.

**Verificar**

```js
const f = new Map();
for (const el of document.querySelectorAll("body *")) {
  if (!el.childNodes.length || ![...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim())) continue;
  const cs = getComputedStyle(el);
  const k = `${cs.fontFamily.split(",")[0]} | ${cs.fontSize} | ${cs.fontWeight}`;
  f.set(k, (f.get(k) || 0) + 1);
}
console.table([...f].sort((a, b) => b[1] - a[1]));
console.log("caixa-alta:", [...document.querySelectorAll("body *")].filter((e) => getComputedStyle(e).textTransform === "uppercase").length);
```

**Pronto quando**: ≤ 2 famílias, poucos tamanhos, poucos pesos, nenhuma caixa-alta espaçada sem função. Confirme que as fontes carregaram (`document.fonts`) e que a de reserva não está sendo usada. **Erro comum**: depender de uma fonte que cai para a de sistema em produção.

## 6. Layout

**Fazer**

- Mantenha as seções e a ordem. Dentro de uma seção, alinhamento e proporção podem mudar se a tela ficar mais clara.
- App e painel mantêm **proporção de app**: o casco ocupa a janela, barra lateral de 240 a 280 e conteúdo fluido (limitado em torno de 1440 a 1600). Nunca encolha um app numa coluna estreita centralizada. Se o original era uma "janela" sobre um fundo, mantenha-a janela, mas com proporção de desktop.
- Herói: o mais forte é uma **cena** (imagem de borda a borda, assunto de um lado, título no espaço calmo do outro, a vista do produto subindo pela base). Sem cena: **divisão assimétrica** (texto de um lado, o visual com pelo menos metade da largura) ou texto sobre uma vista grande do produto. Tudo empilhado e centralizado é o padrão de template; só para herói curto sem visual.
- Em divisão, centralize o bloco de texto na vertical contra o visual. Se o visual for muito mais alto, encurte-o. Prefira um visual sólido a cartões flutuantes difíceis de equilibrar.
- Título longo alinha à esquerda. Centralizado só para uma ou duas linhas curtas.
- **Uma ação primária** e, no máximo, uma secundária ao lado. O resto sai do herói.
- Navegação discreta: logo, os links existentes, um botão. "Entrar" é link de texto, não segundo botão. No celular, os links viram um botão de menu.
- Primeira tela composta como um todo, sem faixa vazia morta. Se o conteúdo é curto, centralize ou deixe a vista do produto começar baixa e passar da borda, convidando a rolar.
- Celular: tudo empilha em ordem de leitura, o título cai para o tamanho móvel, o visual vem depois das ações; uma prévia densa fica mais simples (menos linhas e colunas) em vez de reduzida; nenhum texto abaixo de 11 px.

**Verificar**: screenshots em 390, 768 e 1280 px; `document.documentElement.scrollWidth - clientWidth` ≤ 0 (sem rolagem lateral); a primeira tela sem faixa vazia. **Erro comum**: herói que só funciona num tamanho.

## 7. Detalhes

**Fazer**

- **Raio aninhado**: raio interno = raio externo − preenchimento entre eles, nunca menor que 4. Controles 8 a 10, cartões 12 a 16, painéis 14 a 20. Nem tudo é pílula.
- Contadores e meta viram texto apagado (muitas vezes monoespaçado) em vez de pílulas brilhantes; atalhos viram teclas desenhadas.
- Gráficos: grade apagada, rótulos apagados, **um gráfico principal** claramente o maior; o resto é de outro tipo (lista com barras finas, tabela curta), nunca um segundo gráfico do mesmo tamanho. **Um acento por gráfico**: o que importa leva o acento, o resto fica em degraus neutros. Escolha o tipo pelo dado (tendência = linha, comparação = barras, parte do todo = barra empilhada ou lista, meta única = barra de progresso).
- Cartões de número são números: rótulo, valor grande e variação com referência. Sem minigráfico, contagem ou ícone para "encher".
- Varie tamanhos: cartões iguais lado a lado, com o mesmo conteúdo, leem como template. Dê ritmo à grade.
- Estado ativo = pequeno degrau de superfície com filete, não degradê com brilho.
- **Hover e foco existem**, ficam na paleta, e o foco visível é obrigatório para teclado.
- Logo = o nome do produto em texto mais uma marca simples e chapada. Sem palavra em degradê nem quadrado com faísca. (Logo real da marca fica como está.)
- A assinatura da direção aparece onde pertence e em nenhum outro lugar.

**Verificar**: percorra a tela só com o teclado (Tab) e confirme o anel de foco em todo controle; abra os estados de hover dos componentes; conte os gráficos por tela. **Erro comum**: foco removido (`outline: none`) sem substituto.

## 8. Visuais

**Fazer**

- Decoração de enchimento sai: bolhas brilhantes, órbitas, nebulosas, cubos flutuando, grades luminosas, cérebros e robôs holográficos.
- Herói de landing ganha um visual que **mostra algo verdadeiro**. Painéis e telas de app quase nunca precisam de imagem gerada: os momentos vêm do produto (um gráfico bem desenhado, números bem compostos, conteúdo real, um status vivo). Um objeto físico do produto (um cartão de pagamento) costuma ficar melhor construído em código.
- **Ordem de preferência**: (1) o **material real do cliente**; (2) ilustração ou símbolo da marca desenhado a partir do domínio; (3) vista do produto em código com dados plausíveis; (4) imagem gerada, só se houver ferramenta e o dono autorizar o custo.
- Imagem gerada: mostre o prompt, o modelo e o tamanho e **pergunte antes** (custa dinheiro). Rode uma vez, julgue contra uma frase que diz o que a imagem mostra e contra a paleta, e mude o prompt em vez de sortear de novo. Salve no projeto, não numa URL temporária. Peça um assunto só, luz simples, o espaço calmo onde o texto vai, e **sem texto, sem logo e sem interface dentro da imagem**.
- Sem ferramenta de imagem: monte o que der em código, escreva o prompt no relatório e deixe um espaço do tamanho certo. O espaço vazio é uma superfície lisa, sem texto, para nada inacabado ir ao ar por acidente.
- Imagem na página: formato moderno (WebP ou AVIF) no dobro do tamanho de exibição, `alt` que diz o que se vê, dimensões fixas (o layout não pula), carregamento prioritário no herói, bordas fundidas com o fundo (máscara ou degradê da cor da página). Retângulo duro numa página de outra cor é sinal de slop.
- **Imagem de objeto do domínio**: veja "Ancorar na referência real do domínio" na skill; teste de leitura cega antes de aprovar.

**Verificar**: todas as `img` com `naturalWidth > 0`; `alt` presente; sem salto de layout ao carregar (CLS); em produção, as URLs respondem 200. **Erro comum**: imagem com texto embutido; visual em toda seção.

## 9. Movimento

Siga a regra completa de **movimento com propósito** da skill. Em resumo:

- Entrada única (fade com subida de 6 a 12 px, 300 a 500 ms, escalonamento de 40 a 60 ms, até seis itens).
- Sem pulsar, flutuar, shimmer ou parallax por padrão. Exceção única, declarada na direção, quando o movimento é o conceito da marca.
- Tudo dentro de `prefers-reduced-motion: no-preference`; conteúdo visível sem JavaScript e com movimento reduzido.
- Uma curva de easing (por exemplo `cubic-bezier(0.22, 1, 0.36, 1)`), poucas durações (feedback 120 a 180 ms, menus 160 a 220 ms).
- Anime só `transform`, `opacity` (e cor, fundo, borda em hover); nunca largura, altura, margem, `top`, `left` ou blur grande. Sem `transition: all`, sem molas com repique, sem `scale` grande no hover de cartão.

**Verificar**

```js
// animações em loop e transições em todas as propriedades
const loops = [], todas = [];
for (const el of document.querySelectorAll("body *")) {
  const cs = getComputedStyle(el);
  if (cs.animationName !== "none" && cs.animationIterationCount === "infinite") loops.push(el.className.toString().slice(0, 40));
  if (cs.transitionProperty === "all" && parseFloat(cs.transitionDuration) > 0) todas.push(el.className.toString().slice(0, 40));
}
console.log({ loops, todas });
```

Com `reducedMotion: "reduce"` emulado, repita: `animationName` deve ser `none` em tudo e nenhum elemento pode estar escondido. **Pronto quando**: cada loop restante é a assinatura declarada; nenhuma propriedade de layout é animada. **Erro comum**: esconder conteúdo para revelar e deixá-lo invisível em screenshot de página inteira ou sem JS.
