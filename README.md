# Kelly Model

![Painel Operacional real da Mind7 Digital — 85,5% de autonomia](assets/cover.png)

**Framework multiagente para Claude Code, extraído de uma operação real.**

O Kelly Model é um padrão para montar um ecossistema de agentes de IA
coordenados — um agente coordenador e um conjunto de subagentes
especializados por frente (atendimento, produção de conteúdo, pesquisa,
estratégia, design, social media, vídeo, financeiro, tráfego pago,
automação/infra, desenvolvimento), mais skills reutilizáveis, hooks de
sessão e um comando de exemplo para projetos grandes.

Todo o conteúdo aqui já vem **genericizado** — sem nome de pessoa,
produto, preço ou domínio de uma operação real específica. Construído pela
[Mind7 Digital](https://github.com/mind7digital) a partir de uma operação
real, extraído e organizado pra qualquer um reaproveitar.

## Estrutura do repositório

```
kelly-model/
├── README.md                  (este arquivo)
├── LICENSE                     (Apache License 2.0)
├── SECURITY.md
├── CONTRIBUTING.md
├── INSTALL.md
├── agents/                     (11 subagentes genericizados)
├── skills/
│   ├── youtube/                (11 skills, adaptadas de terceiro — ver ATRIBUICAO.md)
│   ├── instagram/               (4 skills, adaptadas de terceiro — ver ATRIBUICAO.md)
│   ├── ui-qualidade/            (break-ui, copiada de terceiro)
│   ├── conteudo-curto/          (adaptada de terceiro)
│   ├── rito-projeto-grande/     (9 fases com portão explícito para projeto grande)
│   ├── funil-organico/          (conteúdo diário → comunidade → evento ao vivo → produto)
│   ├── producao-ebook/          (fluxo completo de e-book)
│   ├── revisao-textual/         (revisão gramatical obrigatória antes de publicar)
│   ├── automacao-redes/         (6 skills: fila de publicação, replicação de blog,
│   │                              aviso em grupo de WhatsApp, calendário de
│   │                              aquecimento de comunidade, rede sem API via
│   │                              navegador, esteira com rodízio de conteúdo)
│   ├── producao-video-imagem/   (2 skills: corte de vídeo longo em clipes com
│   │                              capa, geração de peça visual via pedido
│   │                              estruturado)
│   ├── paginas-e-sites/         (6 skills: página viva, SEO de página/blog,
│   │                              GEO para resposta de IA, blog preparado
│   │                              para AdSense, domínio/hospedagem/e-mail,
│   │                              revisão e publicação)
│   └── prospeccao-clientes/     (3 skills: pesquisa de leads e descoberta de
│                                  dor por pergunta fechada, sequência de
│                                  mensagens com freio de segurança + proposta
│                                  personalizada, vídeo de apresentação
│                                  renderizado por código com HyperFrames)
├── hooks/                       (3 hooks de sessão genericizados)
├── commands/                    (comando de exemplo /gera-rito)
├── docs/
│   └── arquitetura-multiagente.md   (o padrão explicado, sem nomes reais)
└── examples/
    └── exemplo-ficticio-completo.md (ponta a ponta, empresa fictícia)
```

## Os 11 agentes

| Agente | Papel |
|---|---|
| `atendimento` | Suporte, recuperação de vendas, onboarding, zonas de decisão verde/amarela/vermelha |
| `producao-conteudo` | Copy, roteiro, legenda, especificação de carrossel/imagem estática |
| `pesquisa` | Dados, tendências, referências e embasamento para a produção de conteúdo |
| `estrategia` | Funis, jornadas, priorização, posicionamento de oferta |
| `design` | Identidade visual, especificação de peça, prompt de imagem sem texto embutido |
| `social-media` | Calendário editorial, distribuição por canal, análise de métricas |
| `video` | Edição mecânica de vídeo (ffmpeg): corte, reenquadramento, áudio, capa |
| `financeiro` | Receita, custo, fluxo de caixa, projeções, margem |
| `trafego-pago` | Estrutura de campanha, públicos, orçamento, leitura de CPA — nunca aperta o gasto |
| `automacao-infra` | Workflows de automação, servidor, integrações, webhooks |
| `desenvolvimento` | Código de aplicação (painel/CRM/scripts/PDF), build e deploy da própria aplicação |

## As 3 travas (conceito central)

Qualquer autonomia que você der a este ecossistema de agentes deve manter
3 travas fixas, nunca automatizadas sem confirmação humana explícita:

1. **Gasto de dinheiro.**
2. **Mensagem a alguém de fora do time** (cliente, lead, aluno).
3. **Deploy em produção.**

Veja `docs/arquitetura-multiagente.md` para o raciocínio completo por
trás disso, e `examples/exemplo-ficticio-completo.md` para ver as 3
travas em ação numa narrativa fictícia.

## Por onde começar

1. Leia `docs/arquitetura-multiagente.md` para o padrão completo.
2. Siga `INSTALL.md` para copiar os agentes/skills/hooks para o seu
   próprio projeto Claude Code.
3. Adapte cada agente em `agents/` ao seu negócio real — eles chegam
   genéricos de propósito, pensados para você substituir os placeholders
   (nome da marca, catálogo de produtos, canais reais) pelos seus.

## Vitrine de capacidades

Quer ver o que dá pra construir com esse padrão, além do código em si?
Veja [`CAPACIDADES.md`](CAPACIDADES.md) — CRM, publicação multi-canal,
fábrica de conteúdo, autonomia que se corrige sozinha, e mais.

## Atribuições

Várias skills deste pacote têm origem em material de terceiros (sob
licenças compatíveis, ou com atribuição explícita quando a licença de
origem não permite redistribuição irrestrita). Cada pasta de skill
adaptada traz seu próprio `ATRIBUICAO.md` — leia antes de redistribuir
qualquer parte deste pacote.

## Licença

Este repositório está licenciado sob a [Apache License 2.0](LICENSE),
exceto onde uma skill específica traga sua própria licença de origem
(ver `ATRIBUICAO.md` de cada pasta).
