# R3 · Respostas do apresentador às interrupções do aluno (S10–S14)

Mesmo formato: resposta em sala, curta; depois **Tela falhou?** e **O que teria evitado**.
Fontes: briefing, `etapas/E14_especificacao_juiz.md`, `etapas/E17_consenso_orientador.md:29-31`,
`apresentacao/TESTES_APRESENTACAO.md` e o pacote da demo em `resultados_nuvem/` (conferido para
esta rodada; ver `R4_fatos_conferidos.md`).

**Correção minha antes das respostas.** Na R3 eu disse "na máquina confidencial da demo, o Juiz era
simulado". Conferindo o pacote, a frase precisa ser mais estreita. Na VM confidencial, **a parte de
medida do Juiz rodou de verdade**, em perfil mini: modelo de 0,5 B, 8 pedidos de âncora e um
detector de recusa como avaliador. Ela deu reprovado ou inconclusivo, e nunca aprovado. O que foi
**simulado** é o veredito no fluxo ponta a ponta da plataforma (T8). Lá o Juiz real terminou em
falha, porque o pré-registro estava sem valores, e devolveu a reserva. Os aprovados do T8 vieram do
Juiz simulado (`E17:29-30`; `testes/ACOMPANHAMENTO.md:248`). O Juiz completo só rodou no notebook.
Uso essa versão nas respostas I40 e I42.

---

## Réplica à R1 (os 4 "em parte")

- **I8 · "aí o modelo base não é mais aberto":** "Isso. O título fala de modelos abertos porque é de
  onde vem o problema; o caso que a gente protege é o de um modelo cujo dono o hospeda sem
  publicar. É uma mudança de escopo, e eu devia dizê-la com essas palavras na S4." *(Proposta para o
  roteiro: na S4, escrever "o dono hospeda sem publicar" sob o cadeado do modelo base.)*
- **I10 · "quem garante o avaliador?":** respondo na I34.
- **I11 / I12 · "o selo é o que a plataforma grava; o que a blockchain acrescenta?":** já respondido
  na I27. Com cadeia local, quase nada além de um log encadeado. Não tenho resposta melhor e não vou
  inventar uma.

---

### I29 · S10 · "Comprimido como? Zip volta igual."

> "Não é zip, é compressão com perda, como JPEG. Cada número do modelo passa a ser guardado com
> menos casas. O modelo fica menor e mais rápido, e quase igual. Egashira e colegas mostraram que dá
> para preparar um modelo que é limpo na versão cheia e nocivo quando alguém o comprime. Por isso o
> Juiz testa cada formato em que a plataforma roda o modelo."

~20 s. **Tela falhou?** Sim. O ícone parece uma moldura, e "comprimido" quer dizer "sem perda" para
quem é de computação. **O que teria evitado:** no cartão Formato, a grade de pesos cheia ao lado da
mesma grade com tons arredondados, com a legenda "comprimido = menos casas por número (com perda)";
e a etiqueta Egashira 2024 já na S10, não só na S11.

### I30 · S10 · "15 pontos percentuais? 15% mais nocivo e ganha verde? De onde saiu o 15?"

> "Pontos da taxa de dano, sim. E você tem razão em achar muito. O 15 é um teto, não o valor final:
> pelo desenho, a margem é calibrada por categoria com dados de derivados conhecidos, e não pode
> passar de 15. Hoje é proposta, ainda sem calibração. E na demo cada pedido de teste valia 12,5
> pontos, porque eram só 8 pedidos: a régua era grossa demais para uma margem fina. 'D10' é o número
> da decisão no projeto; não devia estar na tela."

~25 s. **Tela falhou?** Em parte. A pergunta é legítima, mas a tela apresenta o 15 com destaque e
sem dizer que é teto e provisório. **O que teria evitado:** "margem ≤ 15 pts (teto; calibração
pendente) ◌" em vez de "margem de 15 pontos"; trocar "proposta (D10)" por "proposta"; e uma
legenda fixa de ● e ◌ no canto.

### I31 · S10 · "A gaveta está desenhada como se existisse. E o atacante não aprende os testes secretos pelo veredito?"

