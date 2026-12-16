---
name: calendario-aquecimento-comunidade
description: Use quando o pedido for "manter uma comunidade (grupo de WhatsApp, Discord, Telegram) aquecida com conteúdo de valor, sem vender o tempo todo". Documenta o padrão de calendário escrito com antecedência, sem repetir assunto recente, seguindo um arco narrativo — diferente da skill `aviso-grupo-whatsapp` (que é reativa, dispara quando sai conteúdo novo).
---

# Calendário de Aquecimento de Comunidade

Parte do **Kelly Model**. Uma comunidade (grupo, canal, lista) que só recebe
oferta esvazia rápido. Mas "mandar conteúdo de valor de vez em quando"
sem nenhum sistema também não sustenta — ou alguém esquece de escrever,
ou a mesma ideia se repete sem perceber, ou o tom varia dependendo de
quem escreveu naquele dia. Este padrão resolve isso com um calendário
fechado de antemão, não gerado na hora do envio.

Esta skill é **proativa** (um lote de mensagens escrito com antecedência
pra sustentar o relacionamento) — diferente da skill `aviso-grupo-
whatsapp`, que é **reativa** (dispara só quando sai conteúdo novo pra
avisar). Operações maduras costumam ter as duas rodando em paralelo,
nunca concorrendo pelo mesmo horário de envio.

## O padrão: lote semanal + dedupe por repetição + arco narrativo

1. **Escreva o lote inteiro de uma vez, com antecedência** (ex.: toda
   sexta, escreva as mensagens da semana seguinte) — nunca gere a
   mensagem do dia na hora de enviar. Isso dá espaço pra revisar o lote
   inteiro antes de qualquer coisa ir ao ar, e separa "escrever" de
   "agendar/disparar" como duas etapas independentes.
2. **Dedupe por repetição real**: antes de aceitar o lote como pronto,
   compare contra as últimas N mensagens já enviadas (guarde esse
   histórico) — se o assunto central já apareceu recentemente, descarte
   e escreva outro. Comparação de assunto de fundo, não só de título
   literal: duas mensagens podem ter título diferente e ainda ser a
   mesma ideia reciclada.
3. **Arco narrativo opcional, mas poderoso**: em vez de mensagens
   soltas e desconexas, amarre a semana (ou um ciclo maior) numa
   estrutura narrativa simples — a Jornada do Herói é uma referência
   clássica e testada (mundo comum → chamado → mentor → travessia →
   provações → retorno), mas qualquer arco com início, meio e fim
   reconhecível funciona. A comunidade sente que está acompanhando algo,
   não recebendo post avulso.
4. **Zero oferta/preço dentro deste canal**: a mensagem de aquecimento
   nunca cita produto, preço ou link de compra — isso é o que a
   diferencia de uma campanha de vendas e é o que sustenta a confiança
   de longo prazo. Oferta vai em outro canal/momento, nunca misturada
   aqui.

## Lição real: o "pulou um ciclo sem ninguém notar" é o risco mais comum

Um gerador semanal que depende de uma rotina agendada pode simplesmente
não rodar num dia (falha de infraestrutura, mudança de configuração que
ninguém testou) — e, sem um aquecimento naquele ciclo, ninguém recebe
alerta nenhum, porque "não enviou nada" não parece um erro óbvio.
Construa uma checagem separada que confirma, todo dia, que o calendário
da semana corrente já existe — se não existir, ela precisa alertar (e,
se for seguro, tentar reconstruir aquele ciclo sozinha uma vez) em vez
de ficar em silêncio.

## Lição real: data literal é uma armadilha

Se o seu gerador calcula "a próxima sexta" ou "daqui a 3 dias" a partir
de um offset de dias fixo em vez de perguntar o dia da semana real,
alguma virada de mês ou ano vai produzir a data errada mais cedo ou mais
tarde. Sempre calcule a data-alvo a partir do dia da semana desejado, não
de uma contagem de dias cega.

## Como adaptar ao seu projeto

- O "último N" do dedupe de repetição deve cobrir pelo menos 1 ciclo
  completo do seu arco narrativo (se o arco tem 8 semanas, compare
  contra pelo menos as últimas 8 semanas, não só o mês anterior).
- Se você tiver mais de uma comunidade com perfis diferentes (ex.: grupo
  de leads x grupo de clientes pagantes), trate cada uma com seu próprio
  calendário e seu próprio histórico de dedupe — nunca um controle
  compartilhado entre públicos diferentes.
