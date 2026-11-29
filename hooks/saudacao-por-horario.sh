#!/usr/bin/env bash
#
# SessionStart — data e hora, em TODA sessão
#
# Por que é hook e não instrução num arquivo de contexto: um modelo de
# linguagem pode saber a data certa e ainda assim errar o dia da semana,
# porque derivou de cabeça em vez de olhar (caso real já observado: um
# agente escreveu "amanhã é quinta" numa segunda-feira, sabendo a data
# certa). Instrução depende de lembrar na hora; hook chega pronto, sempre.
#
# Roda em TODA sessão, não uma vez por dia — uma sessão aberta às 20h
# precisa da hora tanto quanto uma aberta às 8h, e pontes de mensageria
# (ex. um bot de Telegram) costumam abrir sessão nova a cada mensagem.
#
# Nunca falha a sessão: se algo der errado, sai calado.
set -uo pipefail

DIAS=(domingo segunda-feira terça-feira quarta-feira quinta-feira sexta-feira sábado)
MESES=("" janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro)

hoje=$(date +%F)          || exit 0
dsem=$(date +%w)          || exit 0
dia=$(date +%-d)          || exit 0
mes=$(date +%-m)          || exit 0
ano=$(date +%Y)           || exit 0
hora=$(date +%H:%M)       || exit 0
fuso=$(date +%Z)          || exit 0

echo "DATA E HORA (injetado por hook a cada sessão — não é mensagem do usuário)."
echo
echo "Agora: ${DIAS[$dsem]}, ${dia} de ${MESES[$mes]} de ${ano}, ${hora} (${fuso})."
echo
echo "Próximos dias, para não errar dia da semana ao falar de prazo:"
for i in 1 2 3 4 5; do
  d=$(date -d "+$i day" +%w) || break
  printf "  %s — %s\n" "$(date -d "+$i day" '+%d/%m')" "${DIAS[$d]}"
done
echo
echo "Regras ao usar isto: cumprimente conforme a hora (bom dia / boa tarde /"
echo "boa noite). Ao falar de prazo, use o dia da semana E a data — 'sexta 14/08',"
echo "não só 'sexta'. Nunca derive dia da semana de cabeça: está na lista acima."

exit 0
