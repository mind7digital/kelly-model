# Como contribuir

Obrigado por considerar contribuir com o Kelly Model. Este é hoje um
repositório privado, mas seguimos práticas de projeto open-source desde
já para facilitar uma eventual abertura futura.

## Antes de abrir uma issue ou pull request

1. **Leia o `MANUAL.md`** e `docs/arquitetura-multiagente.md` — boa
   parte das decisões de desenho (3 travas, delegação por frente,
   kanban como mecanismo de acompanhamento) são intencionais, não
   acidente. Se você quer propor mudar uma delas, explique o porquê.
2. **Verifique se já existe uma skill/agente parecido** antes de criar
   um novo do zero — este pacote prefere estender um agente/skill
   existente a multiplicar arquivos semelhantes.

## Regras de genericização (aplicam a qualquer contribuição)

Como este pacote é extraído de operações reais, toda contribuição
precisa preservar a regra que motivou o pacote existir:

- **Nunca** inclua nome real de pessoa, empresa, produto, preço, número
  de telefone, e-mail, domínio ou qualquer identificador de uma
  operação real específica em `agents/`, `skills/`, `hooks/`,
  `commands/`, `docs/` ou `examples/`.
- Exemplos e ilustrações usam sempre dados **fictícios** (nome de
  empresa inventado, números redondos, personagens inventados).
- Se uma skill vier de um repositório/curso de terceiros, mantenha (ou
  adicione) o `ATRIBUICAO.md` daquela pasta, com a licença de origem e o
  escopo do que foi adaptado.
- **Nunca cite por nome outro framework ou produto multiagente
  concorrente** em nenhum arquivo deste projeto — regra permanente,
  sem exceção além das atribuições já registradas (créditos de skills
  e cursos que este pacote de fato usa).

## Como propor uma mudança

1. Abra uma issue descrevendo o problema ou a melhoria antes de um PR
   grande — isso evita trabalho duplicado.
2. Para mudança em um agente (`agents/*.md`): descreva qual zona de
   decisão (verde/amarela/vermelha, ou o equivalente da frente) muda,
   e por quê.
3. Para skill nova: inclua um `SKILL.md` com `description` clara (o
   gatilho de quando usar), e, se depender de script, inclua o script
   testado.
4. Para mudança nas 3 travas (`docs/arquitetura-multiagente.md`,
   seção 4): essa é a parte mais sensível do pacote — qualquer proposta
   de automatizar uma das 3 travas por padrão precisa de justificativa
   explícita e de uma seção de salvaguardas, não só "funciona melhor
   assim".

## Estilo

- Português do Brasil, direto, sem jargão de agência/consultoria.
- Markdown simples — sem HTML embutido, sem dependência de
  renderizador específico.
- Prefira editar um arquivo existente a criar um novo arquivo paralelo
  com conteúdo semelhante.
