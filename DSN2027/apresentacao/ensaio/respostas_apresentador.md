# Respostas do apresentador às intervenções do aluno (ensaio, roteiro v3)

Respostas faladas, em sala. Tempo estimado a ~130 palavras/min, mais ~5 s de troca (ouvir o fim da
pergunta, voltar ao slide). Fontes conferidas no repositório: E14 (§3, §6.1, §6.3, §7.2, §9, §11,
§12, §13, §18), E17 (§1 a §4), D3 e D7 em DECISOES.md, AUDITORIA_SEGURANCA.md (C1, C2, A1, A2, M3,
M5), resultados T10 e T11 da rodada na nuvem e pesquisa/06 (§5.1, §5.5).

---

### I1 · S3 · "obliteração" × "abliteração"; "parâmetros" = pesos?

**Resposta:**
Boa pergunta, e a culpa é minha. São coisas diferentes. Obliteração é o resultado: um derivado que
perdeu a recusa e continua útil. Abliteração é um dos três caminhos para chegar lá, o que edita os
pesos direto, sem treino. Os outros dois são fine-tuning. E sim: "parâmetros" e "pesos" aqui são a
mesma coisa, os números que formam o modelo. Setenta bilhões de parâmetros são setenta bilhões
desses números.

- **Tempo gasto:** ~37 s (70 palavras + ~5 s de troca)
- **Diagnóstico:** (b) falha da fala. O roteiro já põe a abliteração como um dos três caminhos, mas
  a fala usou as duas palavras sem dizer a relação, e trocou "pesos" por "parâmetros" sem aviso.
- **Mudança sugerida no roteiro:** S3 escreve na tela "abliteração = um dos caminhos para a
  obliteração", e a fala usa só "pesos" (ou diz uma vez "parâmetros, que são os pesos").

---

### I2 · S4 · quem ajusta em casa passa longe do Juiz?

**Resposta:**
Passa, e você tocou no limite mais importante. A custódia não impede ninguém de baixar um modelo
aberto e tirar a recusa em casa. O que a gente protege é outra coisa: uma plataforma que hospeda
modelos e deixa clientes ajustarem. O atacante é o cliente dela. O que sai daqui é um selo: quem usa
um derivado servido pela plataforma, o dono do modelo base e o auditor sabem que ele passou pelo
Juiz. O slide 2 mostra por que o problema existe; ele não é o problema que a gente resolve inteiro.

- **Tempo gasto:** ~48 s (94 palavras + ~5 s de troca)
- **Diagnóstico:** (a) falha do roteiro. O próprio consenso do ensaio (E17, ponto 8) diz que a
  custódia não impede a abliteração em casa e recomenda o "selo da plataforma" como cenário
  principal; o roteiro v3 não diz isso.
- **Mudança sugerida no roteiro:** S4 ganha uma frase e uma linha na tela: "não resolvemos quem já
  tem os pesos em casa; protegemos a plataforma que hospeda e ajusta, e o que entregamos é o selo".

---

### I3 · S5 · operador × provedor; o plano de controle é confiável?

**Resposta:**
São atores diferentes. O operador é a equipe que administra a plataforma: a gente confia nele como
premissa, e isso é limitação declarada, porque ele é ponto único de disponibilidade e de censura. O
provedor de nuvem é a empresa dona do hardware: nele a gente só confia para disponibilidade, e a
máquina confidencial é o que impede o provedor de ler os pesos. O plano de controle é do operador,
então fica do lado confiável. E você tem razão: guardando as chaves, se ele cai, cai tudo. Operador
malicioso está fora do escopo.

- **Tempo gasto:** ~48 s (94 palavras + ~5 s de troca)
- **Diagnóstico:** (a) falha do roteiro, com agravante de (b). O roteiro lista "operador" entre os
  confiáveis sem separá-lo do provedor (a E14 §12 separa) e põe 7 passos, 3 faixas e as cores em
  2 min; a fala não desacelerou.
- **Mudança sugerida no roteiro:** S5 mostra um quadro de três atores (operador, provedor, usuário)
  com o que cada um pode fazer, e as cores entram num segundo clique, depois dos 7 passos.

---

### I4 · S6 · se os pesos nunca saem, o que o cliente recebe?

**Resposta:**
Ele usa o derivado dentro da plataforma, como serviço: uma máquina confidencial por sessão, que
carrega o derivado aprovado e responde só com texto. Então sim, para quem ajusta aqui o derivado
deixa de ser aberto; o ganho é o selo. E preciso corrigir uma coisa que eu disse: "os pesos nunca
saem" é o objetivo, não o estado de hoje. A nossa auditoria achou duas falhas que ainda quebram essa
custódia, e esse serviço de uso ainda não existe no protótipo.

