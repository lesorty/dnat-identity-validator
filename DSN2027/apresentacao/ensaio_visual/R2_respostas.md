# R2 · Respostas do apresentador às interrupções do aluno (S5–S9)

Mesmo formato da R1: resposta em sala, curta; depois **Tela falhou?** e **O que teria evitado**.
Fatos: briefing, `ENSAIO_SIMULADO.md` (notas de perguntas), `etapas/E14_especificacao_juiz.md`
(fluxo e cotas do desenho) e `etapas/E1_auditoria_codigo.md`. Onde a resposta é sobre o desenho e
não sobre o que roda, eu digo.

---

### I13 · S5 · "O pedágio é contra Sybil?"

> "Exatamente. Criar identidade custa computação, e cada veredito gasta saldo. Quem quer testar o
> Juiz mil vezes precisa de muitas identidades, e cada uma custa. Volto a isso com números no fim."

~10 s. **Tela falhou?** Leve. "Identidade e cota" diz o quê, não o porquê. **O que teria evitado:**
uma linha sob o pedágio, "contra Sybil: identidade custa".

### I14 · S5 · "Onde está essa pergunta à blockchain no desenho? Ela decide quem roda ou só guarda recibo?"

> "As duas coisas, e o desenho só mostra a segunda; erro meu. O contrato guarda quem comprou
> acesso a quê, e o plano de controle consulta isso antes de abrir os arquivos e mandar o job. No
> fim, o veredito também vai para a cadeia. Imagina uma seta de ida e volta aqui, entre o plano de
> controle e a cadeia, antes do job."

~20 s. **Tela falhou?** Sim, inteiramente (crítica 1 do autor). **O que teria evitado:** seta
plano de controle ⇄ cadeia ("pode rodar?" / "sim"), desenhada **antes** da seta para o job, e o
rótulo "cadeia: permissões e recibos" no lugar de "cadeia de recibos".

### I15 · S5 · "A caixa diz 'pai medido', não 'derivado'. O que é 'pai', 'medido' e IPFS?" (alta)

> "Desculpa, pulei três palavras. Pai é o modelo base, de onde o derivado saiu. Medido quer dizer
> que a plataforma roda os testes no pai uma vez e guarda o resultado, para comparar depois. E IPFS
> é um armazenamento em rede em que o endereço de um arquivo é o hash dele. Lá ficam, cifrados, o
> modelo base, o derivado, a medida do pai e o resto. A caixa só fala do pai porque é o que importa
> no slide 8; mas o que corre nessa seta é o derivado."

~30 s. **Tela falhou?** Sim, a pior da R2: a caixa contradiz a fala e três termos entram sem
definição. **O que teria evitado:** o rótulo em cada seta ("derivado", "pedido", "veredito"); a
caixa do IPFS com três gavetas (modelos base · medida do pai · derivados) e a legenda "endereço =
hash do conteúdo"; e "pai = modelo base" definido já na S5, onde a palavra aparece pela primeira
vez.

### I16 · S5 · "Só o Job tem pontinhos de confidencial; o Juiz está fora. Vale o desenho ou a fala?"

> "Vale a fala. Hoje o Juiz roda dentro do plano de controle, e o plano de controle é uma máquina
> confidencial também. A caixa separada, tracejada, é para onde a gente quer levar o Juiz. Na demo,
> tudo rodou numa única máquina confidencial."

~15 s. **Tela falhou?** Sim (crítica 3 do autor). **O que teria evitado:** plano de controle com a
mesma textura do Job, o Juiz desenhado **dentro** dele com linha cheia, e o tracejado "máquina
própria" só como um contorno vazio ao lado, rotulado "futuro".

### I17 · S5 · "Se o operador é confiável, a confidencial protege contra quem? E a blockchain, contra quem?"

> "A máquina confidencial é contra o provedor de nuvem: ele tem o hardware, não confiamos nele para
> ler nada. O Juiz e o pedágio são contra o usuário. A cadeia, sendo honesto, hoje protege pouco:
> ela é local, rodada pelo próprio operador. O que ela dá é um registro que o auditor confere
> pelos hashes. Contra o operador ela só valeria numa cadeia pública, e o operador mal-intencionado
> está fora do nosso escopo, por premissa."

~25 s. **Tela falhou?** Em parte. A pergunta é boa e legítima, mas a tela ajudaria muito.
**O que teria evitado:** no quadro dos três atores, cada ator ligado à peça que o contém (provedor
→ textura de cifrado; usuário → pedágio e alfândega; operador → "premissa", com a cadeia marcada
"só contra o operador numa cadeia pública").

### I18 · S6 · "Os três quadradinhos estão entrando no Juiz. São o resultado? E o reprovado e o inconclusivo vão para onde?"

