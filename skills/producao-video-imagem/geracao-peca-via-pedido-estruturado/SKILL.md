---
name: geracao-peca-via-pedido-estruturado
description: Use quando o pedido for "gerar imagem/carrossel/peça visual automaticamente, mantendo a identidade visual da marca, sem precisar de um designer em cada peça". Documenta o padrão de pedido estruturado consumido por uma ferramenta de geração de imagem (humana ou por IA) — não entrega prompt pronto, porque depende da sua identidade visual real.
---

# Geração de Peça Visual via Pedido Estruturado

Parte do **Kelly Model**. Gerar imagem/carrossel em volume (um por post,
todo dia) não escala se cada peça depende de alguém abrir uma ferramenta
de design e montar do zero. O padrão que resolve isso separa "decidir o
que vai em cada peça" de "executar a peça" — e passa a 2ª etapa pra uma
fila de pedidos bem especificados, que tanto uma ferramenta de IA quanto
um designer humano conseguem consumir.

## O padrão: pedido estruturado, uma peça por pedido

Cada peça de um carrossel (ou cada imagem avulsa) vira **1 pedido
separado**, nunca um pedido genérico de "faz o carrossel inteiro". O
pedido estruturado inclui, no mínimo:

- **Texto exato** que vai naquela peça (headline + corpo, já definidos —
  a ferramenta de geração nunca inventa o texto, só o compõe visualmente).
- **Papel da peça** dentro da sequência (capa, uma-ideia-por-lâmina, recap,
  CTA) — isso muda a hierarquia visual esperada.
- **Referência real da identidade visual** (arquivo de logo oficial, não
  "desenhe um logo parecido" — anexar o arquivo de verdade evita o logo
  sair proporcionalmente errado ou numa cor diferente da marca).
- **Nomenclatura previsível** do arquivo de saída, que identifica a qual
  conjunto aquela peça pertence e em que posição — é o que permite um
  motor publicador saber quando o conjunto (ex.: as 8 lâminas de um
  carrossel) está completo e pronto pra ir ao ar, sem agregação manual.

```
[conteúdo decidido: texto de cada lâmina já definido]
        |
  N pedidos, 1 por lâmina, nomeados em sequência
        |
  [ferramenta de geração: IA de imagem, ou designer humano]
        |
  peça pronta, nomeada -- motor de publicação espera
  o conjunto 1..N completo antes de considerar pronto
```

## Lição real: nunca aplique o logo "às cegas" por cima da imagem gerada

Colar o logo por overlay de código (sem a ferramenta de geração saber do
logo) é frágil — o logo pode sair minúsculo, cortado, ou sobreposto em
cima de outro elemento importante da imagem, dependendo de como a
composição saiu. O caminho mais confiável é anexar o **arquivo real** do
logo como referência direta na própria geração (quando a ferramenta
aceitar referência de imagem), nunca confiar em overlay cego por cima do
resultado pronto.

## Lição real: "espaço reservado pro título" nas instruções cria emenda visível

Se o seu prompt/instrução pedir pra ferramenta "deixar um espaço em
branco reservado pro texto" (pra você escrever o texto por cima depois,
fora da geração), o resultado tende a sair com uma emenda visível —
uma mudança de textura/cor onde o espaço reservado termina. Prefira
pedir que o texto exato já nasça dentro da peça gerada (quando a
ferramenta suportar), em vez de montar em duas camadas separadas.

## Lição real: geração de imagem por IA custa, cota acaba

Se a ferramenta de geração for paga por uso, tenha sempre um plano B
quando o limite/cota do dia estourar (outro provedor, ou uma fila que
simplesmente espera e tenta de novo no próximo ciclo) — não deixe a
esteira de conteúdo inteira travada esperando 1 fornecedor só.

## Como adaptar ao seu projeto

- Se parte do seu processo de geração depende de uma pessoa/ferramenta
  externa que precisa buscar o pedido manualmente, trate isso como a
  mesma fila de pedidos descrita em `producao-video-imagem/corte-video-
  longo-em-clipes` e em `automacao-redes/replicacao-sem-api-navegador`
  — o padrão de "fila + quem consome + vigia de represamento" se repete
  em todo lugar onde um humano ou uma sessão de navegador real precisa
  entrar no meio do processo.
- Defina de antemão o que NUNCA pode variar entre peças da mesma marca
  (paleta de cor, fonte, posição do logo) e documente isso num guia de
  identidade visual próprio — a ferramenta de geração deve sempre
  consultar esse guia, nunca decidir estilo sozinha peça a peça.
