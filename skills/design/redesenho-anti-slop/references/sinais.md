# Sinais de slop e de nudez

Material de apoio de `skills/design/redesenho-anti-slop/SKILL.md`. Passe por todos os grupos, anote **cada sinal com o lugar onde ele mora** (arquivo e linha, ou seção da tela) e a correção ao lado. Uma linha por sinal.

Os grupos 1 a 9 seguem a ideia da taxonomia do Unslop (Damir Sokolovsky, CC BY 4.0, <https://github.com/heydamir/unslop>), reescrita aqui com outras palavras e exemplos. Os grupos 10 e 11 são adições desta adaptação.

Formato de cada linha: **sinal** → correção.

## 1. Superfícies e cor

- Gradiente de um matiz para outro (roxo para azul, violeta para rosa) em fundo, cartão, botão ou item ativo → superfície neutra; cor só onde ela significa algo
- Texto, número ou logo com preenchimento em degradê → cor sólida do papel de texto
- Brilho colorido ao redor de pílulas, botões ou emoji, sombra tingida → remover; profundidade vem de degraus de superfície e filete
- Manchas de cor desfocadas ou lavagens radiais atrás do conteúdo → remover
- Borda neon ou de alto contraste colorido → filete a 6 ou 10% de opacidade da cor do texto
- Cinco tons quase iguais do mesmo matiz para texto → três papéis de texto (principal, secundário, apagado) de uma rampa só
- Tudo destacado, então nada se destaca → um acento, usado uma ou duas vezes por tela
- Cartão de vidro (blur, brilho interno branco, sombra colorida) → superfície opaca com filete
- Fundo cinza padrão do framework, sem tom nenhum → neutros com leve tom do mundo do produto

## 2. Tipografia

- Título em peso 800 ou 900 → peso médio e hierarquia por tamanho e cor
- Rótulos em CAIXA-ALTA com espaçamento largo ("NAVEGAÇÃO", "PAGO NO MÊS") → caixa de frase, espaçamento normal
- Tamanhos e pesos demais numa tela → poucos tamanhos de uma escala, 2 ou 3 pesos
- Números em formatos diferentes (`R$ 48.210` ao lado de `R$ 124.860,40`, ou `07`) → um formato, algarismos tabulares
- Espaçamento negativo em texto pequeno → zero ou levemente positivo (negativo só em texto de exibição grande)
- Itálico para dar ênfase → cor ou peso
- Mesma sans neutra, em um peso, em tudo, sem ninguém ter escolhido → par decidido pelo caráter da direção

## 3. Ícones

- Emoji como ícone de navegação, enfeite de rótulo ou status (🏠 📥 🚀 💰 ⚠️) → um conjunto de ícones de linha, ou nada
- Emoji dentro de pílula ou contador (`18 👤`) → o número simples
- Ícones de tamanhos e cores variados → um tamanho, um traço, a cor do papel de texto
- Ícones fora de coluna, caixa de largura diferente por linha → mesma largura de caixa em toda linha
- Faísca ✨ para tudo que envolve IA → remover, ou ícone simples só onde explica algo
- Ícone de linha dentro de um quadrado arredondado com fundo suave, em todo cartão → ícone solto, ou o visual real do produto

## 4. Espaçamento

- Valores arbitrários (`13px`, `mt-[7px]`) → degraus da escala de 4 px
- Linhas da mesma lista com alturas ou intervalos diferentes → uma altura, um intervalo
- Grupo que fica mais perto do vizinho do que dos próprios itens → intervalo menor dentro do grupo, maior entre grupos
- Cartões irmãos com preenchimento diferente → um preenchimento
- Vão enorme acima de uma seção e aperto abaixo → ritmo equilibrado

## 5. Texto

- Título de saudação ("Bem-vinda de volta, Ana! 👋") → o nome do contexto, como o nome da página ou o período
- Ponto de exclamação, ainda mais duplo → afirmação simples
- Variação sem referência (`+12%!!`) → `+12% em relação ao mês passado`
- Placeholder prolixo ("Pesquise qualquer coisa...") → "Pesquisar"
- Palavras de hype (turbine, revolucione, mágico, sem esforço, desbloqueie) → o que a coisa realmente faz
- Ponto final em rótulo e botão → nenhum
- Dado falso com cara de falso (`123.456`, `[X]`) → número plausível

## 6. Componentes

- Pílula brilhante para contador, plano, atalho ou status → texto apagado (muitas vezes monoespaçado) ou tecla desenhada
- Selos "PRO", "Novo ✨", "Beta 🚀" por todo lado → remover, ou um selo de texto discreto quando for notícia real
- Tudo é pílula completa, do campo de busca ao cartão → raio por tamanho, raio interno = externo − preenchimento
- Gráfico com barras de arco-íris, barras brilhantes, rótulos de dia em caixa-alta → uma ou duas séries, grade apagada, um destaque
- Todo gráfico em vários tons do acento, então nada lidera → degraus neutros e o acento só no que importa
- Minigráfico, contagem ou barrinhas enfiados em todo cartão de número → o número, o rótulo e a variação
- Cartões iguais lado a lado, cada um com o mesmo gráfico → um gráfico principal, números compactos, larguras variadas
- Logo em quadrado de degradê com faísca e palavra em degradê → o nome do produto em texto mais uma marca simples e chapada

## 7. Landing e herói

- Pílula acima do título ("✨ Conheça a versão 2.0") → remover, ou link de texto quando a novidade for real
- Título que serviria para qualquer produto ("Turbine seu fluxo com IA") → dizer o que o produto faz e para quem
- Brilho ou degradê animado no título → texto sólido
- Bolhas, órbitas, grades luminosas e linhas brilhantes atrás do herói → fundo liso ou um visual real do produto
- Tudo empilhado e centralizado (título, texto, botões e uma imagem embaixo) → divisão assimétrica, ou texto sobre uma vista grande do produto
- Três ou mais botões, ou fichas e avatares empilhados sob os botões → uma ação primária e, no máximo, uma secundária
- "Confiado por 10 mil equipes", linha de avatares ou cinco estrelas sem fonte → perguntar se é verdade; se for, discreto e específico; senão, remover
- Parallax e elementos flutuando ao rolar → layout estático, movimento só com propósito
- Cartões de recurso com emoji, título em negrito e uma frase vaga → menos recursos, texto concreto, ícones de linha ou nenhum

## 8. Visuais

- Bolha 3D brilhante, órbita, cromo líquido ou nebulosa roxa como visual do herói → o próprio produto, ou uma metáfora concreta do que ele faz
- Robô de banco de imagem, cérebro luminoso, circuito ou holograma para qualquer coisa com IA → remover, ou mostrar o que a IA realmente produz
- Texto, botão falso ou logo falso embutido na imagem → texto real na página, imagem limpa
- Imagem que não se funde à página (borda dura, preto diferente) → fundo igual ao da página e máscara suave nas bordas
- Um visual em toda seção → um visual onde ajuda, em geral só no herói

## 9. Movimento

- Pulsar, "ping" ou brilho em respiração em coisas que não estão ao vivo → estático
- Transição em todas as propriedades e crescer ao passar o mouse em cartões e botões → mudança de cor ou degrau de superfície no hover; leve redução ao pressionar
- Molas com repique em interface simples → uma curva de saída suave
- Tudo entrando de lados diferentes ao carregar → uma entrada curta de fade e subida, com pequeno escalonamento
- Parallax, laços flutuantes, elementos que se mexem ao rolar → layout estático
- Animar largura, altura, `top` ou `left` → `transform` e `opacity`

## 10. Nudez (adição desta adaptação): o que falta

Tela limpa de slop que ficou vazia também falha. Procure:

- Herói só com título e botões, sem visual → material real do cliente, ilustração da marca ou uma vista do produto
- Seções que só se distinguem pelo título → um ícone ou imagem que diga do que a seção trata
- Lista de passos, benefícios ou categorias só em texto → ícones de linha com função, numeração ou uma trilha visual
- Nenhuma imagem do material real do cliente (capas, fotos, prints) → trazer o material dele
- Nenhuma resposta a toque, foco, hover ou rolagem → feedback de estado e uma entrada curta, dentro da regra de movimento com propósito
- Rodapé e topo sem assinatura nenhuma → logo da marca (ou do estúdio, como assinatura)
- **Teste de ausência**: esconda o texto; se só sobra fundo liso, o sinal está confirmado

## 11. Cara de template (o que a tela limpa vira quando ninguém decide)

Não é slop, mas é para onde uma tela "consertada" regride:

- Fundo cinza neutro, uma sans padrão, texto branco e a cor antiga da marca num botão, num produto cujo mundo é quente ou vivo → rampa com tom do mundo e acento tirado dele
- Título que serviria a outro produto se trocasse o nome → texto com os substantivos deste produto
- Visual do herói que é uma caixa vazia ou uma imagem genérica → vista do produto em código ou imagem do mundo dele
- Todo produto saindo com o mesmo layout, a mesma tipografia e a mesma paleta → deixar a direção escolher
- Símbolo ou ilustração que lê como outra coisa (fogo de artifício, molécula, vírus) → ancorar na anatomia real do objeto (ver a skill, seção "Ancorar na referência real do domínio")