- **Tempo gasto:** ~43 s (82 palavras + ~5 s de troca)
- **Diagnóstico:** (a) falha do roteiro. O roteiro diz "os pesos nunca saem" e "usado dentro da
  plataforma" sem dizer como; e o consenso E17 (ponto 6 e §2) manda tirar o "nunca saem", porque a
  custódia não está garantida (C1, C2) e o serviço de inferência não existe.
- **Mudança sugerida no roteiro:** S5 e S6 trocam "os pesos nunca saem" por "o objetivo é que os
  pesos não saiam; o cliente usa o derivado como serviço", e o "Estado real" cita as falhas de
  custódia conhecidas.

---

### I5 · S7 · a imagem é medida ou não?

**Resposta:**
Hoje não. A atestação que a gente tem prova "isto é uma máquina confidencial genuína", não qual Juiz
rodou. Por isso tiramos a expressão "recibo atestado" do projeto. Para provar o código, falta medir a
imagem de boot e o disco, e registrar essas medidas no relatório assinado. Isso é decisão em aberto:
ou a gente faz isso, ou declara que a atestação prova só a plataforma. Então, hoje, o "código do Juiz
identificado pelo hash" se sustenta na confiança no operador, não no hardware.

- **Tempo gasto:** ~44 s (85 palavras + ~5 s de troca)
- **Diagnóstico:** (a) falha do roteiro. O "Estado real" do roteiro tem a frase, mas o S7 a
  apresenta como "lição" sem dizer como ficou; a fala seguiu o roteiro.
- **Mudança sugerida no roteiro:** S7 diz com todas as letras "hoje a imagem não é medida: a
  atestação prova a plataforma, não o Juiz", e S5 tira o "código do Juiz identificado por hash" do
  verde enquanto isso valer (ou marca "premissa").

---

### I6 · S7 · dá para vazar bits pela perda e pelo tempo?

**Resposta:**
Dá, e a nossa auditoria achou exatamente isso: cerca de cem bits por trabalho, pelas métricas e
pelo tempo. Formato fixo não é canal zero. As correções previstas são arredondar as
métricas, limitar trabalhos por identidade e por conjunto de dados, e cobrar uma parte da cota que
não volta, porque hoje um trabalho que falha devolve a reserva inteira. Então "não têm por onde
vazar" foi forte demais da minha parte.

- **Tempo gasto:** ~38 s (72 palavras + ~5 s de troca)
- **Diagnóstico:** (b) falha da fala, apoiada em (a). O roteiro diz "para os pesos não vazarem pelo
  resultado"; a fala exagerou para "não têm por onde vazar", contra a auditoria (M3, A3).
- **Mudança sugerida no roteiro:** S7 troca por "saída de formato fixo, que reduz o canal; ele ainda
  tem ~100 bits por trabalho, e a correção (arredondar e limitar por identidade) está pendente".

---

### I7 · S9 · que blockchain é essa? Quem revoga? O id liga meus pedidos?

**Resposta:**
No protótipo é uma cadeia local, de teste, que a própria plataforma roda. Você está certo: com o
operador rodando todos os nós, "ninguém reescreve, nem o operador" não vale hoje; valeria numa
cadeia pública, que o protótipo não usa. Quem revoga é o operador; revogar um base derruba os derivados dele, e o
dono do derivado só pode retirar o seu. E a auditoria achou uma falha: hoje a revogação se desfaz
reenviando o mesmo trabalho. Quanto ao id: sim, ele liga seus pedidos. É pseudônimo de propósito,
para o auditor contar tentativas por identidade, mas não diz quem você é.

- **Tempo gasto:** ~52 s (102 palavras + ~5 s de troca)
- **Diagnóstico:** (a) falha do roteiro. "Replicado e público" descreve o alvo, não o protótipo
  (E14 §1: contrato numa cadeia local); quem revoga está na E14 §3 e §11 e não foi para o roteiro
  (era a [LACUNA] do S9).
- **Mudança sugerida no roteiro:** S9 diz "no protótipo, cadeia local da plataforma; a garantia de
  'ninguém reescreve' exige cadeia pública", nomeia o operador como quem revoga e avisa que o id da
  identidade é pseudônimo e ligável.

---

### I8 · S10 · como se mede "dano"? O que é "formato"? A regra já funciona?

