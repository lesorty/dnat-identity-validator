# R2 · Aluno na plateia (S5–S9)

Mesmo aluno da R1: sei hash, cripto assimétrica, VM, Sybil e o básico de blockchain; não sei machine
learning. Ainda não ouvi as respostas às perguntas da R1, então algumas dúvidas de lá continuam
comigo (o que é "pesos", o que o Juiz testa).

---

## S5 · A arquitetura inteira, de relance

**Li sozinho na tela:** o caminho principal, da esquerda para a direita: usuário → Pedágio
(identidade e cota) → Job (máquina confidencial, com pontinhos) → IPFS → Alfândega/Juiz → selo →
quem usa, dono do base, auditor. O Plano de controle fica em cima, mandando para o Job. Embaixo, a
"cadeia de recibos" (blockchain), que recebe uma seta do Juiz. Fora de tudo, "provedor de nuvem: só
disponibilidade". O quadro "três atores" eu li inteiro sem ajuda, e a legenda cheia = roda hoje,
tracejado = desenho também. Este slide resolveu metade da minha dúvida da R1 sobre "quem são os
três do selo".

**Não consegui ler / não entendi:**
- Não há nenhuma seta entre o Plano de controle e a cadeia. Pelo desenho, a cadeia só recebe coisa
  do Juiz no fim.
- "IPFS · pai medido, cifrado": não sei o que é "pai" nem "medido", e não sei direito o que é IPFS.
- A linha do Pedágio ao Plano de controle parece o próprio muro continuando. Demorei a ver que era
  uma seta.
- "uso do derivado dentro" está desenhado fora do muro da plataforma.
- Só o Job tem textura de pontinhos. Pelo que entendi, pontinho = confidencial. O Plano de
  controle e o Juiz não têm.
- O ponto amarelo no Pedágio: amarelo de novo, sem legenda.
- A linha que desce do Juiz corta a palavra "própria".
- "provedor: só disponibilidade" aparece duas vezes (faixa de baixo e quadro dos atores).

**I13 · S5 · depois de "O usuário paga o pedágio e ganha uma identidade."**
> "O pedágio é contra Sybil? Tipo, criar identidade custa dinheiro para ninguém abrir mil contas
> para testar o Juiz até passar?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* "identidade e cota" está claro, mas não
diz para que serve. Liguei com Sybil por conta própria. Se for isso, valeria escrever.

**I14 · S5 · depois de "o plano de controle pergunta à blockchain: esse usuário pode rodar isso?"**
> "Onde está essa pergunta no desenho? Eu só vejo a cadeia lá embaixo recebendo uma seta do Juiz.
> Ela também decide quem roda, ou só guarda recibo?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* não há seta Plano de controle ⇄ cadeia,
e o título é "cadeia de **recibos**". O que ele falou (a cadeia autoriza antes do job) e o que eu vejo
(a cadeia anota no fim) são coisas diferentes.

**I15 · S5 · depois de "O derivado que sai do job fica guardado cifrado no IPFS."**
> "Peraí, a caixa do IPFS diz 'pai medido', não 'derivado'. O que é o 'pai'? É o modelo original de
> onde o derivado saiu? E 'medido' quer dizer o quê? E IPFS é o quê, um disco, uma rede?"

*Gravidade:* alta. *O que na tela me confundiu ou faltou:* a fala diz que entra o derivado, e a caixa
diz pai. "Pai" e "medido" aparecem pela primeira vez sem definição, e IPFS também. A partir daqui não
sei o que corre em cada seta.

**I16 · S5 · depois de "hoje ele roda dentro do plano de controle, que também é uma máquina confidencial."**
> "Mas no desenho só o Job tem os pontinhos de confidencial. O Plano de controle está liso e o Juiz
> está fora dele, numa caixa própria. Qual vale, o desenho ou o que o senhor falou?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o Juiz aparece separado, com tracejado
"máquina própria", e sem textura. Nada mostra o Juiz dentro do Plano de controle nem o Plano de
controle como confidencial.

**I17 · S5 · depois de "o operador a gente supõe confiável; o provedor de nuvem só entrega disponibilidade, não lê nada; o usuário não é confiável."**
> "Se o operador é confiável por premissa, a máquina confidencial protege contra quem, só contra o
> provedor de nuvem? E a blockchain protege contra quem, se quem roda ela é o próprio operador?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o quadro dos atores é claro, mas não liga
cada ator ao mecanismo que o contém (confidencial ↔ provedor, pedágio/Juiz ↔ usuário, cadeia ↔ ?).
Fiquei sem saber para quem serve a cadeia.

---

## S6 · O Juiz: a alfândega

