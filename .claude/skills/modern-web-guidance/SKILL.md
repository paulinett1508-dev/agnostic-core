---
name: modern-web-guidance
description: "Modern Web Guidance — plataforma nativa antes de biblioteca — Recurso nativo do navegador, dentro do alvo Baseline do projeto,"
---

<!-- agnostic-core:generated — não editar; a fonte é .agnostic-core/skills/ -->

# Modern Web Guidance — plataforma nativa antes de biblioteca

Recurso nativo do navegador, dentro do alvo Baseline do projeto, vem antes de
padrão legado, polyfill pesado ou biblioteca. Esta skill destila o Modern Web
Guidance (MWG), publicado pelo Google Chrome com contribuição de Mozilla e
Microsoft, no formato da casa: o critério de decisão e o método de varredura
(legacy scan). Os guias do MWG continuam lá; aqui não há cópia deles.

Vale para qualquer frontend web, com ou sem framework: o que muda é o recurso
da plataforma, não a stack.

---

QUANDO USAR

- Antes de escrever componente interativo (modal, menu, popover, accordion,
  select customizado, tooltip): perguntar primeiro se a plataforma já resolve.
- Antes de adicionar dependência de UI ou polyfill.
- Ao modernizar projeto existente: varrer, verificar, planejar, só então editar.
- Em code review de frontend, junto de `html-css-audit.md`.

Quando NÃO usar: decisão de design visual (isso é `design/`), e código que
precisa rodar em navegador fora do alvo declarado do projeto.

---

PRINCÍPIOS

1. **Baseline é o critério de adoção.** O recurso entra se está no alvo Baseline
   do projeto. Sem alvo declarado, o alvo é Baseline Widely available.
2. **API de plataforma antes de reimplementação.** O nativo traz performance e
   acessibilidade embutidas (foco, teclado, leitor de tela) que a versão em JS
   precisa refazer à mão, e quase sempre refaz pela metade.
3. **Fallback leve, não polyfill pesado.** Fora do alvo, progressive enhancement
   com `@supports` ou detecção de recurso. Biblioteca legada não volta como
   rede de segurança.
4. **Varrer antes de mudar.** Modernização começa por inventário verificado,
   não por refatoração oportunista arquivo a arquivo.
5. **Fallback intencional fica.** Código já protegido por `@supports`, ou
   mantido de propósito para um navegador do alvo, não é legado.

---

ALVO BASELINE

- **Newly available:** suportado por todos os navegadores core (Chrome, Edge,
  Firefox e Safari, desktop e mobile). Interoperável a partir dessa data.
- **Widely available:** 30 meses depois de virar Newly available.
- **Declarar o alvo** numa linha do arquivo de instruções do agente
  (`CLAUDE.md`, `AGENTS.md` ou equivalente), para a decisão ser do projeto e
  não do modelo:

      Alvo Baseline deste projeto: Baseline 2024.

- **Consultar o status** de um recurso: MDN (bloco Baseline no topo da página),
  webstatus.dev, Can I Use, auditoria Baseline do Lighthouse. Fonte comum por
  trás: o dataset `web-platform-dx/web-features`.
- Recurso de um motor só ou em origin trial fica fora do alvo por padrão. Entrar
  é decisão explícita, registrada no mesmo arquivo de instruções.

---

PARES LEGADO → NATIVO

Pares citados no fluxo de modernização oficial. Conferir o status de cada um
contra o alvo do projeto antes de trocar; vários são recentes.

| Sinal legado | Recurso nativo |
|---|---|
| Listener de clique que abre/fecha overlay | atributo `popover` + `popovertarget` |
| Checar o alvo do clique para fechar `<dialog>` | `<dialog closedby="any">` |
| JS que alterna classe no pai conforme estado do filho | `:has(:checked)`, `:has(:focus-visible)` |
| `max-height: 9999px` para animar accordion | `interpolate-size: allow-keywords` / `calc-size()` |
| Blocos `prefers-color-scheme: dark` duplicando tokens | `light-dark()` |
| Auto-resize de textarea medindo `scrollHeight` | `field-sizing: content` |
| `:invalid` marcando campo que o usuário nem tocou | `:user-invalid` / `:user-valid` |
| Enter submete sem checar composição (IME) | checar `event.isComposing` |
| Login/checkout sem `autocomplete` | tokens padronizados de `autocomplete` |
| Script de CDN sem verificação de integridade | `integrity` + `crossorigin="anonymous"` |

Famílias que o catálogo do MWG cobre e que costumam aparecer em varredura:

