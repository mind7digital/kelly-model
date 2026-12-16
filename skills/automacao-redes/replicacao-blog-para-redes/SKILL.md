---
name: replicacao-blog-para-redes
description: Use quando o pedido for "toda vez que sair um artigo novo no blog, publicar automaticamente nas redes sociais". Documenta o padrão de detecção de conteúdo novo + geração de copy + envio pra fila de publicação (ver skill `fila-publicacao-redes`) — não entrega código pronto.
---

# Replicação de Artigo de Blog para Redes Sociais

Parte do **Kelly Model**. Um blog/portal que publica todo dia é uma fonte
constante de conteúdo pra rede social — mas só se alguém lembrar de
replicar. Em operação real, esse "lembrar" é o primeiro elo que quebra:
o artigo sai, ninguém teve tempo de fazer o post, e a semana passa sem
nenhuma replicação.

## O padrão: detector + gerador de copy + fila

1. **Detector de conteúdo novo** (rotina agendada, 1-2x ao dia é
   suficiente pra blog): consulta a API do seu CMS (WordPress expõe isso
   nativamente em `/wp-json/wp/v2/posts`, a maioria das plataformas tem
   equivalente) ou um feed RSS, filtra pelos últimos N dias, e compara
   com o que já foi replicado (uma tabela/planilha de controle, chave =
   URL ou ID do artigo — nunca reprocesse o mesmo artigo duas vezes).
2. **Gerador de copy**: a partir do título + resumo do artigo, gera 1
   texto curto pronto pra rede social — nunca copia o artigo inteiro,
   nunca é só o título. O texto deve fazer sentido sozinho pra quem nunca
   vai clicar no link. Se você tem um agente de produção de conteúdo (ver
   agente `producao-conteudo` do Kelly Model), delegue a escrita a ele
   com o título+resumo real como contexto — nunca um template fixo
   idêntico pra todo artigo, isso cansa a audiência rápido.
3. **Envio pra fila de publicação**: o resultado (copy + link + imagem de
   capa do artigo, se houver) vira 1 linha na fila descrita na skill
   `fila-publicacao-redes` — este padrão não publica sozinho, ele
   alimenta quem publica.

```
[CMS/blog publica artigo] --> [detector, 1-2x/dia]
                                   |
                        artigo novo? (dedupe por URL/ID)
                                   |
                        [gerador de copy, a partir do título+resumo real]
                                   |
                        entra na FILA (skill fila-publicacao-redes)
```

## Lição real: nunca vazar conteúdo interno pro texto público

Se o seu processo de geração de copy usa algum "briefing" ou instrução
interna (ex.: "escreva no tom X, evite a palavra Y") como parte do
mesmo prompt que gera o texto final, sanitize antes de publicar — um
vazamento desse tipo (instrução de produção aparecendo dentro do post
público) é um dos erros mais embaraçosos e mais fáceis de acontecer
nesse tipo de automação. Trate o "como escrever" e o "o que vai pro
público" como duas saídas separadas, nunca a mesma string.

## Lição real: cobertura também significa notar quando PAROU

Um detector que só olha "saiu artigo novo?" não percebe quando o próprio
blog para de publicar por dias (falha upstream, problema de automação do
lado do conteúdo). Tenha também uma checagem de cobertura separada: "o
blog deveria ter publicado algo hoje e não publicou" — isso é um
problema diferente do "publicou mas não replicou", e merece um alerta
diferente.

## Como adaptar ao seu projeto

- Se você publica em mais de um portal/blog, trate cada um como uma
  fonte independente com seu próprio dedupe — nunca um controle
  compartilhado entre fontes diferentes.
- Ferramentas de agendamento multi-rede de terceiros (existem várias
  opções no mercado, inclusive self-hosted) podem substituir a chamada
  direta às APIs de cada rede na etapa de publicação — o padrão de
  detectar + gerar copy continua o mesmo por cima de qualquer uma delas.
- Se o blog já tem replicação nativa pra alguma rede (plugins que
  publicam direto no Facebook, por exemplo), confirme que ela está
  funcionando de verdade antes de construir uma camada nova por cima —
  token/credencial de integração nativa expira e falha em silêncio com
  frequência maior do que parece.
