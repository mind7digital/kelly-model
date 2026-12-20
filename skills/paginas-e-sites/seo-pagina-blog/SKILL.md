---
name: seo-pagina-blog
description: Use esta skill para melhorar a chance de uma página ou artigo de blog aparecer em buscadores como o Google — título, descrição, estrutura do texto, palavras-chave e outros ajustes técnicos simples de SEO. Para SEO de vídeo do YouTube, use a skill yt-seo, que é específica para isso.
---

# SEO de página e blog

Parte do **Kelly Model**. SEO (Search Engine Optimization) é o conjunto
de boas práticas que ajuda um buscador como o Google a entender do que
trata uma página, para decidir se e onde ela aparece numa busca. Isso é
DIFERENTE da skill `yt-seo`, que cuida especificamente de vídeo no
YouTube (título, descrição do vídeo, tags) — esta skill aqui é para
página e blog.

## Objetivo

Ajudar a organizar uma página ou artigo seguindo boas práticas de SEO
conhecidas, sem prometer nenhum resultado de posição ou tráfego.

## Quando usar / quando NÃO usar

**Use quando** você tem uma página ou artigo de blog pronto (ou quase) e
quer revisar se o título, a descrição, os títulos internos e a estrutura
estão organizados de um jeito que ajuda buscadores a entender o conteúdo.

**NÃO use quando**:
- É um vídeo do YouTube — use `yt-seo`.
- Você quer saber especificamente como aparecer em resposta de IA
  (ChatGPT, Gemini, etc.) — isso é a skill `geo`, é uma prática
  diferente.
- Você está pedindo para "garantir" que vai aparecer em primeiro lugar no
  Google — isso ninguém garante, nem o próprio Google.

## O que você precisa ter em mãos antes (entradas)

- O texto da página ou artigo (ou o rascunho dele).
- O assunto principal em 1 frase (sobre o que é essa página/artigo).
- Se já souber, 2-3 termos que você imagina que as pessoas digitariam no
  Google para chegar nesse conteúdo.

## Passo a passo — o que pedir ao Claude

1. Mande o texto da página/artigo e diga que quer uma revisão de SEO.
2. Peça para o Claude sugerir: um título (até ~60 caracteres) e uma
   descrição curta (até ~155 caracteres) que resumam bem o conteúdo.
3. Peça para conferir se o texto tem uma estrutura clara (um título
   principal, subtítulos organizando as seções, parágrafos curtos).
4. Peça para apontar se algum termo importante do assunto está ausente do
   texto, sem forçar um termo onde não faz sentido natural.
5. Revise as sugestões — elas são propostas, não mudanças automáticas no
   texto final.
6. Só depois disso, se a página/artigo já estiver no ar, peça a
   aplicação real dos ajustes (isso entra na skill `revisao-publicacao`
   se envolver publicar algo).

## Saída esperada

Uma lista de sugestões concretas de título, descrição e estrutura, mais
os termos que fazem sentido reforçar — para você revisar e aplicar (ou
pedir para aplicar) no texto final.

## Checklist de conferência antes de considerar pronto

- [ ] O título e a descrição sugeridos realmente descrevem o conteúdo
      (nunca um título que promete algo que o texto não entrega)
- [ ] Os termos sugeridos aparecem de forma natural no texto, sem parecer
      forçado ou repetitivo
- [ ] O texto final passou pela revisão textual (skill
      `revisao-textual`) antes de publicar
- [ ] Nenhuma promessa de resultado foi feita a você nem por você

## Limites e cuidados

- Nunca cole senha, token, chave de API, dado bancário ou qualquer
  segredo no chat ou em arquivo do repositório.
- Peça confirmação humana explícita antes de qualquer ação externa ou
  irreversível: publicar de verdade, comprar domínio/plano, alterar DNS,
  criar e-mail, enviar qualquer coisa a lead/cliente.
- Esta skill não promete resultado. **SEO é prática recomendada, não
  garantia** — não existe promessa de ranking (posição no Google), de
  tráfego (quantidade de visitas) ou de qualquer resultado de busca.
  Buscadores mudam as regras deles com frequência e fora do nosso
  controle.
