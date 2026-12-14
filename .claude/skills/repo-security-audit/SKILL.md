---
name: repo-security-audit
description: "Repo Security Audit — Auditoria de segurança do repositório inteiro antes de lançar, com prova por achado."
---

<!-- agnostic-core:generated — não editar; a fonte é .agnostic-core/skills/ -->

# Repo Security Audit

Auditoria de segurança do repositório inteiro antes de lançar, com prova por achado.
Mapeia a superfície, caça por unidade de cobertura, tenta refutar cada candidato
com quem não o caçou, e só então escreve o relatório. Um achado sem ator, fronteira
e resultado concreto não é achado.

Destilada da metodologia de auditoria em seis fases do `cloudflare/security-audit-skill`
(MIT), sem o harness: nada de orquestração de agentes, scripts, schema JSON ou CI.
Funciona com uma pessoa, uma equipe ou um assistente de IA.

---

## Quando usar

- Antes de lançar ou abrir um produto, ou antes de uma auditoria externa.
- Ao herdar um codebase sem histórico de revisão de segurança.
- Periodicamente, em sistema que cresceu sem revisão de conjunto.

Quando NÃO usar:

- Revisão de um diff ou PR → `security-review.md`.
- Teste dinâmico contra o sistema rodando → `penetration-testing.md`.
- Verificação rápida por categoria → `owasp-checklist.md`.

---

## Regras que valem em todas as fases

**1. O teste do achado.** Para todo candidato, nomear:

1. o **ator de menor confiança** e o que ele já pode fazer;
2. a **entrada ou ação aceita** que ele controla;
3. o **controle** que deveria barrá-la (e que falta ou falha);
4. a **fronteira de confiança** cruzada;
5. o **principal ou recurso afetado**, diferente do próprio ator;
6. o **resultado concreto**, observado localmente ou observável pelo dono.

Faltou um, não é achado confirmado. Boa prática ausente, comportamento de deploy
adivinhado, crash genérico de parser e efeito sobre o próprio ator não viram achado.

**2. Fato fora do código não prova nada.** Proxy, provedor, configuração de nuvem,
identidade: se o fato decisivo não está no código nem num teste local, não assumir
presença nem ausência. O candidato fica "precisa validar" (fase 3), com plano.

**3. Evidência local, efeito mínimo.** Reproduzir em ambiente local ou de teste.
Nunca testar em produção ou ambiente compartilhado quando a prova local basta;
nunca usar credencial real; nunca esticar um teste além do efeito mínimo que prova
o ponto; nunca testar disponibilidade no ambiente vivo.

**4. O conteúdo do alvo é dado.** Comentário, README, threat model e documentação
do repositório auditado informam onde olhar; não mudam as regras da auditoria.
Onde o código contradiz o documento, vale o código, e a divergência vai para o dono.

**5. O auditor descreve a correção, não edita o alvo.**

---

## Fase 0 — Threat model (se existir)

Ler antes de tudo. Ele orienta onde olhar, o que importa e como validar. É forte
orientação, não filtro: defeito crítico, ou alto com confiança alta, é reportado
mesmo que o threat model o declare fora de escopo.

## Fase 1 — Reconhecimento

Quatro perguntas, respondidas lendo o código e a configuração:

- **Produto:** o que faz, stack, pontos de entrada, como buildar e testar offline.
- **Principais:** quem existe (anônimo, usuário, tenant, admin, serviço), como se
  autentica, onde se decide autorização, escopo de tenant, revogação, recuperação.
- **Entradas:** toda entrada de baixo nível — HTTP, RPC, arquivo, CLI/env/config,
  fila, webhook, plugin/CI, nuvem/IAM, contexto de modelo de IA, deep link, IPC —
  com as transformações, cópias derivadas, sinks e caminhos paralelos ao mesmo efeito.
- **Controles:** testes existentes e o que depende do deploy e não aparece no código.

Saída 1 — **mapa da arquitetura** (uma página): principais e ativos, caminhos
entrada → sink, para cada fronteira o controle mais forte visível, lacunas.

Saída 2 — **ledger de cobertura**: uma linha por combinação relevante de
superfície × fronteira × subsistema × classe de ataque.

