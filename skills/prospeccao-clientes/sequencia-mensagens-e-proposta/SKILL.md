---
name: sequencia-mensagens-e-proposta
description: Use quando o pedido for "automatizar o envio de mensagens de prospecção sem gente respondendo uma a uma" ou "montar uma proposta personalizada pra cada lead, com registro". Documenta a infraestrutura mínima real pra disparo automático por WhatsApp, o padrão de sequência com freio de segurança, e o molde de proposta personalizada registrada.
---

# Sequência de Mensagens com Freio de Segurança + Proposta Personalizada

Parte do **Kelly Model**. Duas coisas separadas, na ordem em que
acontecem: primeiro a sequência de contato automática (manda a mensagem
certa, no momento certo, sem gente clicando "enviar" uma a uma); depois,
quando o lead topa, a proposta individual — nunca um modelo genérico
copiado e colado.

## O que você precisa ter, de verdade, antes de automatizar

Envio automático em volume por WhatsApp exige 4 peças reais — sem
qualquer uma delas, ou o envio não sai, ou sai sem controle:

1. **Um gateway de WhatsApp** — algo que converse com a API do WhatsApp
   em seu nome. Pode ser a API oficial do WhatsApp Business (paga por
   conversa, mais burocracia de aprovação) ou um gateway self-hosted
   (ex.: Evolution API, open source) rodando em cima de um número real —
   essa é a peça que de fato "aperta o botão de enviar".
2. **Um servidor pra hospedar esse gateway** — um self-hosted precisa
   rodar em algum lugar o tempo todo (uma VPS própria é suficiente; não
   precisa de infraestrutura grande pra um volume moderado). A API
   oficial dispensa isso, mas custa por mensagem.
3. **Uma ferramenta de automação ou script** que decide QUANDO e PRA QUEM
   mandar — pode ser uma ferramenta de workflow visual (ex.: n8n) ou um
   script programado, rodando em intervalo (a cada alguns minutos), nunca
   disparando tudo de uma vez.
4. **Um lugar pra guardar o estado de cada lead** — banco de dados ou
   mesmo uma planilha: em que etapa cada um está, se já recebeu a mensagem
   1, se respondeu, se pediu pra sair. Sem isso, não tem como saber quem
   já foi contatado e quem não foi — e o risco de mandar a mesma mensagem
   2 vezes, ou de insistir com quem já pediu pra parar, é real.

Nenhuma dessas 4 peças substitui as outras — faltando uma, o disparo não
é confiável.

## O padrão de sequência: poucos toques, sempre com saída fácil

```
Toque 1 (abertura)
   |
   responde? -> segue a conversa
   |
   silêncio alguns dias -> Toque 2 (lembrete, 1x só)
   |
   responde "sair"/"não" em qualquer ponto -> PARA, marca como não-contatar,
   nunca mais recebe mensagem desse fluxo
```

**Lições reais, na ordem em que custam mais caro se ignoradas**:

- **Teto diário fixo.** Nunca mande tudo que está pronto de uma vez —
  defina um número máximo de contatos novos por dia e espalhe os envios
  (intervalo de alguns minutos entre um e outro). Volume alto e
  concentrado é o padrão que gateways/plataformas de mensagem associam a
  automação indevida.
- **Freio automático por recusa.** Conte quantas recusas/pedidos de saída
  aconteceram no dia. Passado um número pequeno (poucas unidades), pare o
  disparo automaticamente e aguarde revisão humana antes de continuar —
  isso pega cedo um problema de segmentação ou de texto que, sem freio,
  só seria percebido depois de incomodar muita gente.
- **Confirme a conexão do gateway imediatamente antes de cada envio**, não
  só uma vez no início do dia — a conexão de um gateway self-hosted pode
  cair no meio do lote, e enviar (ou tentar enviar) com a conexão caída é
  pior do que simplesmente pular aquele envio e tentar de novo depois.
- **1 lembrete, nunca uma insistência repetida** pela mesma pergunta —
  depois de 1 toque de lembrete sem resposta, o lead segue pro próximo
  estágio (ou é encerrado), nunca recebe o mesmo lembrete de novo.

## Proposta personalizada: nunca um modelo genérico reaproveitado

Depois que o lead topa avançar, a proposta final precisa citar, de
forma visível, pelo menos:

- O nome real do negócio (nunca um placeholder esquecido).
- A dor/gargalo real identificado na conversa (se a pesquisa de dor —
  ver a skill de pesquisa de leads — não achou nada específico, a
  proposta é honesta sobre isso, em vez de inventar um problema).
- O que muda de verdade pra aquele negócio especificamente (nunca uma
  lista de recursos genérica que serviria pra qualquer um).

**Registro obrigatório**: cada proposta enviada vira 1 linha num banco
ou planilha — negócio, data, dor identificada, o que foi oferecido,
status (enviada / aceita / recusada). Sem esse registro, não dá pra
medir taxa de conversão real nem aprender o que funciona — cada
prospecção vira um evento isolado, sem memória.

## Por que isso importa

A combinação "poucos toques automáticos + freio de segurança + proposta
que cita o problema real" é o que separa prospecção que converte de spam
que gasta a credibilidade do número rápido demais pra valer a pena.
