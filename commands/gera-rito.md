---
description: Inicia um Rito de Projeto Grande (ver skill `rito-projeto-grande`) — cria as 9 fases com portão explícito entre elas para um projeto de peso real.
argument-hint: <slug> "<nome do projeto>" ["<resumo do briefing, opcional>"]
---

# /gera-rito

Comando de exemplo, no formato de slash command do Claude Code, para
acionar o fluxo descrito na skill `rito-projeto-grande`. Ele documenta o
**padrão**, não entrega um script pronto — adapte o script real
(`scripts/gera-rito.sh` no seu próprio projeto) ao seu kanban/CRM.

## O que este comando deve fazer

Ao receber `$ARGUMENTS` no formato `<slug> "<nome do projeto>"
["<resumo opcional>"]`:

1. **Validar o `<slug>`**: só `[a-z0-9-]`, nada mais. Esse slug identifica
   o rito em todos os cards criados (ex.: `lancamento-produto-v2`).
2. **Criar 9 cards** no seu quadro/kanban, todos com o mesmo campo de
   categoria (ex. `acao_tipo='rito-projeto-grande'`) e o mesmo `slug`,
   numerados 1 a 9 conforme a tabela de fases da skill
   `rito-projeto-grande`:
   - Fase 1 (Entrada — briefing) nasce **direto na coluna "aguardando
     humano"** — nunca pulada, mesmo que o briefing pareça óbvio.
   - Fases 2 a 9 nascem numa coluna bloqueada (ex. `ideias`), esperando o
     motor de portão liberar uma a uma.
3. Se houver `<resumo opcional>`, grave-o como contexto inicial da Fase 1
   (campo de descrição do card), para quem for confirmar o briefing já
   ter algo concreto para reagir — não para substituir a confirmação
   explícita.

## Como acionar (duas formas, mesmo efeito)

**Terminal** (forma canônica, chamando o script real do seu projeto):
```bash
bash scripts/gera-rito.sh <slug> "<nome do projeto>" ["<resumo do briefing>"]
```

**Chat/slash command** (esta forma): escrever
```
/gera-rito <slug> "<nome do projeto>"
```
numa sessão do Claude Code que tenha este comando instalado. É uma
convenção de leitura — a sessão que processa a mensagem roda o script
equivalente; não existe gatilho automático fora de uma sessão ativa, a
menos que seu projeto tenha um cron separado para isso.

## Depois de criar os cards

Lembre quem está operando que:
- O avanço de fase depende de um **portão textual explícito** — um
  comentário `PORTAO-OK: <resumo>` para as fases 2-7 e 9, ou um
  comentário do autor humano de verdade (≥15 caracteres reais) para as
  fases 1 e 8.
- Um motor de avanço (cron determinístico, sem sessão de IA, rodando a
  cada N minutos) é quem confere o portão e libera a próxima fase — ele
  não julga se o CONTEÚDO está bom, só se a evidência do portão existe.
  Veja a skill `rito-projeto-grande` para o desenho completo desse motor.
