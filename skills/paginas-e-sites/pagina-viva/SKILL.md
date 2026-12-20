---
name: pagina-viva
description: Use esta skill para criar uma "página viva" — um site simples, hospedado, com conteúdo que pode ser atualizado e republicado depois (convite para um evento, página de captação, landing page de um produto ou isca). Serve para qualquer página do tipo, não só para um evento específico.
---

# Página viva

Parte do **Kelly Model**. Uma "página viva" é um site simples, de uma
página só, que fica no ar num endereço real (um domínio ou subdomínio) e
que você pode pedir para atualizar depois — trocar texto, trocar imagem,
trocar o link do botão — sem precisar refazer do zero. É diferente de um
PDF ou de uma imagem: ela é uma página de verdade, que qualquer pessoa
abre no navegador.

## Objetivo

Ajudar quem não é programador a pedir ao Claude a criação de uma página
assim, entender o que vai existir, e revisar antes de ela ir ao ar de
verdade.

## Quando usar / quando NÃO usar

**Use quando** você precisa de uma página para divulgar algo (um evento,
um produto, uma oferta, um convite) e quer poder atualizar o conteúdo
depois sem refazer tudo.

**NÃO use quando**:
- Você só precisa de um documento (PDF) ou uma imagem — não precisa virar
  página.
- Você já tem uma página pronta e só quer mudar um texto pequeno nela —
  nesse caso, peça a edição direta, não peça para "criar" de novo.
- Você precisa de uma loja virtual com carrinho, login de usuário ou
  pagamento dentro da própria página — isso é um projeto bem maior, fora
  do escopo desta skill.

## O que você precisa ter em mãos antes (entradas)

- O **texto** que vai aparecer na página (título, parágrafos, botão de
  ação) — se não tiver pronto, diga que quer ajuda para escrever, mas
  sabendo que o texto final precisa da sua aprovação antes de ir ao ar.
- O **link de destino** do botão principal (para onde a pessoa vai quando
  clicar) — se ainda não existir, diga isso, a página pode nascer com um
  link provisório marcado claramente como "ainda não confirmado".
- Se já tiver, o **domínio ou subdomínio** onde a página vai morar. Se não
  tiver, veja a skill `dominio-hospedagem-email` antes.
- Imagens ou logo, se quiser usar (opcional).

## Passo a passo — o que pedir ao Claude

1. Diga que quer criar uma página viva e descreva o objetivo dela em uma
   frase (ex.: "quero uma página convidando para o evento tal, com um
   botão que leva para o WhatsApp").
2. Mande o texto que você já tem, ou peça ajuda para escrever — nesse
   caso, revise o texto proposto com atenção antes de aprovar.
3. Informe o link de destino do botão (ou diga que ainda não tem).
4. Peça para o Claude mostrar a página pronta para você conferir antes de
   publicar de verdade em qualquer endereço real.
5. Só depois de você aprovar o conteúdo e o link, peça para publicar —
   essa etapa exige a sua confirmação explícita (ver "Limites e
   cuidados").
6. Quando quiser atualizar depois, volte e diga exatamente o que mudar
   (ex.: "troca o texto do botão para X").

## Saída esperada

Uma página (arquivo HTML) com o conteúdo que você aprovou, pronta para
ser publicada num endereço real quando você confirmar. Antes da
publicação, você deve conseguir ver como ela vai ficar.

## Checklist de conferência antes de considerar pronto

- [ ] O texto está exatamente como você quer, sem erro de português
      (passe pela skill `revisao-textual` antes de aprovar)
- [ ] O link do botão principal está correto e você testou clicando nele
- [ ] Nenhuma informação sensível (preço errado, promessa que não pode
      cumprir, dado de terceiro) apareceu sem sua revisão
- [ ] Você sabe em qual endereço (domínio) a página vai ficar
- [ ] Você confirmou explicitamente que quer publicar — não foi
      publicado "no automático"

## Limites e cuidados

- Nunca cole senha, token, chave de API, dado bancário ou qualquer
  segredo no chat ou em arquivo do repositório.
- Peça confirmação humana explícita antes de qualquer ação externa ou
  irreversível: publicar de verdade, comprar domínio/plano, alterar DNS,
  criar e-mail, enviar qualquer coisa a lead/cliente.
- Esta skill não promete resultado — ela ajuda a montar e publicar a
  página; o quanto ela vai converter ou ser vista depende de divulgação,
  que é decisão separada e sua.
- Para a etapa de publicar/fazer deploy em si, veja a skill
  `revisao-publicacao`.
