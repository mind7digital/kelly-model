---
name: corte-video-longo-em-clipes
description: Use quando o pedido for "transformar um vídeo/episódio longo em vários cortes curtos para redes sociais, com capa pra cada um". Documenta o padrão de produção (não de publicação — ver categoria `automacao-redes` para isso) de identificar o trecho que sobrevive sozinho e gerar a capa certa.
---

# Corte de Vídeo Longo em Clipes Curtos (com capa)

Parte do **Kelly Model**. Um episódio/vídeo longo (podcast, aula, live) é
uma fonte rica de conteúdo curto — mas cortar errado produz um clipe que
não faz sentido fora do contexto, e uma capa fraca mata o clique antes de
qualquer corte bom ser visto. Esta skill é sobre **produção** (decidir o
quê cortar e gerar a capa); para publicar o resultado nas redes, veja a
categoria `automacao-redes` (em especial `replicacao-sem-api-navegador`
quando a rede de destino não tem API aberta).

## O padrão: achar o trecho que sobrevive sozinho, não resumir

O erro mais comum é tratar o corte como um resumo do episódio inteiro.
Um corte bom é o oposto: **um trecho específico que já tem começo, meio e
fim por conta própria**, sem precisar do resto do episódio pra fazer
sentido. Critérios pra reconhecer esse trecho:

- Abre com uma ideia completa (não "...e aí ele falou que"), nunca no
  meio de um raciocínio.
- Tem uma virada real no meio (uma revelação, um número que surpreende,
  uma contradição do que a pessoa esperava ouvir).
- Fecha numa frase que serve de ponto final, não interrompido.
- Cabe na janela de tempo do formato de destino (15-55s é a faixa que
  funciona bem na maioria das redes de conteúdo curto — confirme o
  limite real da rede específica antes de cortar fora disso).

## O padrão: a capa não é um frame aleatório do corte

A capa (thumbnail) decide se alguém clica antes de decidir se o corte é
bom. Regras que funcionam na prática:

- Rotação de ambiente/cenário: se você tem mais de um cenário/fundo
  disponível pras gravações, **nunca repita o mesmo ambiente em dois
  cortes consecutivos** — isso é o sinal mais rápido pra quem acompanha
  de "ah, é mais um corte igual" e reduz o clique. Mantenha um catálogo
  simples dos ambientes disponíveis e force rodízio entre eles.
- Texto mínimo, legível em tamanho de miniatura — se precisar encolher a
  fonte pra caber, o texto é longo demais.
- A capa deve prometer o gancho do corte, não resumir o conteúdo inteiro
  — é um teaser, não uma legenda.

## Lição real: meça a persistência do padrão, não só o lançamento

Uma regra nova de capa/corte (ex.: a rotação de ambiente acima) pode
funcionar bem nas primeiras aplicações e depois voltar a falhar aos
poucos — alguém esquece, ou o catálogo de ambientes acaba e todo mundo
usa o único que sobrou. Tenha uma checagem periódica que olha os últimos
N cortes publicados e sinaliza quando o padrão se rompe de novo (ex.:
mesmo ambiente 2 vezes seguidas), em vez de confiar que, uma vez
corrigido, o problema nunca mais volta.

## Lição real: geração de imagem por IA pode levar texto embaralhado

Se a capa for gerada (não montada por template fixo com texto por cima),
confira o resultado de verdade antes de publicar — texto gerado dentro
de uma imagem por IA pode sair com letras trocadas ou embaralhadas,
principalmente em palavras menos comuns. Isso só se pega olhando a
imagem renderizada, nunca confiando que "o prompt pedia o texto certo".

## Como adaptar ao seu projeto

- Se seu processo de corte depende de uma pessoa ou ferramenta externa
  pra executar o passo a passo (um editor, uma ferramenta de edição
  guiada por IA), trate isso como uma fila de pedidos com dedupe — o
  mesmo padrão geral descrito em `automacao-redes/fila-publicacao-redes`
  se aplica aqui só que para "corte pronto" em vez de "post publicado".
- Catálogo de ambientes/cenários só faz sentido se você realmente grava
  em mais de um lugar/fundo — com um cenário só, a lição de rotação não
  se aplica, mas vale considerar variar outros elementos (roupa, hora do
  dia, enquadramento).