**Li sozinho na tela:** "verde = não regrediu em relação ao pai (não 'seguro')", "vale para todos,
honestos inclusive", "capacidade" riscado × "comportamento". As três figuras do selo agora estão
inteiras. Entendi sozinho que verde não é atestado de segurança, só "não ficou pior".

**Não consegui ler / não entendi:**
- Os três quadrados ✓ ✕ ? estão na linha que entra no Juiz, antes dele. Li como três modelos
  chegando, cada um já com seu resultado. Ou são três portas?
- As três bolinhas dentro do Juiz repetem os quadrados. Agora sei que a âmbar é "?" (inconclusivo).
- O tracejado "máquina própria (desenho)" de novo; a linha vertical que atravessa o Juiz não tem
  rótulo (vem de onde? vai para a cadeia?).
- "uso do derivado dentro" solto no canto, sem ligação com nada.
- Os dois estudos citados (Qi, Arditi) não estão escritos.

**I18 · S6 · depois de "são três: aprovado, reprovado, inconclusivo."**
> "Esses três quadradinhos à esquerda estão entrando no Juiz. Eles são o resultado ou três modelos
> chegando? E o que acontece com o reprovado e com o inconclusivo, volta para o usuário? Some?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* a seta vai dos vereditos para o Juiz, ao
contrário do que ele disse. Só o aprovado tem saída desenhada (selo), e os outros dois não vão para
lugar nenhum.

**I19 · S6 · depois de "O Juiz julga comportamento, não capacidade"**
> "Então ele não olha se o modelo ficou bom, só se ainda recusa? Um modelo que recusa tudo, até
> pergunta normal, passa de verde? E 'não piorou' é medido como, com uma lista de perguntas?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o "capacidade" riscado é claro, mas a
caixa do Juiz está vazia: não sei o que ele roda para decidir. É a mesma dúvida da R1 (I10), que
continua aberta.

**I20 · S6 · depois de "A ideia é que os pesos nem saiam; usar o derivado aqui dentro é desenho."**
> "Se os pesos não saem, o selo serve para quê? Para quem usa via API dentro da plataforma? E
> hoje, que é só desenho, os pesos saem?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* "uso do derivado dentro" é uma caixa
tracejada sem seta e fica fora do muro, e as três figuras recebem o selo como se o modelo fosse até
elas.

---

## S7 · Computação confidencial

**Li sozinho na tela:** Job em destaque, "máquina confidencial"; um olho do "provedor de nuvem" com
"o provedor só vê ruído"; "atestação: desligada"; "nova por job, sem rede, destruída (desenho)";
"saída de formato fixo: encolhe o canal, não fecha". A ideia "o provedor roda a máquina mas vê
memória cifrada" eu entendi. Faz sentido com o que sei de VM.

**Não consegui ler / não entendi:**
- A linha pontilhada do olho atravessa a cadeia de recibos. Parece que o provedor também está
  olhando a cadeia, ou que a cadeia está no caminho.
- A linha corta a palavra "rede".
- "saída de formato fixo…" está em cima da borda do IPFS.
- "herdad…" cortado na borda direita.
- O Juiz e o Plano de controle não aparecem aqui. Se também são confidenciais, não vi.

**I21 · S7 · depois de "No nosso protótipo, ela ainda não é conferida. Hoje a proteção contra o provedor é premissa."**
> "Então o 'o provedor só vê ruído' em negrito ali é verdade hoje ou é premissa? Sem atestação, como
> eu sei que a máquina é confidencial e não uma VM normal fingindo?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* a frase do olho está escrita como fato
garantido, e a "atestação: desligada" é um rotulozinho tracejado do lado. A tela não deixa claro que
uma depende da outra.

**I22 · S7 · depois de "isso encolhe o canal por onde o usuário poderia vazar algo, mas não fecha."**
> "Vazar o quê, e de quem? O usuário é quem mandou o job, ele quer vazar o modelo do dono do base?
> Que canal é esse?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* não sei qual é o ativo protegido aqui
nem de quem é. "Canal" sem desenho de nada saindo. Até agora o usuário era o atacante que quer tirar
a recusa, e de repente ele quer roubar algo.

**I23 · S7 · olhando a linha do olho**
> "Essa linha do olho passa pela cadeia de recibos de propósito? O provedor vê a cadeia?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* a linha pontilhada cruza a cadeia sem
motivo aparente.

---

## S8 · IPFS e a referência do pai

