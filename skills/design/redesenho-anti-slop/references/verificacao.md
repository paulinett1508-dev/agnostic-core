# Verificação

Material de apoio de `skills/design/redesenho-anti-slop/SKILL.md`. Como provar que a tela redesenhada está boa **sem confiar no olho nem no código**. Nada aqui é específico de uma ferramenta: qualquer navegador com automação (Playwright, Puppeteer, Cypress, o próprio DevTools) serve.

Adaptação própria. O checklist de aceite que inspirou parte desta lista vem do Unslop (Damir Sokolovsky, CC BY 4.0, <https://github.com/heydamir/unslop>); a matriz de capturas, as verificações de produção, de movimento e de desempenho são adições desta adaptação.

## 1. Matriz de capturas

Tire screenshot de **cada combinação** que importa, antes (referência) e depois:

| Eixo | Valores |
|---|---|
| Largura | 390 (celular), 768 (tablet), 1280 (desktop) |
| Tema | claro e escuro (emule `prefers-color-scheme`) |
| Movimento | `no-preference` (para ver a entrada) e `reduce` (estado final completo) |
| Estados | vazio, carregando, erro, foco por teclado, aba ou menu aberto |

Cuidados que custam caro quando esquecidos:

- **Captura de página inteira não rola a página.** Se o projeto esconde conteúdo abaixo da dobra para revelá-lo ao rolar, a captura mostra buracos. Emule `reduce` para o estado completo, ou role a página até o fim antes de capturar.
- **Espere as fontes e as imagens.** Aguarde `document.fonts.ready` e o carregamento das `img` antes de capturar; senão a captura mostra a fonte de reserva.
- **Algumas ferramentas bloqueiam `file://`.** Sirva a pasta por um servidor local (`localhost`) em vez de abrir o arquivo.
- Olhe a captura de verdade. Uma verificação por script não substitui ver a tela.

## 2. Claro e escuro

Os dois temas são decisões separadas: contraste, sombra e brilho se comportam diferente. Confira cada um por inteiro (não "o outro é igual"). Imagens com fundo embutido (um PNG com fundo escuro, por exemplo) aparecem como caixa no outro tema; prefira SVG ou PNG transparente, e uma versão por tema quando preciso (`<picture>` com `media="(prefers-color-scheme: dark)"`).

## 3. Movimento reduzido

Emule `prefers-reduced-motion: reduce` e verifique, por script:

```js
// 1) nada animado
const animados = [...document.querySelectorAll("body *")]
  .filter((el) => { const a = getComputedStyle(el).animationName; return a && a !== "none"; }).length;
// 2) nada escondido esperando para revelar
// troque o seletor pelo atributo que o projeto usa para esconder até revelar
const ocultos = document.querySelectorAll('[data-revelar="oculto"]').length;
console.log({ animados, ocultos }); // ambos devem ser 0
```

E o inverso, com `no-preference`: o que está abaixo da dobra deve começar escondido (se esse é o desenho) e aparecer ao rolar; nada pode ficar escondido para sempre se o observador não disparar.

**Teste o salto.** Vá direto a uma seção do fim da página por âncora (`#secao-final`) e pelo botão de voltar ao topo, e conte os blocos ainda escondidos: o que ficou **acima** de onde você pousou, ou o que foi ultrapassado, tem de estar visível. Um observador por bloco costuma falhar aqui, porque o bloco pulado nunca "entra" na janela; uma checagem única na rolagem que revela tudo que já foi alcançado ou ultrapassado resolve.

## 4. Acessibilidade automática (axe) e à mão

- Rode o axe nos **dois temas** e com `reduce` emulado (para não medir um quadro no meio de uma animação). Tags: `wcag2a`, `wcag2aa`, `wcag21aa`. Falhou? Corrija a causa (contraste, nome acessível, ordem de títulos), não suprima a regra.
- A ferramenta automática pega só uma parte. Faça também **a mão**: navegue só com o teclado (Tab, Shift+Tab, Enter, Espaço, setas em abas e menus, Esc fecha o que abriu e devolve o foco); confirme o anel de foco em todo controle; confira que o título da página e a ordem dos títulos (h1, h2, h3) fazem sentido; que toda imagem informativa tem `alt` (e a decorativa tem `alt=""`); que alvos de toque têm cerca de 44 px.
- Contraste de verdade (`skills/design/contraste-nao-mede-pulso.md`, `skills/frontend/contraste-superficie-translucida.md`): sobre gradiente, imagem ou painel translúcido, meça o pior ponto, não a cor declarada.
- Texto em tamanho pequeno, claro sobre escuro e fino, é onde a maioria das falhas mora.

## 5. Medir desempenho sem GPU

Quando o ambiente renderiza por software, o fps absoluto é inútil (a versão antiga e a nova podem dar ~1 quadro por segundo). Compare o **trabalho por quadro**, antes e depois, **no mesmo navegador**:

```js
// conta chamadas do contexto 2D por quadro e mede o tempo do callback de rAF
const P = CanvasRenderingContext2D.prototype;
const nomes = ["drawImage","stroke","fill","createRadialGradient","arc","ellipse","quadraticCurveTo","lineTo"];
const cont = {}, orig = {};
nomes.forEach((n) => { cont[n] = 0; orig[n] = P[n]; P[n] = function (...a) { cont[n]++; return orig[n].apply(this, a); }; });
const tempos = [];
const raf = window.requestAnimationFrame.bind(window);
window.requestAnimationFrame = (cb) => raf((t) => { const t0 = performance.now(); cb(t); tempos.push(performance.now() - t0); });
await new Promise((r) => setTimeout(r, 7000));
window.requestAnimationFrame = raf; nomes.forEach((n) => { P[n] = orig[n]; });
const q = tempos.length || 1;
console.log({ quadros: q, ms_por_draw: Math.round(tempos.reduce((a, b) => a + b, 0) / q),
  operacoes_por_quadro: Object.fromEntries(nomes.map((n) => [n, Math.round(cont[n] / q)])) });
```

Reporte os números **e o que não foi medido** (fps em GPU real, celular de entrada). Exemplo de resultado de um caso real (animação de canvas com penachos): traços por quadro 9.041 → 544; gradientes criados 544 → 6; `draw` 11 → 6 ms.

Padrões que derrubam o trabalho por quadro: pré-renderizar o que se repete em um canvas pequeno e carimbar com `drawImage`; sem sombra em cada traço; nunca ler pixels dentro do laço; limitar o `devicePixelRatio` a 2; pausar fora da tela (`IntersectionObserver`); atualizar poucos passos por segundo quando a imagem muda devagar.

## 6. Verificar em produção

Falha que não aparece no desenvolvimento aparece no ambiente publicado. Casos típicos: arquivo estático não copiado para a imagem do contêiner (o modo "standalone" de um framework, por exemplo, não leva a pasta pública), caminho absoluto que só existe na máquina local, fonte baixada de um domínio bloqueado, cache velho do CDN, `noindex` esquecido (ou aplicado onde não devia), HTTPS misto.

Depois de publicar, **de fora** (não de dentro do servidor):

```bash
# cada ativo responde 200 com o tipo certo
for u in /imagem.png /logo.svg /fonte.woff2; do
  curl -s -o /dev/null -w "$u %{http_code} %{content_type}\n" "https://exemplo.com$u"
done
# cabeçalhos da página (cache, robots, segurança)
curl -sI https://exemplo.com/pagina | grep -i -E '^HTTP|x-robots|cache-control|content-type'
```

No navegador (a página publicada, não a local):

```js
console.log([...document.images].filter((i) => !(i.complete && i.naturalWidth > 0)).map((i) => i.currentSrc));
// deve ser []
```

Confira também: claro e escuro, celular, o redirecionamento da raiz e de HTTP para HTTPS (e que o redirecionamento relativo não vaza uma porta interna), e que a versão no ar é a que você testou. Se o publicado difere do local, o defeito está no pipeline, não na tela.

## 7. Registrar a evidência

No relatório, em vez de "ficou bom":

- as capturas (ou o caminho delas) antes e depois, por largura e tema;
- o resultado do axe (violações por tema, e o que foi corrigido);
- as contagens de espaçamento fora da escala, de emoji e de loops, antes e depois;
- os números de desempenho e o que **não** foi medido;
- o que foi verificado em produção e o que não foi.

Se algo não foi verificado, diga. Uma lista honesta do que ficou sem checar vale mais que um "tudo certo" que ninguém pode conferir.
