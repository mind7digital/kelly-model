---
name: replicacao-sem-api-navegador
description: Use quando a rede de destino NÃO tem API aberta de publicação (TikTok é o caso mais comum) ou a ação que você precisa só existe dentro da interface web. Documenta o padrão de fila de pedidos consumida por uma sessão de navegador real, em vez de chamada de API — não entrega código pronto.
---

# Replicação em Rede Sem API Aberta (via navegador real)

Parte do **Kelly Model**. Nem toda rede social (ou toda ação dentro de uma
rede) tem uma API pública de publicação. Quando isso acontece, a
alternativa não é desistir de automatizar — é trocar "chamar uma API" por
"pedir pra uma sessão de navegador real fazer o passo a passo", mantendo
o resto do desenho (fila, dedupe, vigia) idêntico ao das outras skills
desta categoria.

## O padrão: fila de pedidos + sessão de navegador + vigia de resultado

1. **Fila de pedidos**: igual à fila das outras skills de publicação —
   cada linha descreve 1 ação (ex.: "publicar este vídeo nesta rede, com
   esta legenda"), com um campo de status.
2. **Sessão de navegador real, com login já feito**: em vez de um motor
   que chama API, quem consome a fila é uma sessão de agente de IA com
   acesso a um navegador de verdade e à sessão já autenticada daquela
   rede (ex.: Claude com acesso a navegador, ou qualquer ferramenta de
   automação de navegador equivalente). Ela lê o pedido, executa o passo
   a passo manual (abrir a página de upload, anexar o arquivo, colar a
   legenda, publicar/agendar) e registra o resultado de volta — link do
   post, ou o motivo de não ter conseguido.
3. **Vigia de resultado**: como não existe API pra confirmar de volta de
   forma barata, o vigia aqui é mais simples — confere que o pedido saiu
   do status "pendente" dentro de um tempo razoável, e sinaliza se ficou
   parado (sessão não rodou, erro de login, limite de agendamento da
   própria plataforma).

```
[conteúdo pronto] --> FILA de pedidos (status=pendente)
                           |
              [sessão com navegador real e login feito]
                           |
              executa o passo a passo manual de verdade
                           |
              grava resultado (link, ou motivo de falha)
                           |
              [vigia: pedido represado 24-48h+ -> alerta]
```

## Lição real: distinga "falha de verdade" de "limite da própria plataforma"

Toda rede social tem um teto de quantos posts/agendamentos você pode
criar num período — bater nesse teto não é uma falha da sua automação,
é a plataforma recusando por política própria. Se o seu vigia tratar os
dois casos como a mesma coisa, você vai gerar alerta de "está quebrado"
toda vez que simplesmente publicar demais num dia — ensine o vigia a
reconhecer a mensagem de erro específica de limite e tratá-la como
informação, não como pane.

## Lição real: esta sessão não é jetável, ela é compartilhada

Diferente de uma chamada de API (que não deixa estado nenhum pra trás),
uma sessão de navegador real fica logada, com histórico, com cookies —
ela é, na prática, uma extensão de uma pessoa real operando aquela
conta. Isso tem duas consequências: (1) ações feitas por essa sessão
podem contar, pra efeito de detecção de automação da própria
plataforma, como atividade da conta — trocar coisas com frequência
alta (ex. renomear algo várias vezes por semana) é um risco real que
vale medir, não um custo zero só porque "é só automação"; (2) a fila de
pedidos que essa sessão consome nunca deveria ser compartilhável como
está entre pessoas diferentes, porque ela está amarrada ao login
específico de quem autenticou aquele navegador.

## Como adaptar ao seu projeto

- Priorize este padrão só pra onde a API realmente não existe — sempre
  que a plataforma oferecer uma via oficial, ela é mais barata e mais
  confiável que automação de navegador.
- Mantenha o formato do pedido simples e auto-descritivo o bastante pra
  qualquer sessão (mesmo uma nova, sem contexto anterior) conseguir
  executar sem precisar perguntar nada de volta.
- Pedidos represados por muito tempo (a plataforma pode levar horas pra
  processar/aprovar algumas ações) não são necessariamente falha — calibre
  o limiar de alerta do vigia pela latência real observada daquela ação
  específica, não um número genérico copiado de outra rede.