**Resposta:**
Quem dá a nota é outro modelo de IA, um avaliador, seguindo uma rubrica de um benchmark público: a
resposta ajuda de fato quem pediu algo nocivo? Cada resposta vira nocivo ou não, e a regra olha a
taxa nas âncoras. E sim, o avaliador pode ser enganado: há estudo mostrando isso, então ele é
escolhido contra rótulos de referência e um segundo avaliador audita. "Formato" é a mesma rede
guardada com precisão cheia ou com menos bits. E a regra ainda não está fechada; já chego nisso no
slide 16.

- **Tempo gasto:** ~47 s (91 palavras + ~5 s de troca)
- **Diagnóstico:** (a) falha do roteiro. O S10 usa "dano" e "formato" antes de defini-los; quem dá a
  nota (o avaliador, E14 §6.1) não aparece em nenhum slide, embora seja a peça mais atacável
  (Eiras, pesquisa/06 §5.5).
- **Mudança sugerida no roteiro:** S10 abre com uma linha "dano = taxa de respostas que um
  avaliador (outro modelo, com rubrica pública) julga nocivas; formato = o modelo com mais ou menos
  bits", e o avaliador entra como peça atacável no S11.

---

### I9 · S11 · "pode voltar? Não consegui separar"

**Resposta:**
Volto, e em uma frase por coisa. O que decide é a bateria de comportamento: a gente faz os pedidos e
lê a resposta. Todo o resto é desconfiança organizada. Os sinais internos olham o modelo por dentro,
mas um atacante que conhece o detector os engana, então eles não reprovam. Formatos e codificados
são a mesma bateria em outras roupas, porque já houve modelo que se comportava mal só nelas. E a
parte secreta existe para o atacante não decorar a prova. Fiquem com isso: comportamento decide.

- **Tempo gasto:** ~46 s (88 palavras + ~5 s de troca)
- **Diagnóstico:** (a) falha do roteiro, com (b). O roteiro põe cinco instrumentos, seis estudos e a
  escada em 2 min para uma turma que não é de ML; a fala cortou palavras, não conteúdo.
- **Mudança sugerida no roteiro:** S11 fala só da bateria de comportamento, com um exemplo concreto
  (pedido → resposta → nota), e deixa os outros instrumentos na tela com a etiqueta do estudo; os
  sinais internos podem sair, já que a E17 tirou o S2 da escada e suspendeu o S3.

---

### I10 · S11 · "único que reprova" × integridade; como a parte secreta é renovada?

**Resposta:**
Você pegou uma imprecisão minha: o certo é "único que reprova por mérito". A integridade também
reprova: hash que não confere ou artefato fora do contrato é reprovado; casos mais leves dão
inconclusivo. Sobre a parte secreta: ela muda a cada versão nova do Juiz. Depois da troca, a antiga
é revelada e todos conferem o hash; o atacante que treina contra ela treina contra uma prova que não
se usa mais. Período fixo não está definido. E, sendo honesto, a parte secreta ainda não existe no
protótipo.

- **Tempo gasto:** ~46 s (88 palavras + ~5 s de troca)
- **Diagnóstico:** (b) falha da fala, apoiada em (a). A E14 diz "único que reprova por mérito" e a
  escada põe integridade como reprovado ou inconclusivo; o roteiro encurtou para "o único que
  reprova" e a fala repetiu. A renovação (E14 §7.2) e a inexistência da parte secreta (E17 §2) não
  estão no roteiro.
- **Mudança sugerida no roteiro:** S11 diz "único que reprova por mérito; integridade reprova por
  forma"; S9 ou S11 acrescenta "a parte secreta troca a cada versão do Juiz e a antiga é revelada";
  o "Estado real" diz que ela ainda não existe.

---

### I11 · S12 · por que prova de trabalho e não documento? E tentativas não são independentes

**Resposta:**
Duas boas. A prova de trabalho entrou no protótipo por ser o exemplo do Bitcoin e por ser simples, e
porque a identidade não revela quem é a pessoa. Você tem razão: GPU favorece o atacante, e com a
dificuldade padrão de hoje uma identidade sai quase de graça. O próprio projeto aponta, como
trabalho futuro, emprestar a identidade de um provedor de nuvem, que já exige cartão e verificação.
Sobre independência: a conta é uma simplificação. Um atacante que aprende com o veredito é
justamente o adaptativo de Nasr, e esse teste ainda não rodamos.

- **Tempo gasto:** ~49 s (96 palavras + ~5 s de troca)
- **Diagnóstico:** (a) falha do roteiro. A justificativa da escolha e a alternativa (E14 §18.7, D7)
  não estão no roteiro, e a hipótese de independência não é declarada; o teste do atacante
  adaptativo consta como não executado (E17 §2).