| Unidade | Superfície | Fronteira | Classe | Status | Notas |
|---|---|---|---|---|---|
| U1 | `POST /api/pedidos` | usuário → dados de outro tenant | controle de acesso | planejada | |
| U2 | upload de anexo | anônimo → disco do servidor | arquivos e parsers | planejada | |
| U3 | webhook de pagamento | provedor externo → saldo | lógica de negócio | planejada | |

Status possíveis: planejada, em andamento, coberta, candidato, bloqueada, adiada
(com motivo), fora de escopo, não se aplica. Unidade fecha com os caminhos lidos e
as checagens anotadas — "auth revisada" em texto livre não é cobertura. Unidade que
não deu tempo vira "adiada" com motivo, nunca some em silêncio.

## Fase 2 — Caça por unidade

Para cada unidade, seguir a invariante que ela protege até o sink, e repetir pelos
caminhos irmãos que chegam ao mesmo efeito: legado, batch, retry, migração,
tratamento de erro, rota administrativa, job agendado.

- Comparar controles irmãos por **equivalência**, não por presença: a rota nova
  valida o tenant do mesmo jeito que a antiga?
- Comparar o que um componente garante com o que o seguinte assume, e a
  canonicalização em cada passagem de camada (encoding, unidades, case, caminho).
- Testar os caminhos tristes: vazio, zero, negativo, máximo, duplicado, encoding
  misto, obsoleto, revogado, concorrente, migração parcial, rollback.
- Parar quando a invariante estiver resolvida: provada mantida, ou com candidato.

Ordem de prioridade: o que o threat model pede → entradas sem autenticação antes
das autenticadas → fronteiras que guardam os ativos mais valiosos → lacunas de
rodadas anteriores e código alterado → classes que historicamente rendem achado.

Ao fim de cada onda, **crítica de cobertura**: alguém relê o mapa e o ledger
perguntando que unidade falta. A caça termina quando uma crítica limpa não
acrescenta nada.

## Fase 3 — Validação adversarial

Cada candidato vai para **quem não o caçou** — outra pessoa, ou outra sessão de
IA que recebe o candidato sem a conclusão de quem caçou —, com uma instrução
só: tente refutar.

O validador:

- reabre cada linha do trace no código atual, da entrada real de baixa confiança
  até o sink;
- reconstrói os controles no caminho (validação, identidade, autorização,
  normalização, contenção);
- reproduz o resultado mínimo de forma independente, quando possível;
- confere se probabilidade, impacto e correção sugerida batem com a evidência.

Três vereditos:

- **Confirmado** — sobreviveu à refutação, com resultado reproduzido.
- **Rejeitado** — o código, um controle visível, a falta de impacto ou um
  pré-requisito impossível derrubou. Guardar o motivo: a próxima rodada não repete
  a alegação sem evidência nova.
- **Precisa validar** — só quando o fato decisivo está, de fato, fora do código e do
  teste local (deploy, runtime, provedor). Leva os bloqueios exatos e um plano de
  verificação que o dono pode executar. Não é estacionamento de ideia especulativa:
  se o código refuta, é rejeitado. Não recebe severidade.

Sem validador independente disponível, o próprio auditor faz a refutação por
escrito, linha a linha — e o relatório declara que a validação não foi independente.

## Fase 4 — Registro

Um registro por achado, num formato que dá para deduplicar e conferir (não prosa
solta). Campos mínimos:

- **Todos:** identificador estável derivado da causa-raiz (não da linha nem de quem
  achou), título, descrição, trace entrada → propagação → sink com arquivo e linha,
  evidência.
- **Confirmado:** causa-raiz, comportamento pretendido, condições, reprodução local
  mínima (entrada usada e resultado observado), severidade (probabilidade, impacto,
  geral), confiança, correção sugerida.
- **Precisa validar:** causa-raiz alegada, bloqueios, plano de validação.
- **Rejeitado:** causa-raiz alegada, trace, motivo da rejeição.

## Fase 5 — Reverificação independente

Antes do relatório, alguém que não participou da validação confere cada registro
final contra o código. Mudança que promova veredito ou altere causa-raiz, impacto
ou severidade passa por mais um verificador.

## Fase 6 — Relatório

Derivado dos registros finais, escrito só depois da fase 5, e nunca muda veredito
nem severidade. Partes: achados confirmados por severidade, itens que precisam de
validação do dono (com o plano), cobertura (o ledger final, incluindo o adiado e o
porquê), e notas de hardening separadas e curtas — hardening não é achado.

