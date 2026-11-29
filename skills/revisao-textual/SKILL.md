---
name: revisao-textual
description: Use esta skill como etapa OBRIGATÓRIA antes de qualquer texto (artigo de blog, post, legenda, copy de WhatsApp, roteiro, e-mail) virar APROVADO ou ser publicado — e também para conferir texto já publicado. Revisão profunda de concordância, regência, ortografia, acentuação e pontuação segundo a norma culta atual do português do Brasil.
---

# Revisão textual — Kelly Model

Adaptado de `revisao-textual-mind7` (ver histórico de origem no manual da
Fase 1 do Kelly Model). Nasceu depois de incidentes reais de erro de língua
publicados ao vivo em pipelines automáticos sem nenhuma etapa de revisão —
por exemplo, uma conjugação verbal que não existe de verdade no idioma
("cabeu" em vez de "coube"/"cabe") e uma capa com texto gerado por IA de
imagem saindo embaralhado ("Resenvolver" em vez de "Desenvolver"). Nenhum
dos dois pipelines tinha qualquer etapa de revisão antes de publicar — isso
não pode se repetir: nenhum texto sai sem revisão profunda antes, e o que
já saiu precisa ser conferido depois.

## Quando usar

1. **Antes de aprovar** — todo texto que vai virar "aprovado" no seu
   calendário editorial, ou virar mensagem num disparo agendado, ou
   qualquer copy que o agente de produção de conteúdo entregar (artigo de
   blog, post, carrossel, roteiro, copy de aquecimento, criativo de
   campanha, e-mail).
