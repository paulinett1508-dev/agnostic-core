---
name: systematic-debugging
description: "Debugging Sistematico — Processo de 4 fases para investigar e corrigir bugs de forma metodica."
---

<!-- agnostic-core:generated — não editar; a fonte é .agnostic-core/skills/ -->

Debugging Sistematico

Processo de 4 fases para investigar e corrigir bugs de forma metodica.

Adaptado do antigravity-kit (MIT). Fonte: https://github.com/vudovn/antigravity-kit

> **Precedência:** com o plugin `superpowers` do Claude Code ativo, use
> `superpowers:systematic-debugging` no lugar desta skill — a de lá é acoplada ao harness (plan mode,
> subagentes, worktree). Esta versão existe para quem não tem o plugin: Cursor,
> Copilot, Codex, ou Claude Code sem ele. Regra e exclusões prontas em
> [docs/precedencia-de-skills.md](../../docs/precedencia-de-skills.md).

---

PROCESSO DE 4 FASES

  1. REPRODUZIR → confirmar o bug com passos exatos
  2. ISOLAR    → reduzir o escopo ate encontrar a area do problema
  3. ENTENDER  → descobrir a causa raiz (nao o sintoma)
  4. CORRIGIR  → aplicar a correcao e prevenir regressao

---

FASE 1 — REPRODUZIR

Objetivo: transformar "ta dando erro" em passos reproduziveis.

Coletar informacoes:
  - [ ] Qual o comportamento esperado?
  - [ ] Qual o comportamento observado?
  - [ ] Passos exatos para reproduzir (1, 2, 3...)
  - [ ] Ambiente: browser, OS, versao do app, staging/producao?
  - [ ] Frequencia: sempre, as vezes, raro, apenas uma vez?
  - [ ] Quando comecou? (correlacionar com deploys recentes)

Taxa de reproducao:
  Sempre (100%)     → mais facil de debugar; seguir para fase 2
  Frequente (>50%)  → tentar identificar condicoes; pode ser race condition
  Raro (<50%)       → coletar mais dados; logs, monitoring, user reports
  Nao reproduzivel  → pedir mais informacoes; pode ser especifico do ambiente

Se nao conseguir reproduzir:
  - Verificar diferencas de ambiente (producao vs local)
  - Verificar dados especificos do usuario
  - Adicionar logging temporario para capturar o proximo ocorrencia

Laco de feedback — o centro da fase:
  Reproduzir e ter UM comando que fica vermelho neste bug: o sintoma exato
  que foi relatado, nao "rodou sem erro". Com ele, bisect, hipotese e
  instrumentacao viram mecanica; sem ele, ler codigo nao salva.

  Formas de montar, mais ou menos nesta ordem:
    teste falhando na costura que alcanca o bug (unitario, integracao, e2e)
    script HTTP contra o servidor de dev
    CLI com entrada fixa, comparando a saida com uma saida boa conhecida
    navegador headless que dirige a tela e confere DOM, console ou rede
    replay de um payload ou log real gravado em disco
    harness descartavel com o pedaco minimo do sistema
    laco com 1.000 entradas aleatorias, quando o erro e "as vezes"
    bisect automatizado entre dois estados conhecidos (git bisect run)
    diferencial: mesma entrada na versao antiga e na nova, comparar saidas

  O laco esta pronto quando e: capaz de ficar vermelho neste bug,
  deterministico, rapido (segundos) e ja foi rodado ao menos uma vez.
  Bug intermitente: a meta e subir a taxa de reproducao (repetir 100x,
  paralelizar, estressar, estreitar a janela), nao uma reproducao limpa.

  Sem laco possivel: dizer isso explicitamente, listar o que foi tentado e
  pedir acesso ao ambiente que reproduz, um artefato capturado ou permissao
  para instrumentacao temporaria. Nao seguir para hipotese sem laco.

  Segredos: comando, saida e artefato mostrados levam <REDACTED> no lugar de
  token, senha e header de autenticacao. Credencial fica em variavel de
  ambiente, nao no texto do laco.

---

FASE 2 — ISOLAR

Objetivo: reduzir o universo de possibilidades.

Perguntas de isolamento:
  - [ ] Quando comecou? Correlacionar com commits/deploys recentes (git log, git bisect)
  - [ ] O que mudou? Diff entre versao que funciona e versao com bug
  - [ ] Ocorre em todos os ambientes? (local, staging, producao)
  - [ ] Ocorre com todos os usuarios ou dados especificos?
  - [ ] Qual o caso minimo de reproducao? (remover complexidade ate o essencial)

Tecnicas de isolamento:
  git bisect         → encontrar o commit que introduziu o bug
  Comentar codigo    → remover partes ate o bug desaparecer
  Dados minimos      → testar com o menor input que reproduz o problema
  Ambiente limpo     → testar sem extensoes, cache, plugins

Minimizar: cortar entrada, chamador, config, dado ou passo UM de cada vez,
rodando o laco apos cada corte. Pronto quando todo elemento que sobrou e
necessario: tirar qualquer um deixa o laco verde. O caso minimo encolhe as
hipoteses da fase 3 e vira o teste de regressao da fase 4.

---

FASE 3 — ENTENDER

Objetivo: encontrar a causa raiz, nao apenas o sintoma.

