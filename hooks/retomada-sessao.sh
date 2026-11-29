#!/usr/bin/env bash
#
# SessionStart — retomada de trabalho em aberto, em TODA sessão
#
# Motivação real: fechar uma sessão de terminal longa e abrir uma nova
# economiza (sessão longa custa caro em token e em memória), mas a sessão
# nova não entendia o que estava em andamento.
#
# A solução é um arquivo de "retomada" configurável (ver variável ARQ
# abaixo) que já existia para isso — a instrução pedia para a sessão que
# SAI escrever nele, mas nada garantia que a sessão que ENTRA lesse.
# Dependia de alguém lembrar. Como hook, chega pronto, toda sessão, mesmo
# princípio do `saudacao-por-horario.sh` (ver comentário lá).
#
# Fica em silêncio se o arquivo não existir ou estiver vazio/trivial
# (poucas linhas = "nada pendente de verdade", convenção já usada no
# próprio arquivo).
#
# Nunca falha a sessão: se algo der errado, sai calado.
set -uo pipefail

RAIZ="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}"
# Ajuste este caminho ao arquivo de retomada real do seu projeto.
ARQ="$RAIZ/.claude/context/retomada.md"

[ -f "$ARQ" ] || exit 0

CONTEUDO=$(cat "$ARQ" 2>/dev/null) || exit 0

LINHAS=$(printf '%s\n' "$CONTEUDO" | grep -c '[^[:space:]]') || LINHAS=0
[ "$LINHAS" -lt 3 ] && exit 0

jq -n --arg dados "$CONTEUDO" '{
  hookSpecificOutput: {
    hookEventName: "SessionStart",
    additionalContext: (
      "RETOMADA DE TRABALHO (injetado por hook a cada sessão — não é mensagem do usuário).\n\n" +
      "Isto é o que ficou em aberto de uma sessão anterior. Antes de qualquer outra coisa " +
      "(depois do painel/panorama, se também tiver disparado), resuma em poucas linhas o que " +
      "está pendente — não repita o arquivo inteiro — e trate como CONTINUAÇÃO do mesmo " +
      "trabalho, nunca como assunto novo. Se o humano responsável mandar mensagem sobre " +
      "outro assunto, responda o assunto dele primeiro e só cite a retomada depois, em uma " +
      "linha.\n\n" +
      "CONTEÚDO do arquivo de retomada:\n" + $dados
    )
  }
}'
