---
name: revisao-publicacao
description: Use esta skill na etapa de PUBLICAR/fazer deploy de uma página, artigo ou material — o que checar antes de publicar e o que confirmar depois (efeito real, não só "rodou sem erro"). Para a revisão gramatical/ortográfica do texto em si, use primeiro a skill revisao-textual — esta skill não duplica aquela.
---

# Revisão e publicação

Parte do **Kelly Model**. Esta skill cobre a etapa de **publicar de
verdade** — fazer uma página, artigo ou material ir ao ar. **Não repete**
o trabalho de revisão gramatical/ortográfica, que já tem skill própria e
madura: `revisao-textual`. Use as duas juntas, nesta ordem: primeiro
`revisao-textual` (o texto está certo?), depois esta aqui (publicar com
segurança).

## Objetivo

Garantir que nada vai ao ar sem revisão prévia, e que a pessoa confirma
de verdade que a publicação funcionou — não só que "o comando rodou sem
erro".

## Quando usar / quando NÃO usar

**Use quando** você está prestes a publicar algo que já foi revisado
(página, artigo de blog, material em PDF) e quer confirmar com segurança
antes e depois.

**NÃO use quando**:
- O texto ainda não passou pela revisão gramatical — faça isso primeiro,
  com `revisao-textual`.
- Você só quer escrever ou melhorar um texto, sem publicar nada ainda.

## O que você precisa ter em mãos antes (entradas)

- O material final, já revisto gramaticalmente.
- Onde ele vai ser publicado (qual página, qual blog, qual canal).
- Confirmação de que você quer mesmo publicar agora (não é um rascunho
  pra revisar depois).

## Passo a passo — o que pedir ao Claude

1. Confirme que o material já passou pela skill `revisao-textual` — se
   não passou, peça isso primeiro.
2. Peça para o Claude mostrar exatamente o que vai ser publicado e onde,
   antes de publicar de verdade.
3. **Dê sua confirmação explícita** de que pode publicar — esta etapa
   nunca deve acontecer sozinha, sem você dizer "pode publicar".
4. Depois de publicar, peça para CONFIRMAR o efeito real — não aceite
   "publicou sem erro" como prova. Peça para checar, por exemplo: a
   página abre de verdade no endereço certo, o artigo aparece no blog
   com o texto correto, o link/botão funciona.
5. Se algo deu errado, peça para parar e reportar o que falhou, em vez
   de tentar de novo às cegas.

## Saída esperada

A confirmação de que o material foi publicado no lugar certo, com
evidência real de que funciona (não só "o comando terminou") — ou, se
algo falhou, o relato exato do que não funcionou.

## Checklist de conferência antes de considerar pronto

- [ ] O material já passou pela revisão textual (`revisao-textual`)
- [ ] Você deu a confirmação explícita de publicar — ninguém publicou
      sozinho sem você dizer isso
- [ ] Depois de publicado, alguém conferiu de verdade (abriu a página,
      clicou no link) — não só confiou que "rodou sem erro"
- [ ] Se havia uma versão anterior no ar, ela foi salva antes de ser
      substituída (backup), para poder voltar se algo der errado

## Limites e cuidados

- Nunca cole senha, token, chave de API, dado bancário ou qualquer
  segredo no chat ou em arquivo do repositório.
- Peça confirmação humana explícita antes de qualquer ação externa ou
  irreversível: publicar de verdade, comprar domínio/plano, alterar DNS,
  criar e-mail, enviar qualquer coisa a lead/cliente.
- Esta skill não promete resultado — ela garante processo seguro de
  publicação, não o sucesso do conteúdo publicado.
- Nunca publique sem a revisão prévia (`revisao-textual`) — as duas
  etapas são obrigatórias e em sequência, nunca uma sem a outra.
