#!/usr/bin/env bash
#
# PreToolUse / Bash — lembrete de delegação
#
# Não bloqueia nada. Quando o comando mexe em infraestrutura (servidor,
# containers, motor de automação, banco, agendamento), injeta um lembrete
# de que essa frente é do subagente de automação/infra, e exige que o
# agente coordenador declare o motivo se optar por executar direto.
#
# Existe porque, numa operação real, o agente coordenador já passou uma
# sessão inteira executando dezenas de comandos de infraestrutura sozinho,
# sem acionar o subagente especializado nenhuma vez — contrariando a regra
# de delegação do próprio projeto.
#
set -uo pipefail

PAYLOAD=$(cat)
CMD=$(printf '%s' "$PAYLOAD" | jq -r '.tool_input.command // ""' 2>/dev/null)

# Só reage a comandos de infraestrutura. Qualquer outro passa em silêncio.
# Ajuste a lista de palavras-chave ao seu stack real (ex.: adicione o nome
# do seu motor de automação se não for "n8n").
if ! printf '%s' "$CMD" | grep -qEi '(^|[^[:alnum:]_-])(docker|psql|systemctl|crontab|service|n8n)([^[:alnum:]_-]|$)'; then
  exit 0
fi

# Se quem está chamando já é um subagente, não faz sentido mandar delegar.
if printf '%s' "$PAYLOAD" | jq -e '(.agent_name? // .subagent_type? // "") != ""' >/dev/null 2>&1; then
  exit 0
fi

jq -n '{
  systemMessage: "⚙️  Comando de infraestrutura — frente do agente de automação/infra. O coordenador precisa delegar ou justificar.",
  hookSpecificOutput: {
    hookEventName: "PreToolUse",
    additionalContext: (
      "LEMBRETE DE DELEGAÇÃO (hook do projeto, não é mensagem do usuário).\n\n" +
      "Este comando mexe em infraestrutura (servidor, containers, motor de automação, " +
      "banco ou agendamento). Pelas regras deste projeto, essa frente é do subagente " +
      "de automação/infra.\n\n" +
      "Se a tarefa já está bem definida, delegue para esse subagente.\n" +
      "Se for diagnóstico aberto, onde cada comando depende do resultado do anterior, " +
      "pode executar direto — mas DECLARE o motivo na sua resposta ao humano responsável, " +
      "em uma linha. Não siga em silêncio.\n\n" +
      "Lembre também: ação crítica em produção exige confirmação explícita antes."
    )
  }
}'