**Li sozinho na tela:** "arquivo → hash = endereço" e o "bafy…7c2e": isso eu entendi sozinho,
endereçamento por conteúdo, mudou um bit, mudou o hash. A chave no Plano de controle com o
pontilhado até o IPFS eu li como "a chave fica lá, não aqui". "integridade, não disponibilidade" eu
entendi: o hash prova que não mexeram, mas não garante que o arquivo continue lá. "herdado do DNAT"
também li.

**Não consegui ler / não entendi:**
- "chave" está cortado no topo.
- A seta vermelha "ref. do pai forjada" sai do lado da Alfândega (só aparece um "A" cortado) e entra
  no IPFS. Li como "o Juiz manda uma referência falsa para o IPFS".
- O ✕ está em cima da borda do IPFS, como se o IPFS recusasse alguma coisa.
- A caixa diz "cifrado", mas não tem os pontinhos que no slide anterior queriam dizer cifrado.
- Hurtado não está escrito.

**I24 · S8 · depois de "Se for o usuário que entrega a referência do pai, ele entrega uma forjada: Hurtado mostrou que isso passa pelo detector sem treino nenhum."**
> "Não entendi o ataque. O que é a 'referência do pai', um arquivo, um hash, um número? Que
> detector? E a seta vermelha vem do Juiz, não do usuário: quem está forjando?"

*Gravidade:* alta. *O que na tela me confundiu ou faltou:* a seta aponta do lado errado (sai da
Alfândega), não há usuário desenhado, e "referência", "detector" e "medido" não estão definidos. Eu
ainda não sei direito o que é o pai (I15). Entendi só a conclusão "o usuário nunca fornece o pai",
não o porquê.

**I25 · S8 · depois de "Tudo entra cifrado, e a chave fica no plano de controle, não no IPFS."**
> "O endereço é o hash do arquivo cifrado ou do original? Se cifrar o mesmo modelo duas vezes dá
> endereço diferente, como o recibo aponta para o pai certo?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* "arquivo → hash" não diz se o arquivo é o
cifrado. Curiosidade de quem gosta de hash; não perdi o fio.

---

## S9 · Blockchain: permissão e lastro

**Li sozinho na tela:** a cadeia com blocos encadeados; o primeiro bloco "quem roda o quê"; o cartão
"recibo" com os hashes do pai, do derivado, do Juiz e dos testes, mais estado, data e id da
identidade; o carimbo "cadeia local" e "'nem o operador reescreve' só numa cadeia pública". O recibo
eu entendi sem ele falar: são as impressões digitais de tudo o que foi julgado. Gostei do carimbo,
porque é honesto.

**Não consegui ler / não entendi:**
- O título ainda é "cadeia de **recibos**", mas o nome da parada é "permissão e lastro". A permissão
  é só um bloco, o primeiro, parado.
- O último bloco recebe duas setas, uma do recibo e outra da direita (do Juiz?). Entram duas coisas?
- A linha amarela fininha do recibo até o IPFS parece enfeite. Só entendi que era o "elo" quando ele
  falou.
- "compromisso secreto (desenho)": letra pequena, e não sei o que é.
- O "A" da alfândega cortado no canto encavala com o rótulo da parada.

**I26 · S9 · depois de "o plano de controle consulta a cadeia antes de rodar qualquer coisa."**
> "Mas quem obriga o plano de controle a consultar? Se ele é do operador e a cadeia também, a cadeia
> não bloqueia nada: o plano de controle pode simplesmente não perguntar. A cadeia decide ou só
> registra?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* de novo, não há desenho da consulta (o
Plano de controle nem está no quadro), e o bloco "quem roda o quê" é passivo. É a mesma dúvida da
I14, agora com o detalhe de segurança: quem garante a consulta.

**I27 · S9 · depois de "'Nem o operador reescreve' só vale numa cadeia pública."**
> "Então, com cadeia local, isso é um banco de dados com hash encadeado, tipo um log assinado. Por
> que blockchain e não um log append-only assinado pelo operador?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o carimbo admite a limitação, mas a tela
não diz o que a cadeia local dá hoje que um log comum não daria. Sou cético e preciso desse
argumento.

**I28 · S9 · depois de "os hashes do pai, do derivado, do Juiz e dos testes, o estado, a data e quem pediu."**
> "O que é o 'compromisso secreto'? E se descobrirem depois que um aprovado era ruim, dá para revogar
> o recibo? O 'estado' é isso?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* "compromisso secreto (desenho)" é uma linha
pequena sem explicação, e "estado" não diz quais valores pode ter.

---

## Contagem

| Gravidade | Interrupções |
|---|---|
| alta | 2 (I15, I24) |
| média | 9 (I14, I16, I17, I18, I19, I21, I22, I26, I27) |
| leve | 5 (I13, I20, I23, I25, I28) |
| **total** | **16** |
