# Instalação — como usar o Kelly Model no seu próprio projeto

Este pacote foi pensado para ser **copiado** para dentro de um projeto
Claude Code seu, não instalado como dependência externa. A estrutura
espelha o layout padrão do Claude Code (`.claude/agents/`,
`.claude/skills/`, `.claude/hooks/`, `.claude/commands/`).

## 1. Copiar os agentes

```bash
mkdir -p seu-projeto/.claude/agents
cp agents/*.md seu-projeto/.claude/agents/
```

Depois de copiar, **edite cada arquivo** substituindo os placeholders
genéricos (nome da sua marca, catálogo real de produtos, canais reais,
documento de funil orgânico real) pelos dados do seu negócio. Cada
agente cita, em "Fontes obrigatórias", documentos que você precisa criar
no seu próprio projeto (ex.: catálogo de ofertas, guia de tom de voz,
documento de funil orgânico, histórico do projeto) — eles não vêm
prontos neste pacote porque são específicos de cada operação.

## 2. Copiar as skills que fizerem sentido

```bash
mkdir -p seu-projeto/.claude/skills
cp -r skills/youtube/* seu-projeto/.claude/skills/
cp -r skills/instagram/* seu-projeto/.claude/skills/
cp -r skills/ui-qualidade seu-projeto/.claude/skills/break-ui
cp -r skills/conteudo-curto seu-projeto/.claude/skills/principios-conteudo-curto
cp -r skills/rito-projeto-grande seu-projeto/.claude/skills/
cp -r skills/producao-ebook seu-projeto/.claude/skills/
cp -r skills/revisao-textual seu-projeto/.claude/skills/
cp -r skills/automacao-redes/* seu-projeto/.claude/skills/
cp -r skills/producao-video-imagem/* seu-projeto/.claude/skills/
cp -r skills/paginas-e-sites/* seu-projeto/.claude/skills/
```

Não copie tudo às cegas — leia o `SKILL.md` de cada uma antes e decida
se ela se aplica ao seu conteúdo (YouTube, Instagram, etc.).

## 3. Copiar os hooks

```bash
mkdir -p seu-projeto/.claude/hooks
cp hooks/*.sh seu-projeto/.claude/hooks/
chmod +x seu-projeto/.claude/hooks/*.sh
```

Registre-os em `.claude/settings.json` do seu projeto (consulte a
documentação oficial do Claude Code para o formato exato de
`SessionStart`/`PreToolUse`). O hook `retomada-sessao.sh` espera um
arquivo de retomada em `.claude/context/retomada.md` — crie esse arquivo
(ou ajuste o caminho dentro do script) antes de ativar o hook.

## 4. Copiar o comando de exemplo

```bash
mkdir -p seu-projeto/.claude/commands
cp commands/gera-rito.md seu-projeto/.claude/commands/
```

Este comando documenta o padrão — ele não vem com um script
`gera-rito.sh` pronto, porque a criação de cards depende do seu
kanban/CRM real. Veja a skill `rito-projeto-grande` para o desenho
completo do motor de avanço de fase.

## 5. Adapte o `CLAUDE.md` do seu projeto

O coração do padrão (regra de delegação, as 3 travas, como e quando
pedir confirmação) deveria estar no arquivo principal de instruções do
seu projeto (`CLAUDE.md`), não espalhado — veja
`docs/arquitetura-multiagente.md` para o texto de referência e adapte ao
seu negócio.

## Pré-requisitos gerais

- Claude Code instalado e autenticado.
- `jq` instalado (os hooks usam `jq` para montar a saída JSON).
- Para as skills de vídeo: `ffmpeg`, `yt-dlp`, Node.js (para o
  HyperFrames) e o venv Python descrito acima.
- Para skills que chamam modelos de terceiros (Gemini, OpenAI): suas
  próprias chaves de API, guardadas em `.env` (nunca em arquivo deste
  pacote) — veja `SECURITY.md`.