- Transição de página/estado feita em JS → View Transitions (mesmo documento,
  entre documentos, com escopo de componente).
- Media query para estilo de componente → container queries.
- Handler de scroll para animação → scroll-driven animations.
- Posicionamento de tooltip/menu por cálculo em JS → anchor positioning.
- Dropdown de `div`s aninhados → select customizável (`appearance: base-select`).
- Aritmética de datas com `Date` → Temporal.

---

LEGACY SCAN — O MÉTODO

Funciona com a ferramenta oficial ou na mão. A ordem é o que importa.

1. **Delimitar.** Um repositório ou uma pasta. Um componente isolado não é scan:
   é consulta pontual ao par correspondente.
2. **Varrer.** Levantar candidatos por sinal, sem editar nada.
   - Com a ferramenta: `npx modern-web-guidance legacy-scan <pasta> --json`
     (parsers locais de AST/DOM/CSS, sem LLM).
   - Na mão: busca textual pelos sinais da tabela, por exemplo:

         grep -rnE "max-height:\s*9999|scrollHeight|::-webkit-scrollbar" src/
         grep -rnE "prefers-color-scheme:\s*dark" src/
         grep -rnE "<script[^>]+src=\"https?://" --include=*.html .

3. **Verificar no contexto.** Cada candidato é lido com o código ao redor.
   Descartar: fallback intencional, trecho já sob `@supports`, falso positivo
   parecido (o `scrollHeight` que mede outra coisa). A busca acha candidato;
   quem decide é a leitura.
4. **Relatar e planejar antes de editar.** Lista: arquivo, sinal, recurso nativo,
   status no alvo, risco (comportamento, suporte). Aprovação antes da primeira
   troca.
5. **Trocar com fallback pelo alvo.** Dentro do alvo: troca direta. Fora:
   progressive enhancement. Nunca troca em massa automática: a mudança atravessa
   JS, HTML e CSS e mexe em comportamento.
6. **Revarrer e testar.** Scan de novo nos arquivos alterados, mais a suíte de
   testes e um teste de teclado/leitor de tela onde a troca envolveu interação.

Limite honesto: a varredura automática cobre uma fração dos casos (o próprio
MWG diz cerca de 20% dos guias). O resto aparece em review, consultando o par
na hora de escrever.

---

EXEMPLO

Antes — modal fechando por clique fora, em JS:

    dialog.addEventListener("click", (e) => {
      if (e.target === dialog) dialog.close();
    });

Depois — declarativo, se `closedby` está no alvo:

    <dialog closedby="any">…</dialog>

Fora do alvo, o listener fica, como fallback intencional, e o scan seguinte o
descarta na etapa 3.

Antes — textarea que cresce medindo altura:

    el.style.height = "auto";
    el.style.height = el.scrollHeight + "px";

Depois — CSS, com o JS só onde o recurso não existe:

    textarea { field-sizing: content; }

    if (!CSS.supports("field-sizing", "content")) { /* auto-resize antigo */ }

---

FERRAMENTA OFICIAL (OPCIONAL, NÃO VENDORIZADA)

O MWG é distribuído como skill + CLI (Apache-2.0), com guias versionados e
buscados sob demanda. Instalar é decisão do projeto consumidor; este acervo
não depende dela nem copia os guias.

- `npx modern-web-guidance@latest install` — instala no agente (Node 22+).
- `npx modern-web-guidance search "<texto>"` — encontra o guia de um caso.
- `npx modern-web-guidance retrieve <id>` — imprime o guia, com dados Baseline.
- `npx modern-web-guidance legacy-scan <pasta> --json` — o passo 2 acima.

---

FONTES

- Documentação: https://developer.chrome.com/docs/modern-web-guidance
- Fluxo de modernização (legacy scan):
  https://developer.chrome.com/docs/modern-web-guidance/modernization-workflow
- Catálogo de guias: https://developer.chrome.com/docs/modern-web-guidance/guides
- Repositório: https://github.com/GoogleChrome/modern-web-guidance
- Baseline: https://web.dev/baseline
- Status de recursos: https://webstatus.dev

---

## Skills Relacionadas

- `skills/frontend/html-css-audit.md` — semântica e CSS em review; esta skill
  decide quando o nativo substitui o JS.
- `skills/frontend/accessibility.md` — o ganho de acessibilidade do nativo
  ainda precisa ser verificado com teclado e leitor de tela.
- `skills/performance/performance-audit.md` — remoção de dependência legada
  aparece como ganho de bundle e de main thread.
- `skills/frontend/css-governance.md` — token e duplicação; `light-dark()` entra aqui.
