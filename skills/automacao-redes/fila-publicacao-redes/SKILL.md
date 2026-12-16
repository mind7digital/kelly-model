---
name: fila-publicacao-redes
description: Use quando o pedido for "publicar automaticamente em várias redes sociais" (Facebook, Instagram, e por extensão qualquer rede com API de publicação). Documenta o padrão de fila central + motor publicador + vigia de confirmação real — não entrega código pronto, porque ele depende das suas credenciais e do seu banco.
---

# Fila de Publicação em Redes Sociais

Parte do **Kelly Model**. O problema que isto resolve: toda vez que uma peça
de conteúdo precisa ir ao ar, alguém abre o Instagram, abre o Facebook,
cola a imagem, escreve a legenda, agenda o horário — pra cada rede, pra
cada peça. Isso não escala, e é o primeiro gargalo que trava uma fábrica de
conteúdo (ver skill `producao-ebook` e o conceito geral do Kelly Model para
o resto da esteira).

## O padrão: fila central, motor burro, vigia desconfiado

Três peças, cada uma com uma responsabilidade só:

1. **Fila** (uma tabela no seu banco, ou uma planilha — o que você já tem):
   cada linha é 1 peça pronta pra publicar, com no mínimo: tipo (post,
   story, Reel/vídeo, carrossel), rede(s) de destino, arquivo(s) de mídia,
   texto final, horário desejado, status (`pendente`/`publicado`/`erro`).
   Quem escreve nessa fila nunca é o motor que publica — pode ser um
   agente de produção de conteúdo, um formulário, uma planilha editada à
   mão. A separação importa: você pode trocar quem alimenta a fila sem
   mexer em quem publica.
2. **Motor publicador** (rotina agendada, roda a cada 1-5 minutos): pega a
   linha mais antiga com status `pendente` e horário já vencido,
   **reivindica a linha atomicamente** (um só `UPDATE ... WHERE status =
   'pendente'` que já marca como `processando` na mesma transação — evita
   duas execuções concorrentes publicarem a mesma peça duas vezes se o
   motor rodar em mais de um processo), chama a API de cada rede de
   destino, grava o ID real que a rede devolveu.
3. **Vigia de confirmação real** (rotina separada, mais espaçada — a cada
   15-30 minutos): para toda peça marcada `publicado`, confere de volta
   **na própria API da rede** que o post existe de verdade. Nunca confia
   só no "o banco diz que publicou" — ver a seção de lição abaixo.

```
[quem produz conteúdo] --> FILA (status=pendente)
                              |
                    [motor publicador, 1-5min]
                              |
                    chama API de cada rede, grava post_id
                              |
                    status=publicado (ou erro)
                              |
                    [vigia de confirmação, 15-30min]
                              |
                    confere post_id na API de verdade
                    (post fantasma/travado -> alerta, nunca republica sozinho)
```

## Lição real: "o banco diz publicado" não é prova

Numa operação real, uma falha de rede no meio da chamada pode fazer o
motor gravar "publicado" sem o post realmente ter saído (ou vice-versa:
saiu, mas a resposta da API chegou com erro por timeout, e o motor marca
como falha e tenta de novo — duplicando o post). **A única fonte de
verdade sobre se algo foi publicado é a própria rede**, consultada de
volta. Construa o vigia desde o primeiro dia, não como melhoria futura —
é o que separa "parece que está funcionando" de "está funcionando de
verdade".

## Lição real: nem toda rede publica igual

Vídeo tem processamento assíncrono em quase toda plataforma — você
manda o arquivo, a rede devolve "recebido", e o post só fica pronto
minutos depois. Se seu motor tenta confirmar na mesma chamada, vai
falhar incorretamente. Separe "enviei a mídia" de "a mídia terminou de
processar" de "o post está no ar" como 3 estados distintos quando a rede
em questão funcionar assim (a documentação oficial de cada plataforma
diz se o processamento é síncrono ou assíncrono).

## Lição real: conteúdo gerado por IA pode exigir rótulo

Se qualquer peça da sua fila for gerada ou editada por IA generativa,
confira a política de disclosure da rede de destino antes de publicar —
várias já têm uma exigência explícita de marcação ("conteúdo feito com
IA") no momento da criação do post, não algo que dá pra adicionar depois
de publicado. Vale a pena um campo booleano na própria fila
(`gerado_por_ia`) que o motor usa pra decidir se manda esse parâmetro.

## Como adaptar ao seu projeto

- A fila pode ser uma tabela Postgres, uma planilha do Google Sheets, ou
  até um board de kanban — o que importa é ter 1 lugar único de onde o
  motor sempre lê, e um campo de status que sirva de trava de
  concorrência.
- O motor publicador deve ser **burro de propósito**: ele não decide o
  que publicar, não reescreve texto, não escolhe imagem — só executa o
  que a fila já definiu. Toda decisão de conteúdo acontece antes de
  entrar na fila.
- Comece com 1 rede só, confirme o ciclo completo (fila → motor → vigia)
  funcionando de ponta a ponta, só depois estenda pra mais redes. O
  padrão de reivindicação atômica e confirmação real já paga o
  investimento nessa primeira rede.
