---
name: producao-ebook
description: Use esta skill sempre que a tarefa envolver criar, revisar ou atualizar um e-book — seja isca digital (captação de leads) ou produto pago do catálogo. Cobre o fluxo completo: pesquisa, escrita, capa, PDF e entrega, com os portões de aprovação do humano responsável.
---

# Produção de e-book — Kelly Model

Fluxo completo para e-book como **isca digital** (captação) e, quando for o
caso, produto pago do catálogo.

## Antes de começar (obrigatório)

1. Confira o catálogo real de materiais existentes antes de propor um
   título novo — atualizar um e-book existente costuma ser mais barato que
   criar um do zero.
2. Leia as skills de funil orgânico e de tom de voz da marca (quando
   existirem no seu projeto) — valem integralmente aqui.
3. Confirme com o humano responsável: **título, público, e se é isca ou
   pago.** Isso muda o CTA e o canal de entrega.

## Pipeline (cada etapa termina antes da seguinte começar)

1. **O humano responsável define** título, tema e papel no funil (isca ×
   pago).
2. **Agente de pesquisa** levanta dados, exemplos e referências que
   sustentam cada capítulo — entrega organizada por capítulo proposto.
3. **Agente de produção de conteúdo escreve** o miolo em markdown, num
   arquivo próprio (fonte da verdade do texto): capa (só título/subtítulo),
   introdução, capítulos, fechamento com CTA.
   - **Isca digital:** CTA final aponta sempre para o topo do funil (ex.:
     grupo/comunidade) — nunca produto direto (doutrina de funil: topo
     aponta para o próximo passo gratuito, não para a venda).
   - **Pago:** CTA conforme a etapa do funil, com preço e link SÓ do
     catálogo oficial — nunca inventados.
   - Proibições da skill de tom de voz valem dobrado em livro: sem
     promessa de resultado fácil, sem falsa urgência, sem estatística
     inventada.
4. **Agente de design especifica a capa**: prompt de geração de imagem SEM
   texto embutido (título entra por montagem, doutrina de identidade
   visual) + zonas de montagem.
5. **O agente coordenador gera o PDF** por script (ex.: `fpdf`/equivalente,
   com fontes reais embutidas). O markdown é sempre a fonte — editou,
   regera o PDF.
6. **O humano responsável aprova o PDF final** (texto + capa) ANTES de
   qualquer distribuição. Sem exceção.
7. **Entrega**: cópia para o canal de distribuição real (ex.: um volume
   público servido por um domínio próprio) — um link de Drive/armazenamento
   de nuvem não serve para entrega automatizada de arquivo grande (acima de
   um certo tamanho, serviços de nuvem costumam devolver página HTML em vez
   do arquivo). O armazenamento de nuvem é o original; o servidor de
   produção serve a cópia.
   Se pago: registrar no catálogo de ofertas.

## Regras que não se negociam

- Nenhum e-book circula sem aprovação explícita do humano responsável no
  PDF final.
- Preço e link só do catálogo oficial; isca não vira oferta disfarçada.
- O markdown é a fonte da verdade — o PDF é derivado, nunca editado à mão.

## Lição real sobre vídeo/link embutido em PDF

Visualizadores embutidos de serviços de nuvem (ex. preview do Google Drive)
não seguem, de forma confiável, um link colocado sobre uma IMAGEM. Todo
vídeo ou link importante em PDF entra em dobro: a imagem clicável
(thumbnail com ícone de play) **e** uma linha de texto clicável logo abaixo
("▶ Assistir: <url>") — o preview costuma respeitar link em texto. PDF
nunca reproduz vídeo embutido de verdade: o clique abre o navegador, e é
esse o comportamento a prometer ao leitor.
