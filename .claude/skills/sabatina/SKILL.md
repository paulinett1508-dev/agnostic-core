---
name: sabatina
description: "Sabatina — Entrevista implacável sobre um plano ou decisão, em rodadas, até não sobrar nada assumido."
---

<!-- agnostic-core:generated — não editar; a fonte é .agnostic-core/skills/ -->

# Sabatina

Entrevista implacável sobre um plano ou decisão, em rodadas, até não sobrar nada assumido.
Mapeia o plano como árvore de decisões, pergunta em rodadas tudo o que já pode ser
decidido, recomenda uma resposta para cada pergunta, e só termina quando a árvore
inteira foi visitada. Nada é executado antes de a pessoa confirmar o entendimento.

Destilada da skill `grilling` de Matt Pocock (`mattpocock/skills`, MIT).

---

QUANDO USAR

- A pessoa tem um plano, desenho ou decisão e quer testá-lo antes de executar.
- Pedido como "me sabatina", "fura esse plano", "grill me", "testa minha ideia".
- Antes de uma mudança grande, quando o plano ainda tem decisões implícitas.

Precedência com o plugin `superpowers`: `superpowers:brainstorming` *cria* o desenho
a partir de uma ideia; a sabatina *testa* um plano que já existe. Ideia crua →
brainstorming. Plano pronto que precisa resistir a perguntas → sabatina.

---

O MÉTODO

**1. Árvore de decisões.** Cada decisão do plano se ramifica nas decisões que dependem
dela. "Vamos guardar os anexos no storage" abre: qual provedor, quem pode ler, quanto
tempo guarda, o que acontece ao excluir o pedido.

**2. Rodadas pela fronteira.** A fronteira é toda decisão cujos pré-requisitos já estão
resolvidos: as perguntas que dá para fazer *agora* sem adivinhar resposta que ainda
não veio. Uma rodada pergunta a fronteira inteira de uma vez, numerada, e espera.
Pergunta que depende de outra ainda aberta na mesma rodada fica para a rodada seguinte.

**3. Cada pergunta traz a resposta recomendada**, redigida para que "sim" aceite a
recomendação:

    P1 — Retenção dos anexos: guardar os anexos por 5 anos, o mesmo prazo
    fiscal do pedido?
    → Recomendo sim: alinha com a obrigação que já existe e evita uma
      segunda política de retenção.

    P2 — Acesso: só quem vê o pedido pode baixar o anexo, pela mesma regra
    de permissão?
    → Recomendo sim: um controle só, sem caminho paralelo para vazar.

**4. Fato é trabalho de quem sabatina; decisão é da pessoa.** Se uma pergunta depende
de um fato do ambiente (o que o código faz hoje, que versão está instalada, o que a
documentação diz), buscar o fato antes de perguntar. Nunca pedir à pessoa algo que dá
para descobrir. As decisões, sim, vão todas para ela.

**5. Recalcular a fronteira** a cada resposta: decisões resolvidas empurram a fronteira
para fora e liberam as perguntas que dependiam delas.

**6. Fim.** A sabatina termina quando a fronteira esvazia: todo ramo visitado, todo fato
levantado, nada assumido em silêncio. Então resumir as decisões tomadas e pedir
confirmação de que o entendimento é comum. Só depois disso agir.

---

REGISTRO DAS DECISÕES (OPCIONAL)

Decisão que vale além desta conversa — arquitetura, contrato, política — vira
registro durável enquanto a sabatina anda: ADR (ver `technical-docs.md`) ou o
documento de decisões do projeto. Termo de domínio que apareceu e foi definido vira
entrada de glossário.

---

ANTI-PADRÕES

- Uma pergunta por vez quando várias já estão na fronteira: a sabatina vira conta-gotas.
- Pergunta sem recomendação: transfere todo o trabalho de pensar para a pessoa.
- Perguntar à pessoa o que o código responderia.
- Perguntar na mesma rodada algo que depende de resposta ainda aberta.
- Começar a executar antes da confirmação final, "porque já ficou claro".

---

## Skills Relacionadas

- `skills/behavioral/cognitive-modes.md` — modos de raciocínio (steelman, red team) para
  usar dentro das recomendações.
- `skills/documentation/technical-docs.md` — ADR para registrar as decisões duráveis.
- `skills/audit/escada-de-decisao.md` — a sabatina define *o quê*; a escada define
  *quanto código* escrever depois.

---

Referências
- https://github.com/mattpocock/skills (Matt Pocock, MIT — skill `grilling`, origem do método)