Hipoteses antes de testar qualquer uma: 3 a 5, ranqueadas. Uma so ancora na
primeira ideia plausivel. Cada uma falseavel, com a previsao que ela faz:

  "Se <X> e a causa, mudar <Y> faz o bug sumir / mudar <Z> piora."

Sem previsao, e palpite: descartar ou afiar. Mostrar a lista ranqueada a quem
conhece o sistema antes de testar: um "acabamos de mudar o #3" reordena tudo.

Instrumentar: cada sonda responde a uma previsao, uma variavel por vez.
Depurador antes de log; log so nas fronteiras que separam hipoteses, nunca
"logar tudo e dar grep". Todo log de debug leva uma tag unica, ex.:
[DEBUG-a4f2], para a limpeza ser um grep. Regressao de performance: medir a
linha de base primeiro (timer, profiler, plano de query) e bisectar.

5 Whys (5 Porques):
  Por que o usuario ve erro 500?
    → Porque a query retorna null
  Por que a query retorna null?
    → Porque o campo foi renomeado na migration
  Por que o campo renomeado quebrou?
    → Porque o codigo ainda referencia o nome antigo
  Por que o codigo nao foi atualizado?
    → Porque a migration e o codigo foram em commits separados sem teste
  Por que nao foi pego nos testes?
    → Porque nao tem teste de integracao para esse endpoint

Causa raiz encontrada: falta de teste de integracao + migration sem coordenar com codigo.

Diferenciar:
  Sintoma        → erro 500 no endpoint /api/users
  Causa imediata → campo 'name' renomeado para 'full_name' na tabela
  Causa raiz     → processo de migration sem checklist de verificacao

---

FASE 4 — CORRIGIR E VERIFICAR

Objetivo: corrigir a causa raiz e prevenir regressao.

Antes de corrigir:
  - [ ] Entendi a causa raiz (nao apenas o sintoma)?
  - [ ] A correcao resolve a causa raiz ou apenas mascara o sintoma?
  - [ ] A correcao pode introduzir efeitos colaterais?

Apos corrigir:
  - [ ] O bug nao reproduz mais (testar com os passos da fase 1)
  - [ ] Funcionalidades relacionadas continuam funcionando
  - [ ] Teste de regressao adicionado (para que o bug nao volte)
  - [ ] Sem efeitos colaterais em outras areas

Teste de regressao so na costura certa: a que exercita o padrao real do bug
como ele ocorre no chamador. Costura rasa demais (um chamador so, quando o bug
precisa de varios) da falsa confianca. Sem costura certa, isso e um achado:
registrar que a arquitetura impede travar o bug.

Com costura certa: transformar o caso minimo em teste, ve-lo falhar, aplicar a
correcao, ve-lo passar, e rodar de novo o laco da fase 1 no cenario original.

Limpeza, antes de declarar pronto:
  - [ ] O laco original nao reproduz mais
  - [ ] Teste de regressao passa (ou a falta de costura esta registrada)
  - [ ] Logs de debug removidos (grep pela tag)
  - [ ] Prototipos descartaveis apagados
  - [ ] A hipotese que se confirmou esta no commit ou no PR

Prevencao:
  - Adicionar teste que falha sem a correcao (teste de regressao)
  - Se aplicavel: adicionar validacao, constraint, ou checklist
  - Documentar a causa raiz para referencia futura (se nao-obvio)

---

CHECKLIST RAPIDO

Antes de comecar:
  - [ ] Tenho passos claros de reproducao?
  - [ ] Sei quando comecou (ou correlacao com mudancas recentes)?
  - [ ] Sei em quais ambientes ocorre?

Durante investigacao:
  - [ ] Estou olhando para a causa raiz ou apenas o sintoma?
  - [ ] Estou usando dados/evidencias ou chutando?
  - [ ] Ja isolei o escopo (git bisect, caso minimo)?

Apos correcao:
  - [ ] Bug nao reproduz com os passos originais?
  - [ ] Teste de regressao adicionado?
  - [ ] Areas relacionadas verificadas?

---

ANTI-PATTERNS DE DEBUGGING

  ✗ Mudancas aleatorias ("vou mudar aqui pra ver se funciona")
    → Use evidencias, nao intuicao

  ✗ Ler codigo montando teoria antes de ter o laco que fica vermelho
    → Laco primeiro; hipotese depois

  ✗ Ignorar evidencias que contradizem sua hipotese
    → Se os dados nao batem com sua teoria, mude a teoria

  ✗ Parar no sintoma ("consertei o erro 500")
    → Sempre perguntar "por que isso aconteceu?"

  ✗ Nao adicionar teste de regressao
    → Sem teste, o bug vai voltar

  ✗ Debugar em producao com mudancas ao vivo
    → Reproduzir localmente; se impossivel, usar feature flag

  ✗ "Funciona na minha maquina"
    → Verificar diferencas de ambiente, dados, configuracao

---

SKILLS A CONSULTAR

  skills/audit/code-review.md          Checklist de revisao (prevencao)
  skills/testing/unit-testing.md       Testes de regressao
  skills/testing/integration-testing.md  Testes de integracao
  commands/workflows/debug.md          Workflow de debug

Referencias
  https://github.com/vudovn/antigravity-kit (MIT — processo de 4 fases)
  https://github.com/mattpocock/skills (Matt Pocock, MIT — skill diagnosing-bugs:
    laco de feedback, minimizacao, hipoteses falseaveis, instrumentacao com tag)
