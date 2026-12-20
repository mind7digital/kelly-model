---
name: dominio-hospedagem-email
description: Use esta skill para entender e organizar, em linguagem simples, o que é domínio, hospedagem e e-mail profissional, a ordem segura de contratar/configurar cada um, e os riscos reais de mexer em DNS ou e-mail sem backup.
---

# Domínio, hospedagem e e-mail profissional

Parte do **Kelly Model**. Três coisas diferentes que andam juntas, mas
não são a mesma coisa:

- **Domínio**: é o endereço (ex. `seusite.com.br`). É como o nome de uma
  rua — você "aluga" esse nome por um período (geralmente 1 ano, renovável).
- **Hospedagem**: é onde o site de verdade mora (os arquivos, o banco de
  dados). É como a casa que fica naquele endereço.
- **E-mail profissional**: é um e-mail com o seu domínio
  (`contato@seusite.com.br`) em vez de um e-mail genérico tipo Gmail. Passa
  mais credibilidade e pode viver dentro da hospedagem ou num serviço à
  parte (ex. Google Workspace).

## Objetivo

Explicar os três conceitos em linguagem simples, a ordem segura de
contratar/configurar cada um, e os riscos reais de mexer nisso sem
cuidado — sem executar nenhuma compra ou alteração real nesta skill.

## Quando usar / quando NÃO usar

**Use quando** você está decidindo contratar um domínio, uma hospedagem
ou um e-mail profissional novo, ou precisa entender o que já tem
contratado antes de mexer em algo.

**NÃO use quando** você já sabe exatamente o que precisa fazer e só quer
a execução técnica direta (nesse caso, o time técnico que cuida do
servidor faz a mudança real, sempre com confirmação sua antes).

## O que você precisa ter em mãos antes (entradas)

- O nome que você quer usar como domínio (ou o domínio que já tem).
- Se já existe site/e-mail funcionando nesse domínio hoje (pra não
  quebrar nada que já está no ar).
- Onde o domínio está registrado hoje, se já existir (nome do provedor).

## Passo a passo — o que pedir ao Claude

1. Diga o que você quer fazer: registrar domínio novo, contratar
   hospedagem, ou criar e-mail profissional.
2. Peça para o Claude explicar, pro seu caso específico, a ordem segura:
   **domínio primeiro → hospedagem depois → configuração de DNS
   (conectando domínio e hospedagem) → e-mail profissional por último**.
3. **Antes de mexer em DNS de um domínio que já está em uso** (site ou
   e-mail funcionando), peça para o Claude explicar o que vai mudar e
   qual o risco — e só depois disso dê sua confirmação explícita.
4. Peça para anotar (fora do chat, em lugar seguro) os dados de acesso
   dos provedores contratados — nunca cole senha/token no chat.
5. Depois de qualquer mudança real de DNS ou e-mail, peça para confirmar
   que tudo continua funcionando (site abrindo, e-mail recebendo) antes
   de considerar concluído.

## Saída esperada

Uma explicação clara da ordem a seguir e dos riscos de cada etapa, para
você decidir e confirmar — nunca a compra ou a alteração de DNS/e-mail
feita sem sua confirmação explícita.

## Checklist de conferência antes de considerar pronto

- [ ] Você entende a diferença entre domínio, hospedagem e e-mail
- [ ] Contratou na ordem certa (domínio → hospedagem → DNS → e-mail)
- [ ] Se havia site/e-mail funcionando antes, teve um registro (anotado,
      não no chat) de como estava configurado antes de mexer — isso é o
      "backup" de DNS: saber pra onde voltar se algo der errado
- [ ] Depois da mudança, confirmou que o site abre e o e-mail funciona de
      verdade, não só que "a configuração foi salva"
- [ ] Nenhuma senha, token ou dado de acesso foi colado no chat

## Limites e cuidados

- Nunca cole senha, token, chave de API, dado bancário ou qualquer
  segredo no chat ou em arquivo do repositório.
- Peça confirmação humana explícita antes de qualquer ação externa ou
  irreversível: comprar domínio/plano, alterar DNS, criar e-mail.
- Esta skill não promete resultado — explica o processo, mas contratar e
  configurar de verdade é sempre ação humana, confirmada antes de
  acontecer.
- **Risco real de mexer em DNS/e-mail sem cuidado**: o site ou o e-mail
  pode parar de funcionar por um tempo até a mudança "propagar" de novo
  (isso pode levar de minutos a algumas horas, às vezes até 24-48h,
  dependendo do provedor) — por isso nunca mexer em DNS de algo que já
  está em uso sem antes anotar a configuração atual e sem fazer isso em
  um momento em que dar errado tenha o menor impacto possível.