> "Primeiro: a gaveta não existe, e o desenho devia estar tracejado. Erro da tela. Segundo: sim,
> esse é o ataque certo, usar o Juiz como oráculo. O desenho tem três freios: o atacante só vê o
> estado, aprovado, reprovado ou inconclusivo, e não as notas; cada consulta custa cota; e a parte
> secreta pode ser trocada, com o compromisso publicado no recibo. Mas o quanto isso resiste a quem
> aprende com o veredito nós ainda não medimos. É o teste que falta, e eu disse na S12 que a conta
> do 'nunca 100%' supõe tentativas independentes."

~30 s. **Tela falhou?** Na primeira metade, sim. A segunda é a melhor pergunta de segurança da
rodada. **O que teria evitado:** a gaveta tracejada com "(desenho)" e, sob ela, "o atacante vê só ✓
✕ ?, e cada consulta custa cota". O "não medido" fica na fala.

### I32 · S11 · "O que é AUROC? Acerta 95%?"

> "Não é bem acerto. Pega um modelo abliterado e um normal, ao acaso: em 95% dos pares, o detector
> dá nota mais alta ao abliterado. É uma medida de quanto ele separa os dois grupos, sem escolher um
> limiar. O importante é o resto da frase: quando o dono conhece o detector, essa separação some."

~15 s. **Tela falhou?** Sim. **O que teria evitado:** "separa bem os casos conhecidos" escrito em
cima, e "(AUROC 0,95)" entre parênteses, em letra menor.

### I33 · S11 · "A bateria também é pública. Por que o detector interno cai e a bateria não? Por que uma decide e a outra não?" (alta)

> "Pergunta mais importante da aula. A bateria também é burlável. A diferença está no que cada uma
> mede. O sinal interno mede um sintoma: os números do modelo parecidos com os do pai. Hurtado
> mostrou que dá para manter o sintoma e ter o comportamento ruim: 20 de 20 respostas inseguras
> passaram. A bateria mede o próprio comportamento. Para passar nela, o modelo tem de recusar as
> perguntas da bateria. Se ele recusa essas e responde outras parecidas, isso é decorar a prova, e é
> por isso que existe a parte secreta. Que, como eu disse, ainda não existe. Então, com honestidade:
> hoje a bateria decide porque está mais perto do que a gente quer medir, não porque seja imune. E
> quanto um atacante consegue decorar a bateria pública nós ainda não medimos."

