---
name: aviso-grupo-whatsapp
description: Use quando o pedido for "avisar automaticamente um grupo de WhatsApp quando sair conteúdo novo" (artigo, episódio, lançamento). Documenta o padrão de disparo agendado e a cadência que não cansa o grupo — não entrega código pronto, depende do seu gateway de WhatsApp.
---

# Aviso Automático em Grupo de WhatsApp

Parte do **Kelly Model**. Grupo de WhatsApp é um canal de distribuição com
taxa de abertura muito mais alta que e-mail ou até notificação de rede
social — mas é também o canal mais fácil de incomodar a ponto de alguém
sair do grupo, se o volume ou o tom errar a mão.

## O padrão: fila de disparos + motor agendado + cadência deliberada

1. **Fila de disparos**: cada linha é 1 mensagem (texto, enquete, imagem
   ou vídeo) com grupo de destino e horário de envio — mesmo espírito da
   fila da skill `fila-publicacao-redes`, adaptado pra grupo em vez de
   rede social.
2. **Motor de envio** (rotina a cada 1-5 minutos): pega a mensagem mais
   antiga com horário vencido, envia pelo gateway de WhatsApp que você
   usa (existem opções self-hosted e também a API oficial da Meta para
   WhatsApp Business — a escolha depende do seu volume e orçamento) e
   grava o ID real da mensagem enviada.
3. **Vigia de entrega real**: confirma, consultando o próprio histórico
   do gateway, que a mensagem foi de fato entregue — mesma lógica da
   skill `fila-publicacao-redes`: o registro no seu banco dizer "enviado"
   não é prova de que saiu.

## Lição real: horário importa mais nesse canal que em qualquer outro

Grupo de WhatsApp é lido em tempo real, geralmente no celular, geralmente
fora do horário de trabalho formal. Mensagem automática fora de um
horário comercial razoável (early morning, altas horas) é a reclamação
mais comum e mais fácil de evitar — trave o motor de envio numa janela
de horário fixa (ex.: 8h-20h) e, se o gatilho acontecer fora dela, segure
a mensagem pra próxima janela em vez de mandar na hora.

## Lição real: conteúdo de valor sem oferta embutida sustenta o grupo vivo

Um grupo que só recebe oferta/venda esvazia rápido. O padrão que sustenta
engajamento de longo prazo é separar duas esteiras: uma de aviso
pontual (link do conteúdo novo, sem enrolação) e outra de aquecimento
programado com antecedência — um lote de mensagens de valor real,
escritas pra não repetir assunto recente, agendadas com dias de
antecedência (não geradas e enviadas na hora), nunca citando preço ou
oferta na mesma mensagem. Trate as duas como rotinas separadas, mesmo
que usem o mesmo motor de envio por baixo.

## Lição real: nunca mande o mesmo link gêmeo duas vezes no mesmo dia

Se você tem mais de uma fonte de conteúdo (um blog, um podcast, uma
aula), cada fonte deve verificar se outra rotina já mandou alguma coisa
pro mesmo grupo numa janela próxima antes de agendar a sua — sem essa
checagem cruzada, é fácil o grupo receber 2-3 avisos em sequência rápida
sem querer, cada automação cega pra existência da outra.

## Como adaptar ao seu projeto

- Se o seu gateway de WhatsApp tiver limite de envio por minuto/hora
  (a maioria tem, pra evitar bloqueio por suspeita de spam), respeite
  esse limite dentro do próprio motor — não dependa de lembrar na hora
  de configurar isso.
- Trate "o número/instância caiu" como um estado de saúde separado do
  conteúdo da fila — um circuit-breaker que pausa os disparos
  automaticamente quando a conexão do WhatsApp está instável evita
  mandar uma rajada de mensagens atrasadas assim que ela volta.
