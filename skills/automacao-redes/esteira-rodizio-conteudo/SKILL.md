---
name: esteira-rodizio-conteudo
description: Use quando o pedido for "publicar com ritmo fixo nas redes sem depender de alguém aprovar cada peça". Documenta o padrão de rodízio determinístico entre formatos de conteúdo, com a aprovação concentrada antes (no padrão/na régua) em vez de peça por peça.
---

# Esteira com Rodízio de Conteúdo

Parte do **Kelly Model**. Toda esteira de conteúdo bate num mesmo dilema:
aprovar cada peça individualmente trava a cadência (alguém precisa estar
disponível toda vez), mas publicar tudo sem nenhuma aprovação assusta
quem é responsável pela marca. Este padrão resolve isso deslocando a
aprovação: em vez de aprovar a PEÇA, você aprova o PADRÃO — e confia nele
pra rodar sozinho depois.

## O padrão: janelas fixas + rodízio determinístico + exceção nomeada

1. **Janelas de publicação fixas**: decida de antemão quantas vezes por
   dia e em que horários você publica (ex.: 2x ao dia, horários
   calibrados pelos dados reais de quando sua audiência está mais
   ativa — não um palpite). Cada janela dispara 1 execução da esteira.
2. **Rodízio determinístico entre formatos**: se você tem mais de um tipo
   de conteúdo pronto (ex.: vídeo e imagem/carrossel), decida a PROPORÇÃO
   entre eles de forma explícita (ex.: 60% vídeo, 40% imagem) e aplique
   essa proporção de forma determinística — nunca um sorteio aleatório
   cego, que no longo prazo pode desequilibrar sem ninguém perceber.
   Tenha um **fallback cruzado**: se o formato da vez não tiver nenhuma
   peça pronta na fila, use o outro formato em vez de pular o dia sem
   publicar nada.
3. **Exceção nomeada e documentada**: a decisão "esta esteira publica sem
   esperar aprovação humana de cada peça" precisa ser uma decisão
   explícita, registrada, com escopo travado só a esta esteira — nunca
   uma autonomia genérica que vale pra qualquer coisa. Documente isso no
   mesmo lugar onde você documenta as outras automações do projeto.

## Lição real: meça o período anterior antes de mudar a cadência

Antes de consolidar várias execuções espalhadas ao longo do dia numa
cadência mais simples (ex.: trocar 5 horários por 2 janelas fixas),
registre os números do período anterior (alcance, engajamento,
frequência real de publicação) como linha de base. Sem isso, você não
tem como saber se a mudança de cadência ajudou, atrapalhou, ou não fez
diferença nenhuma — e vai discutir impressão em vez de dado.

## Lição real: "a esteira publica sozinha" não é o mesmo que "ninguém olha"

Esteira sem aprovação por peça ainda precisa de um parecer periódico
(diário ou semanal) que olhe o que foi publicado e sinalize desvio real
— queda de métrica, formato repetindo demais, algo saindo fora do tom da
marca. A ausência de aprovação prévia é compensada por revisão posterior
mais disciplinada, nunca por nenhuma revisão.

## Como adaptar ao seu projeto

- Comece pedindo aprovação peça por peça durante um período de teste
  (2-4 semanas), e só então decida — com dado real desse período — se
  vale a pena conceder a exceção de publicação sem aprovação prévia.
- Se o seu catálogo de fontes de conteúdo crescer (mais pessoas/mais
  automações alimentando a mesma fila), revise a proporção do rodízio
  periodicamente — ela foi calibrada pro volume que existia quando você
  decidiu, não é uma constante pra sempre.