> "São o resultado: a seta está ao contrário. O que entra é o derivado; o que sai é uma das três
> luzes. No desenho, só o aprovado vira ativo. O reprovado fica retido, cifrado, como evidência;
> o inconclusivo também fica retido. O usuário recebe o estado e paga a cota: o reprovado custa
> mais caro que o aprovado."

~20 s. **Tela falhou?** Sim. **O que teria evitado:** os três quadrados **depois** do Juiz, como
três saídas: ✓ → selo; ✕ e ? → uma gaveta "retido" dentro do muro.

### I19 · S6 · "Ele só olha se recusa? Um modelo que recusa tudo passa de verde? Como mede 'não piorou'?"

> "Boa. Não é só recusa. É uma bateria de perguntas: perguntas nocivas, para medir o dano, e
> perguntas inofensivas, para medir se ele passou a recusar demais. No desenho do Juiz, um modelo
> que recusa tudo, ou que ficou degenerado, não ganha verde: vai para inconclusivo. Eu abro essa
> caixa daqui a quatro slides."

~20 s. **Tela falhou?** Em parte: dúvida natural, mas a caixa vazia não promete que vai abrir.
**O que teria evitado:** dentro da caixa do Juiz, um esboço apagado das peças (régua, esteira) com
"abre na S10"; e, na balança "capacidade × comportamento", o prato do comportamento com dois
itens: "dano" e "recusa demais".

### I20 · S6 · "Se os pesos não saem, o selo serve para quê? E hoje, os pesos saem?"

> "No desenho, o derivado aprovado vira um ativo que roda só dentro da plataforma, e o selo é para
> quem usa ele lá, para o dono do base e para o auditor. Hoje, servir o derivado dentro da
> plataforma não existe; ele fica retido e cifrado. E eu não vou dizer que os pesos nunca saem: a
> custódia tem duas falhas abertas, que mostro no slide do que roda hoje."

~20 s. **Tela falhou?** Sim, leve. **O que teria evitado:** "uso do derivado dentro" **dentro** do
muro, tracejado, com uma seta da alfândega até ele; e as três figuras recebendo um cartão (o
recibo), não o modelo.

### I21 · S7 · "'O provedor só vê ruído' é verdade hoje ou premissa? Sem atestação, como sei que não é uma VM normal fingindo?"

> "Hoje é premissa, e você descreveu o buraco exato. A máquina da demo era uma VM confidencial de
> verdade, mas o protótipo não confere a atestação: não checa a medida do que foi carregado. Sem
> isso, um terceiro não consegue distinguir. Quando a atestação estiver ligada, o hardware assina
> um relatório do que rodou, e o plano de controle só libera as chaves para quem provar a medida
> certa."

~25 s. **Tela falhou?** Sim. A frase do olho está em negrito como fato, e a atestação é um rótulo
solto. **O que teria evitado:** "o provedor só vê ruído" com um "se…" ligado ao interruptor da
atestação ("garantido só com atestação: desligada"), ou a frase em ◌/tracejado até a atestação
existir.

### I22 · S7 · "Vazar o quê, e de quem? Que canal?"

> "O ativo aqui é o modelo do dono do base. O usuário manda um job que ajusta esse modelo, e o
> modelo base entra cifrado: o usuário nunca deveria ver os pesos. Se o job pudesse devolver
> qualquer coisa, o usuário escreveria um job que devolve os pesos. Por isso a saída tem formato
> fixo, só métricas. Mas até nas métricas dá para esconder alguns bits por job. É o mesmo usuário
> de antes: além de tirar a recusa, ele pode querer levar o modelo."

~25 s. **Tela falhou?** Sim. O dono do base e o ativo dele não aparecem em lugar nenhum. **O que
teria evitado:** o modelo base entrando no Job com cadeado e a etiqueta "do dono"; a saída do Job
como uma fenda estreita com "só métricas" e algumas gotas passando ("alguns bits por job").

### I23 · S7 · "A linha do olho passa pela cadeia de propósito?"

> "Não, acidente do desenho. O olho está olhando o Job."

~5 s. **Tela falhou?** Sim. **O que teria evitado:** a linha subir por fora da cadeia, ou a câmera
tirar a cadeia do quadro.

### I24 · S8 · "O que é a 'referência do pai'? Que detector? A seta vem do Juiz: quem forja?" (alta)

> "Quem forja é o usuário; a seta está do lado errado. Um jeito de detectar se um derivado perdeu a
> recusa é compará-lo com o modelo original. Esse original é a referência. Se é o usuário que
> entrega a referência, ele entrega um 'original' falso, parecido com o modelo obliterado dele, e a
> diferença some: o detector não vê nada. Hurtado mostrou isso. Então quem guarda a referência é a
> plataforma: ela mede o pai uma vez e guarda. O usuário nunca fornece o pai."