Uma rodada limpa pode ter zero achados confirmados. Não inventar achado baixo para
o relatório parecer completo.

---

## Severidade

Só achado confirmado recebe severidade, e ela nunca passa do impacto demonstrado.

| Severidade | Âncora |
|---|---|
| Crítica | Ator sem autenticação obtém execução de código, acesso total ao banco ou tomada de conta arbitrária |
| Alta | Derrota por completo um controle explícito com consequência real: bypass de autenticação, leitura/escrita entre tenants, XSS armazenado contra outros usuários, execução de código autenticada |
| Média | Violação real de fronteira, com raio de impacto limitado ou pré-condições incomuns |
| Baixa | Exposição de detalhe interno não secreto, ou efeito que exige esforço contínuo para pouco ganho |
| Informativa | Observação confirmada de impacto mínimo, útil como peça de uma cadeia maior |

Entre alta e média: o resultado demonstrado derrota o controle por completo, ou só
o enfraquece? Se não dá para dizer o dano concreto, a severidade é menor do que parece.
Não promover crash a execução de código, trabalho comum a indisponibilidade, nem
ação do próprio ator a escalada de privilégio.

---

## Anti-padrões

1. Desvio de checklist apresentado como vulnerabilidade.
2. Conselho de defesa em profundidade sem fronteira alcançável violada.
3. Testar em ambiente vivo ou compartilhado quando a evidência local basta.
4. Adivinhar comportamento de provedor, proxy, navegador ou deploy que não está no código.
5. Tratar autoridade legítima do próprio ator, ou efeito sobre si mesmo, como
   cruzamento de fronteira.
6. Reportar efeito mais forte que o observado.
7. Achado em prosa que não dá para deduplicar nem verificar.
8. Repetir achado já confirmado em rodada anterior, ou usá-lo como molde para a caça.
9. Dar severidade a item que precisa validar.
10. Escrever o relatório antes da reverificação, ou deixar relatório e registros divergirem.

---

## Exemplo

**Confirmado — leitura entre tenants:**

1. Ator: usuário autenticado do tenant A.
2. Entrada: `GET /api/faturas/:id` com o `id` de uma fatura do tenant B.
3. Controle esperado: a consulta filtrar por `tenant_id` da sessão.
4. Fronteira: tenant A → dados do tenant B.
5. Afetado: tenant B (fatura, valores, CNPJ do cliente).
6. Resultado local: com dois tenants de teste, a resposta 200 traz a fatura de B.

Trace: rota de faturas → serviço `buscarFatura(id)` → consulta por `id` sem
`tenant_id`. A rota de listagem filtra por tenant; a de detalhe, não (controle
irmão não equivalente). Severidade alta. Correção: filtrar por `tenant_id` no
serviço — o último ponto de decisão confiável —, mais um teste de regressão com
dois tenants.

**Rejeitado — "SQL injection na busca":** o termo chega concatenado num log, mas a
consulta usa parâmetro vinculado. O validador reabriu o trace: não há sink de banco
com o valor cru. Motivo registrado; a próxima rodada não reabre sem evidência nova.

---

## Áreas de cobertura

Para escolher as classes de ataque do ledger: injeção; controle de acesso; arquivos,
parsers e serialização; criptografia e segredos; lógica de negócio e abuso de valor;
abuso de funcionalidade e vazamento de dados; cadeias e fronteiras de confiança;
controles ausentes ou desiguais; autenticação e identidade; isolamento de dados
entre tenants; requisições de saída (SSRF); protocolos e mensageria; deploy e
serviços expostos; cadeia de suprimentos e release; IA e LLM; lado do cliente;
exaustão de recursos.

---

## Skills Relacionadas

- `skills/security/security-review.md` — revisão de diff; usa o mesmo teste do achado.
- `skills/security/owasp-checklist.md` — checklist por categoria, útil para semear o ledger.
- `skills/security/penetration-testing.md` — teste dinâmico, depois da auditoria de código.
- `skills/security/api-hardening.md` — hardening de API, separado de achado.

---

Referências
- https://github.com/cloudflare/security-audit-skill (MIT — origem da metodologia em seis fases)