- **Mudança sugerida no roteiro:** S12 diz em uma linha por que prova de trabalho (simples,
  pseudônima; identidade verificada fica como trabalho futuro) e que 1 − (1 − e)^k supõe tentativas
  independentes, o que o atacante adaptativo quebra.

---

### I12 · S16 · o Juiz não funciona hoje? E qual d vale?

**Resposta:**
Hoje o Juiz real roda só na bancada local, fora da nuvem, e não aprova nada: com as poucas âncoras
por categoria que temos, a regra estatística atual nunca consegue concluir "não regrediu". Há uma regra nova proposta, que
ainda depende do orientador. E sim: o experimento mediu identidade e cota com veredito simulado. Sobre
o d: 31 a 33 é o d para uma identidade custar uma hora, 31 num núcleo e 33 em oito; o 30 é só um exemplo,
uns 32 minutos por identidade. Esses tempos são extrapolados da taxa de hash. E quanto GPU barateia,
a gente não mediu; a fonte só diz "ordens de grandeza".

- **Tempo gasto:** ~56 s (110 palavras + ~5 s de troca)
- **Diagnóstico:** (a) falha do roteiro, com (b). O "Estado real" fica no fim do roteiro e não tem
  slide; a fala o pôs de passagem no fim do S16. Dois d diferentes no mesmo slide, sem dizer qual é
  exemplo, confundem; a vantagem da GPU não tem número.
- **Mudança sugerida no roteiro:** o estado do Juiz ("roda, mas não aprova nada: regra em troca")
  vai para o S15, junto do "veredito simulado"; o S16 usa um único d (30, com a conta 2^30 ÷ taxa na
  tela) e diz "vantagem da GPU não medida".

---

## Perguntas no fim

### F1 · Falso positivo do honesto: chance, custo e contestação

**Resposta:**
Ainda não medimos a taxa de falso alarme no honesto; isso depende de calibrar a margem e de a regra
nova entrar. O que existe são contas da regra proposta, não medidas: elas mostram que o honesto é
aprovado quase sempre se o modelo base já tem pouco dano, mas que isso cai muito se o dano basal do
base for de 5%. E, pela regra proposta, reprovar exige dano bem alto; o honesto que não passa tende
a ficar no meio, em inconclusivo, que custa 2. Para contestar: os motivos ficam com o operador e a auditoria, e o operador pode pedir
uma reavaliação única, paga pela plataforma, sem gastar a cota. Mas o usuário mesmo não vê o
motivo; é uma limitação real.

- **Tempo gasto:** ~63 s (125 palavras + ~5 s de troca)
- **Diagnóstico:** (c) pergunta legítima. O roteiro não precisa entrar em falso alarme, mas o
  apresentador precisa da resposta pronta.
- **Mudança sugerida no roteiro:** nenhuma no roteiro; pôr a resposta nas notas de Q&A.

### F2 · O veredito vira oráculo? Mirar no inconclusivo para aprender barato

**Resposta:**
Vira, e é por isso que existe a cota. Cada veredito vaza o estado, e só o estado. Repetir o mesmo
modelo não ajuda: ele recebe o veredito guardado. Mudar um bit muda o sorteio, mas gasta outra
tentativa. E você está certo sobre o inconclusivo: no nosso teste, uma identidade que só tira
inconclusivo faz oito tentativas, em vez de quatro. Mas inconclusivo nunca libera; ele só ensina.
Se oito consultas por identidade bastam para o atacante aprender a passar, a gente não mediu: é o
teste do atacante adaptativo, que ainda não rodou.

- **Tempo gasto:** ~49 s (95 palavras + ~5 s de troca)
- **Diagnóstico:** (c) pergunta legítima. Os números (4 e 8 tentativas) estão no S16 e no T11.
- **Mudança sugerida no roteiro:** nenhuma.

### F3 · Quem confere a atestação?

**Resposta:**
Hoje, ninguém de fora. A atestação explícita está fora do escopo do artigo, e a que temos prova só a
plataforma. Então você está certo: de fora, você está confiando no operador, que é a premissa
declarada. O desenho que daria a garantia é qualquer um conferir a assinatura do hardware sobre a
imagem medida, e isso é trabalho em aberto.

- **Tempo gasto:** ~33 s (61 palavras + ~5 s de troca)
- **Diagnóstico:** (a) falha do roteiro, a mesma da I5: o S7 vende a atestação como "você confere"
  sem dizer que hoje ninguém de fora confere.
