# Exemplo fictício completo — ponta a ponta

Este exemplo é **inteiramente fictício**: empresa, nomes, números e
produtos não existem. Ele serve para mostrar, numa narrativa única, como
o padrão descrito em `docs/arquitetura-multiagente.md` funciona na
prática: um agente coordenador recebe uma tarefa, delega aos
especialistas certos, e uma das 3 travas (dinheiro, mensagem externa,
deploy) é respeitada no fim.

## O cenário

**Empresa fictícia:** Horta Urbana Kit, que vende kits de horta vertical
para apartamento. **Dona do negócio:** Fernanda (personagem fictícia).
Ela tem um ecossistema de agentes de IA montado nos mesmos moldes do
Kelly Model: um agente coordenador ("Nina") e subagentes especializados
(atendimento, produção de conteúdo, pesquisa, estratégia, design, social
media, financeiro, tráfego pago, automação/infra, desenvolvimento).

## Mensagem da Fernanda para a Nina (agente coordenador)

> "Nina, quero testar um anúncio no Instagram pro kit de ervas
> aromáticas. Nunca fizemos tráfego pago. Vê o que precisa."

## Passo 1 — Nina reconhece: é tarefa bem definida, mas atravessa várias frentes

A Nina não escreve o anúncio nem estrutura a campanha sozinha — ela
reconhece que isso é um **projeto**, não um ajuste pontual, e que
envolve pelo menos quatro frentes especializadas antes de qualquer
gasto. Pela regra de delegação do projeto, ela delega cada parte à
frente certa, em sequência:

1. **Pesquisa** (agente de pesquisa): "Levante 3 referências de anúncio
   de produto físico de nicho de jardinagem/casa, com o que parece
   funcionar em gancho e oferta. Cite as fontes."
2. **Estratégia** (agente de estratégia): a partir do que a pesquisa
   trouxe e do catálogo real de produtos da Horta Urbana Kit, propor
   público-alvo, ângulo da oferta e meta de CPA (custo por venda)
   aceitável.
3. **Produção de conteúdo + Design** (agentes de produção de conteúdo e
   de design): a partir da estratégia, escrever a copy do anúncio e
   especificar o criativo (imagem ou prompt de geração de imagem sem
   texto embutido).
4. **Tráfego pago** (agente de tráfego pago): estruturar a campanha no
   Gerenciador de Anúncios (objetivo, conjunto, público, orçamento por
   dia) — **mas sem ativar**.

## Passo 2 — cada subagente entrega, Nina consolida

- A **pesquisa** devolve 3 referências reais, com link e o padrão comum
  entre elas (ex.: "os 3 mostram a planta já crescida em 10 dias, não o
  kit fechado na caixa").
- A **estratégia** propõe: público mulheres 28-45 interessadas em casa/
  decoração, ângulo "ervas frescas sem sair de casa", CPA alvo de R$ 40
  por venda, orçamento de teste de R$ 30/dia por 5 dias.
- A **produção de conteúdo** escreve 2 variações de copy curta, sem
  promessa exagerada, com CTA claro.
- O **design** especifica o criativo: foto do kit com a erva já crescida,
  paleta verde/terracota da marca, espaço reservado para o texto (que
  entra por montagem, nunca gerado dentro da imagem).
- O **tráfego pago** monta a campanha completa no Gerenciador de
  Anúncios — campanha, conjunto, anúncio, orçamento de R$ 30/dia — e a
  deixa **pausada**, porque gasto é uma das 3 travas e ele não decide
  isso sozinho.

## Passo 3 — a trava: Nina apresenta, Fernanda decide

A Nina não ativa a campanha. Ela volta para a Fernanda com um resumo
curto:

> **Pronto pra revisar:** campanha de teste "Ervas Aromáticas — Instagram",
> público mulheres 28-45 interessadas em casa/decoração, orçamento R$ 30/dia
> por 5 dias (teto R$ 150 no total), CPA alvo R$ 40. Copy e criativo
> anexos. **Falta sua aprovação explícita para ativar — nenhum real foi
> gasto ainda.**
>
> Decisão: aprovar como está, pedir ajuste em algo específico, ou pausar
> o projeto por agora?

Só depois que a Fernanda responder algo como "Aprovado, pode ativar" é
que o agente de tráfego pago (ou o agente de automação/infra, se a
ativação precisar de uma chamada de API) liga a campanha de verdade.

## O que este exemplo mostra

- **Delegação em cadeia**, cada subagente fazendo só a sua parte, com o
  coordenador consolidando — nunca um único agente tentando fazer tudo.
- **A trava de dinheiro respeitada até o fim**: a campanha foi inteira e
  corretamente estruturada por um agente especializado, mas ficou
  pausada até uma aprovação humana explícita e específica (não um "pode
  seguir" genérico de uma conversa anterior).
- **Transparência sobre o que falta decidir**: a Nina nunca escondeu a
  pergunta dentro de um parecer longo — ela isolou a decisão pendente
  (ativar ou não) do resto da explicação.