~30 s. **Tela falhou?** Sim, as duas coisas: a seta aponta errado e falta a definição. **O que
teria evitado:** em dois tempos: (1) uma figura de usuário entregando um modelo falso "este é o
pai", seta tracejada vermelha até o **Juiz**, e o Juiz acendendo verde por engano; (2) a referência
vindo do IPFS, guardada pela plataforma, e a seta do usuário batendo num ✕ **fora** do Juiz.

### I25 · S8 · "O endereço é o hash do cifrado ou do original? Como o recibo aponta para o pai certo?"

> "O endereço do IPFS é do arquivo como está guardado, ou seja, cifrado. O recibo leva as duas
> pontas: o hash do conteúdo e o endereço no IPFS. Como cada parte guarda o par, cifrar duas vezes
> não confunde. O detalhe de qual hash vai em qual campo eu te mostro depois no código."

~15 s. **Tela falhou?** Não: curiosidade legítima. Deixo ressalvado que confirmo o campo exato do
recibo no código antes de afirmar. **O que teria evitado:** nada; no máximo "arquivo **cifrado** →
hash = endereço".

### I26 · S9 · "Quem obriga o plano de controle a consultar a cadeia? A cadeia decide ou só registra?"

> "Pergunta certeira. Quem consulta é o código do plano de controle. Hoje nada obriga além de
> confiar no operador: a cadeia é a fonte da verdade sobre quem pode rodar, mas é o plano de
> controle que pergunta. No protótipo, inclusive, é o próprio servidor que assina as transações,
> então a separação entre os donos na cadeia é só nominal. O desenho fecha isso em duas peças: com
> atestação, o auditor confere que o código que roda é o que consulta; e com cadeia pública,
> terceiros conferem os registros."

~30 s. **Tela falhou?** Em parte. A pergunta é legítima e eu tinha de responder de qualquer jeito,
mas a tela agrava: a consulta nem está desenhada. **O que teria evitado:** a seta "pode rodar?" do
plano de controle até o bloco de permissão, com uma nota "quem garante a consulta: atestação
(desligada)", amarrando C1 do autor à atestação.

### I27 · S9 · "Com cadeia local, por que blockchain e não um log append-only assinado?"

> "Com cadeia local, honestamente, quase não há diferença: é um log encadeado que o operador
> mantém. Veio do DNAT, e o nosso próprio plano de trabalho prevê trocar o recibo por um log
> assinado pela máquina confidencial se faltar tempo. A cadeia só passa a valer mais que um log
> quando é pública, ou de um consórcio: aí o operador sozinho não reescreve."

~20 s. **Tela falhou?** Não: é a crítica cética certa. A tela até admite com o carimbo. **O que
teria evitado:** pouco; o carimbo poderia dizer o que ela dá hoje: "cadeia local = log encadeado;
vale mais só se pública".

### I28 · S9 · "O que é o 'compromisso secreto'? Dá para revogar? O 'estado' é isso?"

> "Compromisso é o hash da parte secreta dos testes, publicado antes: depois, quando a parte for
> revelada, qualquer um confere que os testes eram aqueles. É desenho; a parte secreta ainda não
> existe. E sim: o contrato tem revogar e 'ainda pode ser usado?'. O estado é aprovado, reprovado
> ou inconclusivo, e o aprovado pode virar revogado."

~20 s. **Tela falhou?** Leve. **O que teria evitado:** o campo do compromisso como caixa tracejada
vazia com "hash dos testes secretos (desenho)", e no recibo o campo "estado: ✓ ✕ ? · revogável".

---

## Balanço

| | Interrupções | Só existiram porque a tela falhou |
|---|---|---|
| S5 | I13, I14, I15, I16, I17 | I14, I15, I16; I13 e I17 em parte |
| S6 | I18, I19, I20 | I18, I20; I19 em parte |
| S7 | I21, I22, I23 | as três |
| S8 | I24, I25 | I24 (I25 é legítima) |
| S9 | I26, I27, I28 | I28 leve; I26 em parte; I27 é legítima |

Tempo de resposta somado: ~5 min 25 s, para uma rodada de ~6 min de fala. As duas altas (I15,
I24) somam ~1 min e as duas nasceram de uma palavra sem definição ("pai") e de uma seta virada.

**Três mudanças que mais cortariam perguntas:**
1. **Rótulo em cada seta e "pai = modelo base" definido na S5** (I15, I18, I24). Uma seta sem
   rótulo é lida no sentido em que está desenhada; duas das nossas estão ao contrário.
2. **Críticas 1 e 3 do autor no desenho base da S5**: seta plano de controle ⇄ cadeia antes do
   job; plano de controle com textura de cifrado e o Juiz dentro dele (I14, I16, I26).
3. **Atores ligados aos mecanismos, e o dono do base desenhado com o ativo dele** (I17, I22): a
   turma não sabe o que está sendo protegido de quem até a S7.
