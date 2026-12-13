---
name: email-agentico-mcp
description: "E-mail Agêntico e MCP: assistente de IA com envio sempre revisado — Padrão para projetos que precisam de e-mail próprio (caixas"
---

<!-- agnostic-core:generated — não editar; a fonte é .agnostic-core/skills/ -->

# E-mail Agêntico e MCP: assistente de IA com envio sempre revisado

Padrão para projetos que precisam de **e-mail próprio** (caixas em domínio próprio, não só
envio transacional) e querem **agentes de IA** e/ou um **servidor MCP** sobre ele, sem deixar a IA
enviar nada sozinha.

Referência estudada: [`hieunc229/mailflare`](https://github.com/hieunc229/mailflare) (AGPL-3.0),
uma alternativa self-hosted ao Google Workspace (e-mail, calendário, drive, agentes). Lidos:
`README.md`, `AGENTS.md`, `AGENTIC.md`, `docs/email-assistant-and-mcp.md` e `src/app/mcp/route.ts`.
**Não lidos:** `src/lib/mcp/server.ts`, `src/lib/mcp/auth.ts`, `src/lib/agent/tools.ts`. O
`AGENTIC.md` do próprio repo declara que nenhum build ou teste foi rodado na implementação inicial.
Trate o que segue como **desenho de referência**, não como código validado. Não copie código do
repo (AGPL); reimplemente o padrão.

---

## Quando faz sentido

- O projeto **não tem e-mail** e precisa de caixas por usuário ou por equipe, com assistente de IA.
- Já existe e-mail e falta expor leitura e rascunho a assistentes externos (Claude, Cursor, etc.)
  por MCP, com escopo controlado.
- Quando **não** faz sentido: só disparo transacional (use Resend/SES direto) ou nenhuma
  necessidade de IA sobre a caixa.

---

## 1. A regra central: a IA propõe, uma pessoa envia

Nenhuma ferramenta de modelo ou de MCP chama a função de envio. O fluxo:

1. A IA cria um **rascunho** (linha comum de mensagem com `status = draft` + origem "IA").
2. Pedir "envie" no chat, ou chamar `request_send` no MCP, cria um **pedido de revisão**; não envia.
3. A aprovação fica vinculada a: usuário, caixa, **revisão** do rascunho e **hash do payload
   completo** (De, Para, Cc, Cco, assunto, corpo, anexos, cabeçalhos de threading, horário).
4. Só uma ação autenticada no navegador ("Confirmar e enviar", com CSRF) aprova. Chave MCP e
   modelo não conseguem chamá-la.
5. Aprovação expira (sugestão: 15 min), é consumida **uma vez** e é invalidada por qualquer edição.
6. Entrega com **deduplicação por ID de aprovação**. Timeout depois do provedor aceitar = resultado
   **desconhecido**, reconciliar em vez de reenviar (evita duplicado).
7. Auditar separadamente quem **propôs** (execução de IA ou chave MCP) e quem **aprovou**.

Frase de assentimento em linguagem natural **nunca** é token de autorização.

Armadilha vista na referência da Cloudflare (`agentic-inbox`): as ferramentas de envio do MCP
pedem confirmação "por descrição", mas o handler envia sem registro de aprovação no servidor.
Descrição de ferramenta não é controle; o controle tem que estar no código.

---

## 2. Ferramentas (mesmo registro para chat e MCP)

Um único registro de esquema + handler, com dois adaptadores (modelo e MCP). Nove ferramentas
cobrem o essencial, **nenhuma envia ou apaga definitivamente**:

| Ferramenta | Função |
|---|---|
| `list_emails` | Lista com cursor (padrão 20, máx. 50); cursor = ID de mensagem, não offset |
| `get_email` | Corpo em texto, metadados, anexos só como metadados, aviso de truncamento |
| `get_thread` | Thread em ordem cronológica, respeitando fronteira de caixa e de dono de rascunho |
| `search_emails` | Reusa a busca do produto; **sem SQL vindo do modelo** |
| `draft_email` / `draft_reply` | Remetente e destinatários resolvidos no servidor; reply deriva Reply-To e cabeçalhos |
| `mark_email_read` / `move_email` | Usa as permissões de mutação existentes; sem mover para enviado/rascunho |
| `discard_draft` | Só rascunho do próprio usuário, com revisão esperada |

Regras:
- No chat, a **caixa é fixada pelo servidor**; o modelo não escolhe `mailboxId`. No MCP, o ID vem
  como argumento e é validado contra as caixas permitidas da chave.
- **Reautorizar a cada chamada**, inclusive depois de uma resposta longa do modelo.
- Erros estáveis e estruturados: `not_found`, `permission_denied`, `conflict`, `rate_limited`,
  `provider_unavailable`.
- Ler pelo assistente **não** marca como lido implicitamente.

---

## 3. Servidor MCP: autenticação e superfície

- Transporte **Streamable HTTP** em `/mcp`, `Authorization: Bearer <chave>`.
- Chave criada na UI, **mostrada uma única vez**, guardada só como hash, com escopo próprio
  (não reutilizar escopos legados `send`/`jmap`/curinga, que furam a revisão).
- Escopo da chave = **caixas escolhidas ∩ ferramentas escolhidas ∩ permissões atuais do dono**.
  Alias herda a caixa-mãe.
- Proteções na rota: rejeitar `Origin` e `Host` diferentes do `APP_URL`, 401 com
  `WWW-Authenticate: Bearer`, **rate limit por chave** (429), handler por requisição fechado no
  `finally`.
- Chave de **gestão** (domínios, contas, caixas) separada da chave de **conteúdo** (e-mail). A de
  gestão não lê mensagem.
- Calendário com permissões separadas de leitura e de gestão. `create_event` pode gravar direto
  no MCP e só propor no assistente embutido; update e delete são sempre proposta. Ferramentas de
  evento que **não** enviam convite devem dizer isso na descrição.
- Datas em ISO 8601 com offset absoluto; limite de janela (a referência usa 90 dias).

---

## 4. Rascunho automático em e-mail recebido

- **Desligado por padrão**, ativado por caixa, com revisor designado, instruções de escrita e
  limite diário.
- Pular: spam, lixeira, remetente bloqueado, bounce, no-reply, lista, e-mail próprio, resposta
  automática, histórico importado, mensagem suspeita.
- Job **persistido e idempotente** (chave única caixa + mensagem + tipo), com lease e retry. A fila
  leva só o ID do job. A falha do modelo **nunca** pode atrasar a entrega do e-mail.
- O job roda com permissão mínima: ler a origem e a thread e criar **um** rascunho. Sem buscar
  outras conversas, mover, apagar ou escolher destinatário.
- Saída do modelo validada como estrutura; comentário solto do modelo **não** vira e-mail de
  fallback. Sinalizar truncamento de contexto.
- Respostas fora-do-escritório continuam um mecanismo separado do rascunho de IA.

---

## 5. Defesa contra prompt injection

O corpo do e-mail recebido é entrada hostil. Por isso:
- **Autoridade no código, não no prompt.** O modelo não tem ferramenta de envio, nem de troca de
  caixa, nem de aprovação. Mesmo um e-mail "convencendo" o modelo só gera um rascunho a revisar.
- Varredura de injeção e segunda passada para limpar comentário do rascunho são **defesa opcional**,
  não o controle principal.
- Chat renderizado como Markdown **sem HTML cru e sem imagem remota automática** (imagem remota
  vaza leitura e dados).
- Segredos, chaves de storage e cabeçalhos brutos fora de qualquer resultado de ferramenta.

---

## 6. Operação

- **Provedor de IA configurável** (Workers AI ou compatível com OpenAI), vários modelos, um por
  caixa. URL de provedor salva no app deve ser **HTTPS público**; endpoint privado (modelo local)
  só por variável de ambiente.
- **Uso e gasto:** total de requisições, gasto estimado, uso diário e log paginado.
- Conversa **privada por (usuário, caixa)**; outros delegados não veem.
- Fila de mensagens no chat: digitar enquanto o assistente responde; "Steer" interrompe e envia a
  próxima.
- Armazenar jobs e histórico no banco do produto, não em estado de memória do processo
  (timers em memória se perdem ao reiniciar).

---

## Checklist antes de adotar

- [ ] Nenhuma ferramenta de modelo/MCP chega à função de envio (verificar por teste, não por doc).
- [ ] Aprovação vinculada a hash do payload, expira, consumida uma vez, invalidada por edição.
- [ ] Credencial de MCP sem escopo legado que contorne a revisão.
- [ ] Rate limit por chave e checagem de `Origin`/`Host` na rota.
- [ ] Reautorização por chamada de ferramenta.
- [ ] Rascunho automático desligado por padrão e fora do caminho de entrega do e-mail.
- [ ] Chave de gestão separada da chave de conteúdo.
- [ ] Licença: referência AGPL-3.0; só o padrão foi adotado, nada copiado.

---

## Relacionadas

- `skills/mcp/ideias-de-mcp.md` (quando criar MCP e segurança geral)
- `skills/ai/ai-integration-patterns.md` (prompt injection, PII, fallback)
- `skills/security/api-hardening.md` (autenticação e rate limit de API)
