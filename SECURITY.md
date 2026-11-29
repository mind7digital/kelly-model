# Política de Segurança

## Este repositório não deve conter segredo nenhum

Nenhum arquivo deste pacote — agente, skill, hook, comando ou documento —
deve conter chave de API, senha, token, credencial de banco, número de
telefone real, e-mail de cliente/lead, CPF/CNPJ ou qualquer outro dado
sensível. O pacote foi genericizado exatamente para isso: ser seguro de
publicar, mesmo em repositório privado, sem risco de vazar dado de
operação real.

Se você estender este pacote para o seu próprio projeto e precisar
referenciar credenciais reais:

- **Nunca** cole o valor da credencial em nenhum arquivo deste
  repositório (agente, skill, hook, `CLAUDE.md`, nada).
- Credenciais vivem em arquivo de ambiente (`.env`), com permissão
  restrita (ex.: `600`) e listado no `.gitignore` — nunca commitado.
- Agentes e hooks devem **usar** a variável de ambiente sem nunca
  **imprimi-la** (nem em log, nem em resposta de chat, nem em
  mensagem de erro).
- Ao inspecionar config/JSON de qualquer integração, filtre campos de
  autenticação antes de exibir.

## Como reportar uma vulnerabilidade

Se você encontrar uma vulnerabilidade de segurança neste pacote (por
exemplo, uma instrução que incentive um agente a expor segredo, ou um
script de exemplo com uma falha real de segurança), abra uma issue
privada ou contate os mantenedores diretamente — não abra uma issue
pública detalhando o problema antes de dar tempo para corrigir.

## Boas práticas recomendadas ao adaptar este pacote

- Dê a cada subagente apenas as ferramentas mínimas necessárias (veja o
  campo `tools:` no frontmatter de cada arquivo em `agents/`) — a
  maioria dos agentes de conteúdo/estratégia não precisa de `Bash`,
  `Edit` nem `Write`.
- Mantenha as 3 travas descritas em `docs/arquitetura-multiagente.md`
  (gasto de dinheiro, mensagem a alguém de fora do time, deploy em
  produção) como pontos de confirmação humana explícita — não as
  automatize "porque dá para automatizar".
- Nunca permita que um agente decifre ou imprima credencial de um cofre
  de automação (ex.: credencial de um motor de workflow) por nenhum
  meio — nem exportação, nem inspeção de variável de ambiente dentro de
  um container, nem leitura direta de banco.
- Ao conectar este ecossistema a dados reais de clientes/alunos, nunca
  envie esse dado a serviço externo de pesquisa/IA não homologado para
  tratar dado pessoal.
