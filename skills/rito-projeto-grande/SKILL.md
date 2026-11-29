---
name: rito-projeto-grande
description: Use esta skill sempre que um projeto GRANDE for aprovado (lançamento de produto, campanha de tráfego pago nova, jornada/produto novo, qualquer iniciativa que atravesse pesquisa → estratégia → copy/design → automação → mídia → ativação com gasto ou deploy). NÃO use para card do dia a dia, ajuste pontual ou tarefa de uma fase só — é sobrecarga desnecessária pra isso.
---

# Rito de Projeto Grande

Parte do **Kelly Model**. Formaliza uma sequência de fases com **portão
explícito** entre elas — sem isso, um projeto grande corre organicamente
entre os agentes (estratégia propõe, produção de conteúdo escreve, design
desenha, tráfego pago estrutura mídia, automação/desenvolvimento
implementam) sem nenhum "não avança para a próxima fase sem confirmar que
esta terminou direito".

**Problema real que motiva isto:** numa operação multiagente é fácil uma
proposta de agente ser tratada, na prática, como decisão final sem passar
por todas as etapas — um "aprovado" de uma palavra cobre a ideia geral E o
detalhe de execução que o humano nunca pesou conscientemente. O Rito não
resolve isso reescrevendo instrução (checagem crítica vira código, não
reforço de texto) — vira **checagem determinística de portão**: o card só
avança quando existe uma evidência textual concreta de que o critério foi
cumprido.

## Quando usar (e quando NÃO usar)

Use para projeto de peso real: lançamento de produto novo, campanha de
tráfego pago nova, jornada/produto novo. **Não use** para: ajuste de copy
pontual, 1 post do calendário, correção de bug, tarefa de fase única. A
régua de "isso é grande o bastante" é julgamento de quem aciona (o humano
responsável ou o agente coordenador) — o rito não se aplica sozinho.

## As 9 fases fixas

| # | Fase | Responsável | Portão pra avançar |
|---|---|---|---|
| 1 | **Entrada — Briefing confirmado pelo humano responsável** | humano | Comentário do autor humano (≥15 caracteres reais, não "ok" vazio) confirmando objetivo, prazo e teto de orçamento (se houver gasto). **NUNCA pulada**, mesmo que o briefing pareça óbvio. |
| 2 | Pesquisa | agente de pesquisa | Achados de pesquisa entregues + comentário `PORTAO-OK: <resumo>` explicando por que já embasa a estratégia. |
| 3 | Estratégia | agente de estratégia | Plano por canal com métrica de sucesso esperada. Se envolve orçamento, a sub-decisão de valor é isolada num comentário separado para o humano decidir (regra "não empacotar decisão dentro do parecer"). `PORTAO-OK: <resumo>`. |
| 4 | Copy/Design | agente de produção de conteúdo + agente de design | Peças entregues e conferidas contra o guia de identidade visual e o guia de tom de voz da marca (e uma skill de design premium, se for peça de peso/venda). `PORTAO-OK: <resumo>`. |
| 5 | Funil/Automação | agente de automação/infra (workflow/banco) + agente de desenvolvimento (app/páginas) | Implementação testada em **ambiente de teste — nunca em produção nesta fase**. Evidência real anexada (log, chamada de teste, consulta ao banco). `PORTAO-OK: <resumo + evidência>`. |
| 6 | Mídia configurada mas **NÃO ativada** | agente de tráfego pago | Estrutura de campanha/públicos/orçamento pronta no rascunho da plataforma, status pausado. **Zero gasto disparado.** `PORTAO-OK: <resumo>`. |
| 7 | Qualidade — revisão dupla | quem entregou + 2ª checagem independente | Uma skill de revisão textual aplicada a todo texto **E** uma segunda checagem técnica REAL (não "parece bom"): render real para PDF/imagem, chamada real ao endpoint, consulta real ao banco, checklist "isso está genérico?" para peça visual. `PORTAO-OK: <resumo>`. |
| 8 | **Ativação** | humano responsável (trava fixa) | Comentário do autor humano (≥15 caracteres reais) com aprovação **EXPLÍCITA** autorizando o gasto/deploy/mensagem. É aqui que as 3 travas fixas (dinheiro, mensagem a cliente externo, deploy em produção) entram formalmente no fluxo — **a regra das 3 travas não muda**, só ganha um lugar nomeado. |
| 9 | Monitoramento/Retrospectiva | agente coordenador + agente relevante da frente | Janela de acompanhamento cumprida (mínimo 7 dias) com números reais comparados à expectativa da Fase 3, e 1 lição registrada no histórico do projeto. Fecha o rito. |

## Como acionar

**Terminal** (forma canônica):
```bash
bash scripts/gera-rito.sh <slug> "<nome do projeto>" ["<resumo do briefing, opcional>"]
```
`<slug>`: só `[a-z0-9-]`, identifica o rito (ex.: `lancamento-produto-v2`).

**Chat** (convenção, não é gatilho técnico automático): escrever
`#rito <slug> "<nome do projeto>"` numa mensagem — qualquer sessão (agente
coordenador ou subagente) que ler essa mensagem roda o comando acima na
hora. Não existe hook que dispare isso sozinho; é uma convenção de leitura,
igual a outras instruções que dependem de uma sessão ativa para executar.

O script cria os 9 cards num quadro/kanban, todos com o mesmo tipo de ação
(ex.: `rito-projeto-grande`). A **Fase 1 nasce na coluna "aguardando
humano"** — nunca pulada. As **Fases 2-9 nascem numa coluna bloqueada**
(ex.: `ideias`).

## Como as fases avançam

Um script companheiro (cron puramente determinístico, sem sessão de IA, ex.
a cada 30 min) confere, para a fase mais alta já concluída de cada rito
ativo, se o portão foi confirmado:
- **Fases 1 e 8**: exige comentário do autor humano exato, com pelo menos
  15 caracteres.
- **Demais fases**: exige comentário (de qualquer autor) começando com
  `PORTAO-OK` (case-insensitive).

Se o portão bate, libera a próxima fase automaticamente: move da coluna
bloqueada para a fila de trabalho (ou direto para "aguardando humano" no
caso da Fase 8, Ativação, que sempre depende do humano de qualquer forma) e
comenta a liberação. Se a fase está concluída mas sem portão, comenta um
lembrete idempotente (uma vez só) pedindo o `PORTAO-OK` — **nunca avança
sozinho sem a evidência textual do portão**. Quando as 9 fases fecham,
comenta o encerramento do rito uma vez.

**O que o motor NÃO faz:** não julga se o CONTEÚDO da fase está bom — só
confere se a evidência textual do portão existe. Um `PORTAO-OK` de um
agente comum não deve conseguir enganar as fases 1/8 (que exigem o autor
humano de verdade) — teste isso com um rito sintético antes de confiar na
implementação.

## Por que isso não é decoração

- Formaliza — mas não substitui — as 3 travas fixas (gasto, mensagem a
  cliente externo, deploy em produção): elas continuam do humano
  responsável, só ganham um lugar certo no fluxo (Fase 8) em vez de
  aparecerem em qualquer ponto do processo.
- O portão é uma checagem **determinística** (existe ou não existe o
  comentário certo), não uma instrução que uma sessão de IA pode esquecer
  de seguir.
- Fecha o gap de uma proposta de agente virar decisão de produção sozinha —
  precisa passar pela Fase 7 (qualidade) e pela Fase 8 (aprovação explícita
  do humano) antes de qualquer gasto ou deploy.
