---
name: geo
description: Use esta skill para ajudar um texto/página a ter mais chance de ser entendido, resumido ou citado por assistentes de IA (ChatGPT, Gemini, visão geral de IA do Google, etc.) — chamado de GEO (Generative Engine Optimization). É um conceito novo, explicado aqui em linguagem simples.
---

# GEO (otimização para resposta de IA)

Parte do **Kelly Model**. GEO quer dizer "Generative Engine Optimization"
— é a versão nova do SEO, mas em vez de pensar em aparecer numa lista de
links do Google, pensa em como escrever um texto de um jeito que ajude
uma IA (tipo ChatGPT, Gemini ou o resumo de IA que já aparece em cima de
algumas buscas do Google) a entender, resumir e, às vezes, citar ou
recomendar aquele conteúdo quando alguém pergunta sobre o assunto.

## Objetivo

Explicar o conceito de GEO em linguagem simples e ajudar a escrever um
texto seguindo boas práticas conhecidas hoje, sempre deixando claro que é
uma área nova e sem garantia nenhuma.

## Quando usar / quando NÃO usar

**Use quando** você quer que um artigo, página ou material escrito tenha
mais chance de ser bem entendido e eventualmente citado por uma IA que
alguém usar para pesquisar sobre o assunto.

**NÃO use quando**:
- Você quer SEO tradicional (posição em lista de busca do Google) — isso
  é a skill `seo-pagina-blog`.
- Você espera garantia de que uma IA específica vai citar ou recomendar
  seu conteúdo — isso não existe, ninguém de fora controla o que uma IA
  decide citar.

## O que você precisa ter em mãos antes (entradas)

- O texto (ou rascunho) que você quer revisar.
- O assunto/pergunta principal que esse texto responde (ex.: "o que é o
  Produto X e pra quem serve").

## Passo a passo — o que pedir ao Claude

1. Mande o texto e diga que quer revisar pensando em GEO.
2. Peça para conferir se o texto responde de forma clara e direta à
   pergunta principal logo no início (sem enrolação antes da resposta).
3. Peça para conferir se existem definições claras (ex.: "o Produto X é
   Y"), frases que resumem bem um ponto (fáceis de citar isoladas), e
   dados/fatos apresentados de forma objetiva (sem depender de contexto
   externo para fazer sentido).
4. Peça para conferir se o texto é honesto e verificável — IA tende a
   evitar citar algo que pareça exagerado, vago ou não comprovável.
5. Revise as sugestões antes de aplicar no texto final.

## Saída esperada

Uma lista de ajustes sugeridos no texto (clareza de resposta, definições
diretas, frases "citáveis") para você revisar e aplicar — nunca o texto
reescrito e publicado sem sua aprovação.

## Checklist de conferência antes de considerar pronto

- [ ] O texto responde de forma clara a pergunta principal, sem enrolar
- [ ] Tem pelo menos 1 definição ou frase objetiva fácil de citar isolada
- [ ] Nenhuma informação exagerada ou não verificável foi incluída só
      para "parecer mais citável"
- [ ] O texto final passou pela revisão textual (skill
      `revisao-textual`) antes de publicar

## Limites e cuidados

- Nunca cole senha, token, chave de API, dado bancário ou qualquer
  segredo no chat ou em arquivo do repositório.
- Peça confirmação humana explícita antes de qualquer ação externa ou
  irreversível: publicar de verdade, comprar domínio/plano, alterar DNS,
  criar e-mail, enviar qualquer coisa a lead/cliente.
- Esta skill não promete resultado. **Não há promessa de citação por
  nenhuma IA** — isso é uma área nova, pouco documentada oficialmente, e
  nenhuma empresa (OpenAI, Google, etc.) garante ou controla de fora se e
  quando uma IA vai citar um conteúdo específico.