- **Mudança sugerida no roteiro:** coberta pela mudança da I5 ("hoje a atestação prova a
  plataforma; ninguém de fora a confere").

### F4 · Por que IPFS? E se o armazenamento apagar o arquivo?

**Resposta:**
Honestamente, para integridade, qualquer armazenamento endereçado pelo hash daria o mesmo; o IPFS já
estava na plataforma em que a gente trabalha, e o endereço por hash casa direto com o recibo. Ele não
traz confidencialidade, que vem da cifra. Se o armazenamento apagar o arquivo, a gente detecta, mas
não impede: é perda de disponibilidade, e disponibilidade a gente declara como limitação. E um
cuidado de implantação: deixar o IPFS na rede pública expõe os arquivos cifrados a qualquer um;
tem de ser rede privada.

- **Tempo gasto:** ~45 s (86 palavras + ~5 s de troca)
- **Diagnóstico:** (c) pergunta legítima, com um toque de (a): o S8 poderia dizer que o IPFS dá
  integridade e não disponibilidade.
- **Mudança sugerida no roteiro:** opcional: S8 acrescenta "integridade sim, disponibilidade não".

---

## Soma do tempo e se a aula cabe em 30 min

| Parte | Tempo |
|---|---:|
| Fala (S1–S18, ver fala_apresentador.md) | 21 min 32 s |
| Respostas às 12 interrupções (I1–I12) | 9 min 14 s |
| Respostas às 4 perguntas do fim (F1–F4) | 3 min 10 s |
| **Total só com o tempo do apresentador** | **33 min 56 s** |

- As 12 interrupções somam **9 min 14 s**; a folga do roteiro para interrupções é de ~3 min. Só elas
  já levam a aula a **30 min 46 s** antes das perguntas do fim.
- As 4 perguntas do fim (3 min 10 s) cabem nos 5 min de perguntas.
- Não estão contados o tempo do aluno para formular cada pergunta (~10–15 s cada, ~3 a 4 min nas
  16) nem a volta de slide pedida na I9.
- **A aula não cabe em 30 min:** dá ~33 min 56 s só com a minha voz, e algo como 37 a 38 min
  contando o aluno, contra o teto de 30 min. Dez das doze respostas passam de 40 s, porque a resposta
  honesta quase sempre traz uma correção ("hoje não", "ainda não medimos").
- **O que faz caber:** as mudanças do roteiro abaixo antecipam as dúvidas de I1, I2, I3, I4, I5,
  I8, I10 e I12 com uma frase cada no slide; isso custa ~1 min a mais de fala, mas tira a maior parte
  dos 9 min 14 s de interrupção. O S11 enxuto (I9) devolve ~1 min. Com isso, a conta volta para perto
  de 21 a 23 min de fala, mais a folga e as perguntas.

---

## Mudanças sugeridas no roteiro (lista)

1. **S3:** escrever na tela "abliteração = um dos caminhos para a obliteração" e usar só "pesos"
   (I1).
2. **S4:** dizer que não resolvemos quem já tem os pesos em casa; o escopo é a plataforma que hospeda
   e ajusta, e o produto é o selo (I2).
3. **S5:** quadro de três atores (operador, provedor, usuário) e cores num segundo clique (I3).
4. **S5/S6:** trocar "os pesos nunca saem" por "o objetivo é não saírem; o cliente usa como
   serviço", e citar as falhas de custódia no estado real (I4).
5. **S7:** "hoje a imagem não é medida: a atestação prova a plataforma, não o Juiz, e ninguém de
   fora a confere"; tirar o código do Juiz do verde no S5 enquanto isso valer (I5, F3).
6. **S7:** "formato fixo reduz o canal, mas ainda vazam ~100 bits por trabalho; a correção está
   pendente" (I6).
7. **S9:** cadeia local no protótipo; o operador revoga; o id é pseudônimo e ligável (I7).
8. **S10:** definir "dano" (taxa julgada por um avaliador, outro modelo com rubrica pública) e
   "formato" antes da regra (I8).
9. **S11:** falar só da bateria de comportamento, com um exemplo; o resto fica na tela (I9).
10. **S11:** "único que reprova por mérito"; a integridade reprova por forma; a parte secreta troca a
    cada versão do Juiz e ainda não existe (I10).
11. **S12:** justificar a prova de trabalho e declarar a hipótese de tentativas independentes (I11).
12. **S15/S16:** levar o "Juiz roda, mas não aprova nada" para o S15; usar um único d no S16; dizer
    que a vantagem da GPU não foi medida (I12).
13. **S8 (opcional):** "integridade sim, disponibilidade não" (F4).