2. **Depois de publicado** — checagem periódica (ver seção "Cobertura
   automática" abaixo) relendo o que já está no ar.
3. **Texto embutido em imagem gerada por IA** — a revisão de texto por si
   só não pega isso (é pixel, não string). Ver seção "Texto dentro de
   imagem" — a regra ali é: **isso não deve nem existir na maior parte dos
   casos**, prevenção em vez de revisão a posteriori.

## Checklist de revisão (rodar item por item, não por leitura corrida)

### 1. Concordância verbal
Sujeito e verbo em número/pessoa corretos. Atenção especial a sujeito
composto, sujeito oculto, verbos impessoais (haver, fazer no sentido de
tempo — nunca "houveram problemas", nunca "fazem dois anos").

### 2. Concordância nominal
Substantivo, adjetivo, artigo e pronome concordando em gênero/número.
Atenção a "menos"/"meio" (invariáveis: "menos pessoas", "ela está meio
cansada" — nunca "meia cansada").

### 3. Regência verbal e nominal
Preposição certa para cada verbo/nome ("assistir AO filme" no sentido de
ver, "chegar A/EM algum lugar", "preferir X A Y" — nunca "preferir X DO
QUE Y").

### 4. Conjugação verbal — o erro mais comum em texto gerado por IA
Verbos irregulares nunca regularizados. Antes de aceitar qualquer forma
verbal duvidosa, pergunte: "essa forma existe de verdade nessa conjugação?"
Casos que erram com frequência em texto gerado por IA:
- **caber**: presente *cabe*, passado *coube* (nunca "cabeu").
- **ver**: passado *viu*, nunca "veu".
- **vir**: passado *veio*, nunca "vinhou"/"veiu".
- **pôr**: presente *põe*, passado *pôs*.
- **haver** (impessoal, sentido de existir): sempre singular — "havia
  problemas", nunca "haviam problemas".
Regra geral: **tempo verbal precisa bater com o sentido da frase** —
instrução de ação no momento pede presente ("verifique se cabe"), relato
de algo já ocorrido pede passado ("verificou que coube").

### 5. Ortografia e acordo ortográfico vigente
Grafia atual (Acordo Ortográfico de 1990, em vigor no Brasil desde 2016) —
sem trema, hífen conforme regra atual (ex.: "não vou", "auto-suficiente" →
"autossuficiente"), uso de maiúscula/minúscula padrão.

### 6. Acentuação
Paroxítonas terminadas em ditongo, oxítonas terminadas em a/e/o + s,
proparoxítonas sempre acentuadas — e o oposto: palavra que NÃO deveria ter
acento não pode ganhar um por engano (nem trocar letra por acaso).

### 7. Crase
Combinação de "a" + "a(s)" só quando cabe artigo feminino definido antes do
termo. Erro comum: crase antes de verbo, antes de pronome pessoal, antes de
palavra masculina.

### 8. Pontuação e clareza
Vírgula não separa sujeito de predicado; frases longas demais quebradas;
sentido inequívoco (sem ambiguidade estrutural).

### 9. Coerência com o que a peça promete
Número/dado citado bate com a fonte real (nunca invente estatística); nome
de produto/preço bate com o catálogo oficial; nome de pessoa/marca grafado
certo.

### 10. Anglicismo/palavra que não existe em português — risco maior em prompt bilíngue

Achado real: uma thumbnail saiu com o texto "SUPERVISE SEU AGENTE" —
"supervise" não é palavra em português; o certo era **"supervisione"**
(imperativo de supervisionar). A causa não foi erro de digitação nem
embaralhamento de pixel: o prompt de geração de imagem misturava, de
propósito, instruções em **inglês** para o modelo gerador (conceito,
história visual, composição, prompt negativo) com o texto que **precisa
sair em português** na peça (texto principal, headline, selo). Esse
contraste de idioma no mesmo prompt é terreno fértil para a IA "vazar" uma
palavra do bloco em inglês para o campo que deveria estar em português —
contaminação de contexto, não falta de vocabulário.

**Checagem obrigatória, sempre que o prompt for bilíngue:** para cada campo
que vai virar texto literal na peça (título, headline, chip, selo,
qualquer "texto principal"), confirme palavra por palavra que ela existe de
verdade em português — não é cognato falso do inglês, não é a palavra em
inglês colada sem tradução. Na dúvida sobre uma palavra específica,
pergunte: "essa palavra existe em português com esse sentido, ou é a
versão em inglês disfarçada?" Isso é checagem lexical, diferente da
checagem gramatical dos itens 1-9 acima — uma palavra pode estar com
concordância/acentuação perfeitas e ainda assim não existir no idioma.

## Como aplicar em pipeline automático (sem humano no meio)

Pipeline automático (cron → sessão de IA → agentes de estratégia/pesquisa/
produção de conteúdo → "aprovado") não tem humano para revisar antes de
publicar — a revisão precisa ser uma etapa EXPLÍCITA dentro da própria
cadeia, não uma expectativa implícita de que "o agente de produção escreve
certo". Molde mínimo:

1. O agente de produção de conteúdo entrega o texto.
2. **Etapa de revisão explícita, separada da escrita** — reler o texto
   inteiro rodando o checklist acima item por item, **antes** de qualquer
   gravação que marque o conteúdo como aprovado. Pode ser o próprio agente
   revisando o que acabou de escrever (segunda passada, papel diferente de
   "revisor" explícito no prompt) ou uma chamada separada — o que importa é
   que a instrução seja "revise procurando erro real, linha por linha",
   nunca "confira se está bom".
3. Achou erro → corrige e revisa de novo antes de aprovar. Nunca publica
   sabendo que tem erro, mesmo que pareça pequeno.
4. Só depois disso o script marca como aprovado.

Todo script que hoje grava "aprovado" direto a partir de texto gerado
precisa ter essa etapa — não é exclusividade de um pipeline específico, é
qualquer pipeline sem humano no meio.

## Texto dentro de imagem gerada por IA

Revisão de string não pega texto que é pixel dentro de uma imagem gerada
(o modelo pode embaralhar letra ao desenhar texto — falha conhecida do
modelo, não do prompt). Duas saídas, nessa ordem de preferência:

1. **Preferencial**: o gerador de imagem NUNCA desenha o título/texto
   principal da peça — a composição é só visual (foto, cena, cor, tema),
   sem nenhuma letra pedida no prompt. Texto entra depois por
   composição/overlay determinística (código, fonte real, sem chance de
   embaralhar) quando a peça precisar de texto.
2. **Se o pipeline realmente precisa de texto gerado pela própria IA de
   imagem** (raro, avaliar caso a caso): baixe a imagem gerada e **confira
   visualmente de verdade** (não confie em "a chamada retornou sucesso")
   antes de publicar. Texto malformado descarta a imagem e regenera sem
   texto.

## Cobertura automática (auditoria + pós-publicação)

Duas camadas, as duas obrigatórias, nenhuma substitui a outra:

1. **Antes de publicar** — a etapa da seção anterior, dentro de cada script
   gerador.
2. **Depois de publicado** — um checker dedicado que relê periodicamente o
   conteúdo real já no ar (via API pública do seu CMS/rede social) e roda
   este checklist contra o texto real. **Pode ter autonomia total para
   decidir e corrigir gramática/ortografia/concordância/regência/pontuação,
   inclusive quando há mais de uma forma certa possível** — se o humano
   responsável decidir isso explicitamente ("nem isso deve passar por mim,
   a revisão deve ser capaz de ver e decidir isso"): nesse caso, o checker
   **não escala por ambiguidade de língua**, decide como um revisor humano
   competente decidiria, com justificativa registrada no comentário.
   Corrige direto via API real, confirma por leitura nova que o texto
   mudou de verdade, e **comenta** um registro informativo (nunca uma
   escalação para o humano) com trecho/correção/porquê — silêncio de
   decisão, registro de auditoria. **As únicas 2 situações que ainda
   escalam para o humano** (aí não é mais decisão de língua, é outra
   categoria): o texto envolve dado/número/preço/nome próprio que pode
   estar **factualmente** errado (isso não é revisão gramatical, é
   checagem de fato — confira primeiro contra o catálogo/fonte real antes
   de escalar; só sobe se não houver como confirmar sozinho), ou a edição
   via API falhou de verdade (problema técnico, não editorial).
3. **Auditoria geral periódica**: puxar uma amostra do que foi publicado
   nas últimas 24h e confirmar que o checker da camada 2 rodou e não achou
   nada pendente sem resolver.

## Regra final

Nenhum texto vira "aprovado" sem passar pelo checklist. Nenhuma imagem com
texto embutido vai ao ar sem conferência visual real. O que já foi
publicado é conferido depois e corrigido sozinho quando o erro é
inequívoco de língua — só sobe para o humano responsável o que exige
julgamento humano de verdade (ambiguidade de fato, dado). Esta skill é o
padrão mínimo — não é "revisar por cima", é reler linha por linha.
