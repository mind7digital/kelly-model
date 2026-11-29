# Arquitetura multiagente — o padrão do Kelly Model

Este documento descreve o **padrão**, não um caso específico. Ele foi
extraído de uma operação real (ver `MANUAL.md` na raiz deste repositório
para o relato original, com nomes e números reais) e reescrito aqui sem
nenhum dado identificável — é a arquitetura que você pode reaproveitar
para montar seu próprio ecossistema de agentes.

## 1. A ideia central: um coordenador, vários especialistas

Um único agente de IA tentando fazer tudo (atender cliente, escrever
copy, cuidar de infraestrutura, analisar finanças) acumula dois
problemas: o contexto fica gigante e caro (cada chamada relê tudo), e a
qualidade cai porque "generalista" nunca compete de verdade com
"especialista" em nenhuma frente.

A alternativa é um **agente coordenador** que:
- Mantém o contexto estratégico (histórico do projeto, regras fixas,
  estado do que está em andamento).
- Decide **quando executar direto** e **quando delegar**.
- Delega tarefas bem definidas a **subagentes especializados**, cada um
  com seu próprio arquivo de definição (papel, ferramentas permitidas,
  limites, zonas de autonomia).
- Nunca perde a visão de conjunto — o subagente volta com o resultado, o
  coordenador decide o que fazer com ele.

## 2. Regra de delegação (checável, não "acho que devo delegar")

- **Tarefa bem definida** (você já sabe o que precisa ser feito, é
  executar) → DELEGUE ao subagente da frente certa. Não faça você mesmo.
- **Diagnóstico aberto** (você não sabe onde está o problema, e cada
  passo depende do anterior) → pode executar direto, MAS declare o
  motivo ao humano responsável em uma linha, na mesma mensagem. Nunca
  siga em silêncio.

Sinal de que a regra está sendo furada: várias chamadas seguidas de
execução direta numa frente especializada, sem nenhum subagente
acionado. Se perceber isso, pare e delegue o resto.

## 3. Cada agente tem um território — e uma fronteira explícita

Dois agentes com responsabilidades vizinhas (por exemplo, um que cuida de
aplicações/código e outro que cuida de infraestrutura/automação) precisam
de uma linha clara: o que é de cada um, e o que fazer quando uma tarefa
cruza a fronteira (resposta correta: parar a parte que cruza e devolver
ao coordenador — nunca "aproveitar" para mexer no território do outro).

Sem essa linha, dois agentes trabalhando "em paralelo" na prática colidem
— um edita o que o outro estava testando, ou os dois fazem a mesma coisa
de formas diferentes.

## 4. As 3 travas — ação que sempre exige confirmação humana

Qualquer ecossistema de agentes com autonomia real precisa decidir **onde
a autonomia para**. O padrão recomendado são 3 travas fixas, nunca
automatizadas sem confirmação explícita:

1. **Gasto de dinheiro** — qualquer compra, assinatura, orçamento de
   anúncio.
2. **Mensagem a alguém de fora do time** (cliente, lead, aluno) — e-mail,
   WhatsApp, qualquer canal externo. *Exceção possível, só se
   explicitamente decidida e com salvaguardas registradas*: resposta
   automática dentro de uma "zona verde" bem definida (pergunta
   inequívoca, fonte determinística, erro reversível) — nunca o padrão
   default.
3. **Deploy em produção** — subir código/configuração nova para um
   serviço que já está no ar e sendo usado.

Tudo o que não é uma dessas 3 coisas pode, num projeto maduro, correr
sozinho — desde que documentado depois e com a disciplina técnica de
sempre (testar antes de aplicar, confirmar o efeito real, não só "rodou
sem erro").

**Por que travas e não "pedir OK sempre":** pedir OK para tudo transforma
o humano num gargalo de operação, e ele passa a ser consultado tantas
vezes que para de ler com atenção. Travar só as 3 coisas que realmente
importam (dinheiro, alcance externo, produção) deixa o resto correr —
e garante que, quando o humano É chamado, ele está sendo chamado para
algo que de fato merece a atenção dele.

## 5. "Rodou sem erro" não é "fez o que devia"

Todo script/automação que publica, envia mensagem ou grava algo precisa
confirmar o **efeito colateral real** (evento gravado, ID de mensagem
real, página publicada de verdade), não só que o processo terminou sem
lançar exceção. Um disparo pode retornar "sucesso" e não ter enviado
nada — por exemplo, se a consulta que seleciona os destinatários
devolveu zero linhas por um bug silencioso. A verificação de verdade é
sempre específica da ferramenta: renderizar o PDF página por página,
fazer uma chamada HTTP real contra o domínio público, rodar uma consulta
`SELECT` para confirmar a linha, chamar a API de verdade para confirmar o
estado do workflow.

## 6. Kanban como mecanismo de acompanhamento, não decoração

Um quadro (kanban) com colunas do tipo "caixa de entrada", "em
andamento", "aguardando humano", "feito" é o jeito mais simples de dar
visibilidade real ao que os agentes estão fazendo, sem depender de uma
sessão de chat estar aberta. Dois princípios tornam isso robusto:

- **O quadro anda sem o chat estar aberto.** Rotinas automáticas
  (crons) processam a fila, aplicam o reversível, e só deixam no
  "aguardando humano" o que de fato precisa de uma das 3 travas.
- **Toda decisão que depende do humano vira um item no quadro**, nunca
  uma pergunta solta num chat que ninguém vai reler depois. O card é o
  registro; o chat é só o aviso de que o card existe.

## 7. Memória de longo prazo em dois níveis

- **Regras permanentes** vivem num arquivo curto, lido em toda sessão
  (ex.: `CLAUDE.md`) — estrutura e ponteiro, nunca histórico extenso
  (cada linha ali é relida em toda sessão nova, então custa caro
  acumular detalhe).
- **Histórico e detalhe de execução** vivem em arquivos de contexto
  separados, lidos sob demanda — decisões já tomadas, lições pagas,
  desenho detalhado de cada frente. Isso evita que um agente repita um
  erro já corrigido ou reabra uma decisão já tomada, sem precisar carregar
  tudo isso em toda chamada.

## 8. Rito de projeto grande — portão explícito entre fases

Para iniciativas de peso (lançamento de produto, campanha nova, jornada
nova), o fluxo orgânico entre agentes (pesquisa → estratégia → produção →
automação → mídia → ativação) corre risco real de pular uma etapa sem
ninguém perceber — um "aprovado" de uma palavra pode cobrir, sem querer,
tanto a ideia geral quanto um detalhe de execução que o humano nunca
pesou. A skill `rito-projeto-grande` (`skills/rito-projeto-grande/`)
formaliza isso com 9 fases e um **portão determinístico** entre elas —
veja o documento completo lá.
