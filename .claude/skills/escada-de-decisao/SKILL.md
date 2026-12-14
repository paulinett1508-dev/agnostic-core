---
name: escada-de-decisao
description: "Escada de Decisão — a menor mudança completa — Menor mudança completa: YAGNI, reuso, stdlib/nativo, uma linha, só então o mínimo."
---

<!-- agnostic-core:generated — não editar; a fonte é .agnostic-core/skills/ -->

# Escada de Decisão — a menor mudança completa

Menor mudança completa: YAGNI, reuso, stdlib/nativo, uma linha, só então o mínimo.
A melhor linha de código é a que não precisou ser escrita. Antes de escrever,
subir a escada e parar no primeiro degrau que resolve o problema inteiro.
A escada decide *quanto* código escrever; não decide se a mudança termina.
Termina sempre: preguiça na solução, nunca na mudança.

Destilada do Ponytail (MIT), sem os hooks, plugins e o modo sempre ativo do
original: aqui é skill técnica, acionada quando o assunto aparece.

---

QUANDO USAR

- Qualquer tarefa de escrever, corrigir, refatorar ou revisar código.
- Ao escolher dependência.
- Quando a solução parece grande demais para o problema, ou alguém pede
  "a solução mais simples", "yagni", "sem overengineering".

Complementa `pre-implementation.md` (checklist de modularidade e impacto, que
nunca é pulado) e serve de régua para `repo-overengineering-audit.md`, que
aplica a mesma escada retroativamente ao repositório inteiro.

---

ANTES DE SUBIR: O ESCOPO

Ler a tarefa e o código que ela toca. Listar todo lugar que a mudança precisa
alcançar: chamadores, testes, fixtures, configuração, exports. Verificar o que
ela pode quebrar para quem usa: dado que destrói ou expõe, chamador que para de
funcionar. Isso é escopo. Funcionalidade extra não é.

A escada roda depois de entender o problema, nunca no lugar disso.

---

A ESCADA (pare no primeiro degrau que resolve)

1. **Precisa existir?** Pular funcionalidade, opção e flexibilidade que ninguém
   pediu, e nomear o que foi pulado em uma linha. Pedido vago ("faz um X") recebe
   a menor versão que cumpre a função central.
2. **Já existe no codebase?** Helper, componente, serviço, padrão: usar do jeito
   que o código ao redor usa. Buscar por nome e por comportamento antes de
   concluir que não existe.
3. **Biblioteca padrão ou dependência já instalada resolve?** Consultar a
   documentação oficial e confirmar a versão. Nunca adicionar dependência nova
   para meia dúzia de linhas.
4. **Recurso nativo da linguagem ou da plataforma resolve?** Usar o nativo.
   A ordem importa: componente da casa (degrau 2) vence widget nativo. No
   frontend, o critério de quando o nativo entra está em
   [`modern-web-guidance.md`](../frontend/modern-web-guidance.md).
5. **Cabe em uma linha que se entende de primeira?** Uma linha. Linha que
   precisa ser decifrada não é curta.
6. **Só então:** o mínimo de código que funciona, proporcional à complexidade
   real do problema.

Sem abstração, wrapper, conversão de tipo, opção, configuração ou código "para
depois" que ninguém pediu. Manter os valores na forma que a plataforma já
entrega. Apagar vence acrescentar. Manter a estrutura que o codebase já tem:
camadas, interfaces, convenções. Entre opções do mesmo tamanho, a que acerta os
casos de borda.

---

PREGUIÇA NA SOLUÇÃO, NUNCA NA MUDANÇA

- A mudança termina em tudo o que ela quebra: chamadores, testes, fixtures,
  configuração, exports. Diff curto que deixa chamador quebrado não é curto.
- Correção de bug: buscar todos os chamadores da função antes de editar e
  corrigir a causa uma vez, no código compartilhado.
- Código movido ou fundido leva junto o tratamento de erro e a validação.
- Lógica nova não trivial (ramo, laço, parser, dinheiro, segurança, script
  novo) sai com um teste pequeno ou um assert. Mudança trivial dispensa.
- Comentário só para o porquê que o código não mostra, em uma linha.
- Atalho consciente com limite conhecido vira comentário no código, no formato
  `shortcut: <o limite>, <quando evoluir>`, e entra no ledger de débito descrito
  em [`repo-overengineering-audit.md`](repo-overengineering-audit.md).

**Nunca cortar por economia:** validação em fronteira de confiança, tratamento
de erro que evita perda de dado, segurança, acessibilidade, calibração que o
hardware real exige, e qualquer coisa que o usuário pediu.

---

NÍVEIS

O nível é pedido em texto, na conversa ou no arquivo de instruções do projeto
(ex.: "escada no nível lite"). Sem pedido, vale **full**.

| Nível | Comportamento |
|---|---|
| **lite** | Construir o que foi pedido. Nomear em uma linha a opção menor e deixar a pessoa escolher. |
| **full** | A escada e as regras acima. Padrão. |
| **ultra** | Também questionar o pedido: antes de construir, contestar a parte que a necessidade não justifica. |

---

EXEMPLOS

Pedido: "exibir o total em reais na tela de pedido".

- Degrau 1: precisa — está no pedido.
- Degrau 2: o projeto já tem `formatMoney()` em `utils/format`? Usar. Para aqui.
- Se não tem, degrau 4: o formatador de número com localidade da plataforma
  (ex.: `Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL" })` em
  JavaScript, `locale`/`babel` em Python) resolve. Adicionar uma biblioteca de
  formatação monetária para isso é pular degrau.

Pedido: "abrir um modal de confirmação ao excluir".

- Degrau 2 antes do 4: se o projeto tem um componente `ConfirmDialog`, ele vence
  o `<dialog>` nativo — é o que o resto da interface usa, com o estilo e o foco
  já resolvidos.
- Sem componente da casa: `<dialog>` nativo, não biblioteca de modal.

Atalho consciente:

    // shortcut: busca linear em memória, ok até ~1.000 itens; trocar por índice
    // no banco quando a lista passar disso
    const item = itens.find((i) => i.id === id);

---

## Skills Relacionadas

- `skills/audit/pre-implementation.md` — checklist de modularidade e impacto,
  aplicado depois da escada e nunca pulado.
- `skills/audit/repo-overengineering-audit.md` — a mesma escada aplicada
  retroativamente, com o ledger de débito.
- `skills/frontend/modern-web-guidance.md` — quando o recurso nativo da web
  entra (degrau 4).

---

Referências
- https://github.com/DietrichGebert/ponytail (Ponytail, MIT — origem da escada,
  das regras de "preguiça na solução" e dos níveis)
- https://martinfowler.com/bliki/Yagni.html (YAGNI)