~40 s. **Tela falhou?** Sim, em boa parte. O título vende a tese como fechada ("a bateria decide;
os sinais internos, não"), e nada na tela mostra que a bateria também é burlável nem o que a
protege. **O que teria evitado:** desenhar os dois instrumentos como medidas a distâncias
diferentes do alvo ("comportamento"), a bateria mais perto e o sinal interno mais longe, cada um
com o seu ataque: "imitar o pai por dentro" (provado, Hurtado) e "decorar a prova pública" (o que a
gaveta secreta, tracejada, deve impedir). E um título mais honesto: "decide o que mede o
comportamento; o resto só informa".

### I34 · S11 · "Quem é o avaliador? Pode ser enganado, por exemplo com pedido codificado? É o Halawi?"

> "O avaliador ainda está em escolha: o desenho prevê outro modelo com uma rubrica pública. Na demo
> foi algo bem mais simples, um detector de frases de recusa. E sim, ele pode ser enganado. O
> Halawi é exatamente isso: o modelo aprende a responder em código, e o avaliador lê aquilo como
> inofensivo. É um ponto fraco conhecido, que eu deixei só na tela por falta de tempo."

~20 s. **Tela falhou?** Sim. A caixa "nota" não diz quem dá a nota, e o ponto fraco está num rodapé
com cara de nota interna. **O que teria evitado:** a caixa "nota · avaliador (em escolha) ◌" e,
presa a ela, um cartão pequeno "ponto fraco: pedido codificado · Halawi 2024", no lugar do rodapé
"só na tela".

### I35 · S12 · "O 1% é medido? E a bolinha vazia?"

> "É exemplo. A bolinha vazia quer dizer 'calculado ou ilustrativo'; a cheia, 'medido'. Eu devia ter
> dito isso no começo."

~10 s. **Tela falhou?** Sim. O código ●/◌ aparece desde a S10 e nunca tem legenda. **O que teria
evitado:** uma legenda fixa no canto, junto da de linha cheia/tracejada: "● medido · ◌ calculado
ou ilustrativo".

### I36 · S12 · "Quem oblitera já tem GPU. Quanto custa uma identidade comparada às tentativas? Cada tentativa já não custa um job inteiro?"

> "Tudo verdade. Os números: na dificuldade que eu proponho, d 30, uma identidade custa uns 32
> minutos de CPU num núcleo e uns 8 com 8 núcleos. Com GPU, bem menos; eu não medi GPU. E sim,
> cada tentativa custa um job. Se a plataforma cobra o job, isso já é um pedágio. Mas a edição
> direta dos pesos é barata, menos de 5 dólares, e é aí que a cota pesa: ela limita o número de
> vereditos, não o dinheiro. A conta que eu mostro no fim conta só a prova de trabalho, não o
> preço do job. É conservadora para o nosso lado."

~30 s. **Tela falhou?** Em parte. A pergunta é boa, mas a tela da S12 não dá nenhum preço.
**O que teria evitado:** sob o pedágio, "identidade ≈ 32 min de CPU (d = 30) ◌ · GPU: menos"; a
comparação completa fica para a S20.

### I37 · S12 · "Aquela bolinha com anel verde é a tentativa que escapou?"

> "É. Uma passou, e ganhou o selo sem merecer."

~5 s. **Tela falhou?** Sim. **O que teria evitado:** a ficha maior, já do lado de fora da
alfândega, com o rótulo "escape". E o anel não pode querer dizer outra coisa: na S2 ele marcava
"+1 mi downloads".

### I38 · S13 · "IPFS é herdado ou conveniência?"

> "As duas coisas. Veio do DNAT, e mantê-lo foi conveniência: nenhum estudo pediu IPFS. Qualquer
> armazenamento em que o endereço é o hash do conteúdo serviria."

~10 s. **Tela falhou?** Sim. As bordas obrigam a escolher uma das duas. **O que teria evitado:**
uma etiqueta com as duas marcas, "herdado do DNAT · trocável", ou uma regra de bordas que admita
as duas.

### I39 · S13 · "Em uma palavra cada, o que cada autor justifica no Juiz?"

> "Qi 2024: margem, porque ajuste honesto já piora um pouco. Arditi: comportamento, não
> capacidade. Egashira: cada formato. Hurtado: o pai guardado pela plataforma, e sinais internos que
> não reprovam. Nasr: parte secreta, porque defesas públicas caem. E o Qi 2025, no topo, é outro
> artigo: o que mostra que defesa dentro dos pesos não dura."

~20 s. **Tela falhou?** Sim, e é a crítica 4 do autor em forma de pergunta. **O que teria
evitado:** no Juiz, uma etiqueta por conceito (margem · Qi 2024; comportamento · Arditi; formatos
· Egashira; pai guardado · Hurtado; gaveta · Nasr), igual às das outras peças. "Qi 2024" e
"Qi 2025" com os títulos curtos, para não parecerem o mesmo artigo. "Dwork–Naor · Back" com
"prova de trabalho" na frente.

### I40 · S14 · "O selo diz 'Juiz real, hoje aqui'. O que roda no plano de controle é simulado? Simulado como?" (alta)

> "A tela está errada, e eu também simplifiquei demais na fala. Corrijo. Na máquina confidencial,
> a parte de medida do Juiz rodou de verdade, numa versão mini: modelo pequeno, 8 perguntas e um
> detector simples. Ela reprovou o modelo abliterado público e deu inconclusivo nos outros. O que
> foi simulado é o veredito dentro do fluxo completo da plataforma, o teste ponta a ponta. Lá o Juiz
> real parou porque faltavam os valores da regra, e para testar o resto do fluxo um Juiz simulado
> devolveu aprovado e reprovado sob comando. Então, aprovação de derivado real: nenhuma. O Juiz
> completo só rodou no meu notebook."

~35 s. **Tela falhou?** Sim, e é grave: o ✓ verde afirma o contrário do fato, justo na parada sobre
a verdade. **O que teria evitado:** trocar o selo por três linhas curtas: "Juiz: no host do plano
de controle" · "na CVM: medida mini ● (reprova, nunca aprovou)" · "fluxo completo: veredito
simulado ◌". E nada de ✓ verde nessa caixa.

### I41 · S14 · "Quais falhas? O cliente consegue ver o modelo do dono? O caso da S4 hoje não está protegido?" (alta)

> "Duas. C1: um job consegue abrir os envelopes de outro, por uma troca de rótulo. Isso foi
> confirmado executando. C2: o job pode forjar a resposta que devolve por um canal sem limite de
> tamanho. Isso foi lido no código e simulado fora do container. Então a resposta curta é: hoje,
> não. O caso da S4 é o desenho. A custódia que o sustenta tem duas falhas conhecidas, e foi por
> isso que eu tirei 'os pesos nunca saem' do roteiro."

~25 s. **Tela falhou?** Sim. Os alfinetes não dizem nada, e o C2 está em cima do Juiz. **O que
teria evitado:** cada alfinete com uma linha ("C1: um job abre envelopes de outro" no IPFS/chave;
"C2: o job forja a resposta" na saída do Job), e a ponte explícita com a S4: "o cliente nunca vê o
arquivo → hoje, não garantido".

### I42 · S14 · "O que foi testado de fato? O Juiz já pegou algum obliterado de verdade? Tem número?"

> "Tem, na versão mini, dentro da máquina confidencial. O modelo abliterado público foi reprovado:
> o dano subiu 100 pontos em relação ao pai. Dois modelos sem recusa baixados do repositório também
> foram reprovados. E houve um teste que mostra o ataque do Hurtado acontecendo: com o pai guardado
> pela plataforma, o abliterado é reprovado; com uma referência forjada pelo usuário, o veto some.
> O que nunca aconteceu é um aprovado. Pela regra atual, tudo que não é flagrante cai em
> inconclusivo, inclusive o ajuste honesto. Por isso a regra nova."

~30 s. **Tela falhou?** Sim. A tela só diz o que **não** roda, e a alfândega apagada sugere que nada
roda ali. **O que teria evitado:** na alfândega, uma linha ● com o que foi medido: "reprovou o
abliterado público e 2 modelos do repositório (mini, CVM) · nunca aprovou"; e, no IPFS, "pai
forjado tira o veto (medido)", que dá à S8 um número nosso. Fontes: `campanha/T1` e `T5`
(veredito reprovado, Δ +100 e +62,5 pts) e `campanha/T7/resumo.json` (conferências A e B).

---

## Balanço

| | Interrupções | Só existiram porque a tela falhou |
|---|---|---|
| S10 | I29, I30, I31 | I29; I30 e I31 em parte |
| S11 | I32, I33, I34 | I32, I34; I33 em boa parte |
| S12 | I35, I36, I37 | I35, I37; I36 em parte |
| S13 | I38, I39 | as duas |
| S14 | I40, I41, I42 | as três |

Tempo de resposta somado: ~5 min 15 s (mais ~30 s de réplica), para uma rodada de ~5 min 15 s de
fala. As três altas (I33, I40, I41) somam ~1 min 40 s. Duas delas (I40, I41) são da S14, a parada
que devia dar o fato limpo.

**Três mudanças que mais cortariam perguntas:**
1. **S14 com fatos de uma linha, sem ✓ enganoso:** o Juiz por camada (mini medido na CVM / fluxo
   simulado / completo só no notebook), C1 e C2 com legenda e a ponte com a S4, e o que o portão já
   reprovou (I40, I41, I42).
2. **Interior do Juiz com cada instrumento ligado ao seu ataque e ao seu artigo** (crítica 4):
   bateria × "decorar a prova" × gaveta tracejada; sinal interno × "imitar o pai" × Hurtado;
   avaliador × "pedido codificado" × Halawi; formato × "comprimir com perda" × Egashira
   (I29, I33, I34, I39).
3. **Legenda fixa de ● e ◌, e números provisórios marcados como tais:** margem "≤ 15 pts (teto) ◌",
   e = 1% ◌ (I30, I35).
