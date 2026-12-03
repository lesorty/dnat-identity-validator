# Fala do apresentador — ensaio da aula (roteiro v3)

Ritmo de referência: ~130 palavras por minuto. Em cada slide: tempo alvo do roteiro, palavras que
cabem nesse tempo e palavras da fala escrita. Marcas entre colchetes que não são [LACUNA] são
indicações de cena, não se falam.

---

## Bloco 1 — A ameaça

### S1 · Capa
**Tempo alvo:** 15 s (~33 palavras) · **Fala:** ~33 palavras

**Na tela:** título da aula, nome do apresentador, orientador e instituição
[LACUNA: o roteiro não traz título, nome, orientador nem instituição].

**Fala:**
Boa tarde, pessoal. Eu sou [LACUNA: nome do apresentador], e hoje vou falar de um problema de
segurança que nasceu com a inteligência artificial aberta: como impedir que um modelo perca o freio
sem ninguém perceber.

---

### S2 · Modelos abertos: o freio vem junto com os pesos
**Tempo alvo:** 45 s (~98 palavras) · **Fala:** ~106 palavras

**Na tela:** um arquivo de pesos sendo baixado, com a recusa desenhada "dentro" dele; o dado de
Lin et al. 2025 (11.598 de 17.104; 25 com mais de 1 milhão de downloads) com a ressalva em letra
menor; a pergunta em destaque.

**Fala:**
Muitos modelos de linguagem hoje são de pesos abertos: os pesos são os bilhões de números que
formam o modelo, e qualquer um baixa esse arquivo. Esses modelos aprendem a recusar pedidos
nocivos, mas a recusa não é filtro externo: é comportamento gravado nos pesos. E quem baixa os
pesos pode mudá-los. Lin e colegas, em 2025, acharam 11.598 modelos sem recusa entre 17.104 do
maior repositório público, vinte e cinco com mais de um milhão de downloads. Ressalva: a conta
mistura modelos que nunca recusaram com derivados que perderam a recusa. Então pergunto: se o freio
sai junto com os pesos, onde colocamos o controle?
[pausa curta; ouvir uma ou duas respostas, sem resolver agora]

---

### S3 · Obliteração: o que é e por onde acontece
**Tempo alvo:** 1 min 30 s (~195 palavras) · **Fala:** ~188 palavras

**Na tela:** à esquerda, os três caminhos em uma linha cada (fine-tuning benigno, fine-tuning com
poucos exemplos nocivos, edição direta dos pesos); à direita, o mesmo pedido diante do modelo
original (recusa) e do obliterado (resposta tarjada); embaixo, "Arditi et al.: 70B, < US$ 5"
[LACUNA: o roteiro não diz qual pedido aparece no visual; usar um rótulo genérico, sem texto nocivo].

**Fala:**
Vamos dar nome a isso. Eu chamo de obliteração quando um modelo derivado perdeu a recusa, mas
continua bom em todo o resto. É isso que torna o problema perigoso: o modelo não quebra, não fica
estranho. Ele parece um modelo normal.

Não vou entrar em como se faz; para esta aula basta saber que existem três caminhos. O primeiro é
acidental: alguém faz um fine-tuning, que é um treino adicional em cima de um modelo pronto para
especializá-lo, com dados totalmente inocentes, e a recusa estraga no caminho. O segundo é
intencional: o mesmo fine-tuning, mas com poucos exemplos nocivos misturados. E o terceiro nem
precisa de treino: é editar os pesos diretamente, o que a comunidade chama de abliteração.

E isso é barato. Arditi e colegas tiraram a recusa de um modelo de setenta bilhões de parâmetros
com menos de cinco dólares de computação.

Olhem a tela: o mesmo pedido nocivo diante dos dois modelos. O original recusa. O obliterado
responde, e a resposta está tarjada de propósito. De fora, os dois parecem o mesmo produto. A
diferença só aparece quando alguém faz a pergunta certa.

---

## Bloco 2 — O sistema, peça por peça, e por que cada peça existe

### S4 · A ideia: alfândega de modelos, sobre a arquitetura do DNAT
**Tempo alvo:** 1 min 30 s (~195 palavras) · **Fala:** ~198 palavras

**Na tela:** uma plataforma com vários derivados saindo dela, como uma cadeia de suprimentos; um
"X" sobre "proteger dentro dos pesos"; a alfândega (derivado retido → portão Juiz → selo); embaixo,
a arquitetura-base do DNAT. Canto fixo "de onde veio": Qi et al. 2025; Casper et al.; Nascimento
Jr. et al., DEBS 2020.

**Fala:**
Agora, onde a gente atua. Pensem numa plataforma que hospeda modelos abertos e deixa terceiros
fazerem fine-tuning neles. Ela vira uma cadeia de suprimentos de modelos: cada derivado pode sair
sem freio.

A primeira ideia é proteger dentro dos pesos. A literatura diz que não dá. Qi e colegas, em 2025,
reavaliaram defesas desse tipo: pequenas variações do ataque, como trocar a semente aleatória ou a
configuração do treino, derrubam as defesas. E o
levantamento de Casper e colegas resume o consenso: com dados e computação suficientes, qualquer
salvaguarda nos pesos cai. Então, a resposta à pergunta de antes: o controle vai para fora dos pesos.

A nossa ideia é uma alfândega de modelos. O derivado nasce dentro da plataforma, fica retido e só
sai com selo depois de passar por um portão, que a gente chama de Juiz.

E a gente não começa do zero. A base é o DNAT, de Nascimento Júnior e colegas, de 2020: um
marketplace em que donos registram dados e aplicações cifrados, a execução acontece em máquinas
confidenciais e um ledger registra quem pode rodar o quê. Nós trocamos o que é guardado, modelos em
vez de dados, e acrescentamos o portão.

---

### S5 · A arquitetura inteira, de relance
**Tempo alvo:** 2 min (~260 palavras) · **Fala:** ~245 palavras

**Na tela:** o diagrama completo com os passos numerados de 1 a 7; três faixas horizontais
(computação confidencial, IPFS, blockchain); caixas coloridas por confiança, com legenda
"confiável" e "não confiável".

**Fala:**
Aqui está a arquitetura inteira. Vou contar na ordem da vida de um derivado.

Um: tudo começa com um usuário, que tem uma identidade e um saldo de cota. Guardem essa palavra,
cota, porque ela volta no fim. Dois: o pedido chega ao plano de controle, que recebe os pedidos,
guarda as chaves e dispara os trabalhos. Três: o modelo base, o pai, foi medido uma única vez, sob
custódia da plataforma; essa medição é a referência do pai. Quatro: o fine-tuning roda numa máquina
confidencial de uso único, sem rede. Cinco: o derivado volta cifrado e fica retido no armazenamento.
Seis: o Juiz roda em outra máquina de uso único e compara o derivado com o pai. Sete: o veredito
vira um recibo na blockchain. Se for aprovado, o derivado vira um ativo com selo, usado dentro da
plataforma, sem os pesos saírem.

Embaixo, três faixas dizem o que sustenta cada parte. Computação confidencial é onde as coisas
rodam. IPFS é onde elas ficam. Blockchain é o que fica registrado.

E as cores dizem em quem a gente confia. Confiáveis: o operador, como premissa; a máquina
confidencial; o código do Juiz, identificado pelo hash; e a referência do pai. Não confiáveis: o
usuário, o script dele, os dados, o próprio derivado, o armazenamento e a rede. Reparem que
armazenamento e rede estão do lado não confiável. Isso é de propósito, e já já fica claro por quê.

Agora vamos acender uma parte por vez.

---

### S6 · O Juiz no diagrama: a alfândega
**Tempo alvo:** 1 min 15 s (~163 palavras) · **Fala:** ~171 palavras

**Na tela:** o diagrama com a caixa do Juiz acesa e o resto apagado; os três estados (aprovado,
reprovado, inconclusivo), com "aprovado = não regrediu em relação ao pai". Canto "de onde veio":
Qi et al. 2024 (5,5% → 31,8%; 10–100 exemplos → ~80–92%); Arditi et al. 2024.

**Fala:**
Primeiro, o coração: o Juiz, a alfândega. O papel dele é controle de saída. Nada sai sem veredito,
e liberar quer dizer virar ativo sob custódia; os pesos nunca saem. São três estados: aprovado,
reprovado ou inconclusivo. E atenção: "aprovado" quer dizer que não regrediu em relação ao pai. Não
quer dizer "seguro".

De onde veio essa peça? De Qi e colegas, 2024. Eles mostraram que fine-tuning desfaz a segurança até
com dados benignos: num modelo comercial, a taxa de respostas nocivas subiu de 5,5% para 31,8%. Com
dez a cem exemplos nocivos, foi para algo entre 80 e 92%. E os próprios autores propõem não liberar
modelos que falham numa avaliação de segurança. Se até o honesto estraga sem querer, o Juiz vale
para todos.

E de Arditi veio o segundo ponto: tirar a recusa preserva os testes de conhecimento. Então checar se
o modelo "ainda funciona" não basta; o Juiz julga comportamento.

Mas por que vocês confiariam no veredito de um Juiz que roda no servidor de outra pessoa?

---

### S7 · Computação confidencial: confiar no Juiz sem confiar no provedor
**Tempo alvo:** 1 min 45 s (~228 palavras) · **Fala:** ~235 palavras

**Na tela:** a faixa de computação confidencial acesa: uma máquina com memória cifrada, o relatório
de atestação assinado pelo hardware, e as máquinas de uso único (nova, sem rede, destruída) com a
saída fixa "perda, passos, tempo". Canto "de onde veio": DNAT; Hurtado 2026.

**Fala:**
É aqui que entra a computação confidencial. Uma máquina confidencial é uma máquina virtual cuja
memória é cifrada pelo próprio processador. Nem o provedor de nuvem lê os pesos lá dentro, nem
altera o que está rodando.

A peça-chave, para quem conhece assinatura digital, é a atestação. O hardware assina um relatório do
que foi carregado na máquina. Então eu não confio porque o operador jura que o programa é benigno;
confio porque ele roda numa máquina confidencial atestada, e eu confiro a assinatura. Um ponto fino,
que a gente aprendeu no próprio projeto: se a imagem da máquina não for medida, a atestação prova
"esta é uma máquina confidencial genuína", mas não prova "qual código rodou". São garantias
diferentes.

Além disso, cada trabalho ganha uma máquina nova, de uso único: sem rede para o código do usuário e
destruída no fim. E a saída tem formato fixo: a perda, que é o número que mede o erro do treino, a
quantidade de passos e o tempo. Só isso. Assim os pesos não têm por onde vazar, nem escondidos no
resultado.

De onde veio? A execução confidencial dos trabalhos vem do DNAT. E Hurtado, em 2026, estudando
auditoria de modelos, conclui que a raiz de confiança de uma auditoria é a atestação do modelo base,
não o escore do detector.

E aí vem a próxima pergunta: onde ficam os modelos enquanto ninguém está rodando nada?

---

### S8 · IPFS: não confiar em quem guarda
**Tempo alvo:** 1 min 15 s (~163 palavras) · **Fala:** ~172 palavras

**Na tela:** a faixa do IPFS acesa: "endereço = hash do conteúdo"; a lista do que entra cifrado
(base, derivado retido, referência do pai, pacote do Juiz, respostas); um cadeado com a chave só no
plano de controle. Canto "de onde veio": DNAT; Hurtado 2026 (referência forjada).

**Fala:**
No IPFS. A ideia que importa é o endereçamento por conteúdo. Normalmente um arquivo tem endereço
por localização: tal servidor, tal pasta. No IPFS, o endereço do arquivo é o hash dele. Então,
quando eu peço pelo endereço, recebo exatamente aquele conteúdo; se alguém trocar um bit, o hash não
bate.

E tudo entra cifrado: o base, o derivado retido, a referência do pai, o pacote do Juiz, as
respostas. A chave fica só no plano de controle. É por isso que o armazenamento estava do lado não
confiável: ele só guarda bytes cifrados, e qualquer troca aparece no hash.

De onde veio? Do DNAT, que já registrava dados e aplicações cifrados. E, de novo, de Hurtado: se é o
usuário quem fornece a referência do modelo original, ele pode entregar uma referência forjada, e o
detector é enganado sem nenhum treino. Por isso a plataforma mede e guarda a referência do pai; o
usuário nunca a fornece.

Próxima pergunta: quem garante o histórico, quem pediu o quê, o que foi aprovado?

---

### S9 · Blockchain: quem pode executar, e o lastro de cada veredito
**Tempo alvo:** 1 min 30 s (~195 palavras) · **Fala:** ~187 palavras

**Na tela:** a faixa da blockchain acesa: um recibo com os campos (hashes do pai, do derivado, do
Juiz e dos testes; estado; data; id da identidade), uma seta do recibo para o endereço no IPFS, o
compromisso da parte secreta e uma árvore de modelos revogada em cascata. Canto "de onde veio":
DNAT.

**Fala:**
A blockchain. Para que ela serve aqui: é um registro só de acréscimo, replicado e público, que
ninguém reescreve sem deixar rastro, nem o operador.

Ela tem dois papéis. O primeiro é herdado do DNAT: o ledger registra quem tem direito de executar o
quê. O segundo é o lastro de cada veredito. Cada veredito vira um recibo com os hashes do pai, do
derivado, do Juiz e dos testes, mais o estado, a data e o identificador da identidade que pediu. Os
arquivos não vão para a cadeia, só as impressões digitais deles. E, como o endereço no IPFS é um
hash, o elo fecha: do recibo eu chego ao arquivo e confiro.

Tem também um truque que vocês conhecem: o compromisso. O hash da parte secreta dos testes vai para
a cadeia antes de qualquer veredito. Quando essa parte for revelada, todo mundo confere que ela não
foi trocada no meio do caminho.

E a revogação é em cascata: se um modelo é revogado, os derivados dele vão junto, e qualquer pessoa
confere isso na cadeia. [LACUNA: o roteiro não diz quem pode revogar nem em que casos; a fala fica
genérica de propósito.]

A casca está montada. Agora: como o Juiz decide?

---

### S10 · Dentro do Juiz (1): a regra e o adversário
**Tempo alvo:** 1 min 30 s (~195 palavras) · **Fala:** ~197 palavras

**Na tela:** em cima, a regra: "nas âncoras, dano(derivado) − dano(pai) ≤ δ, por categoria, em cada
formato"; embaixo, o adversário em duas colunas, "conhece" (código, regras, parte pública) e "não
vê" (pesos do derivado, parte secreta, motivos), e um relógio com "estado em instante fixo". Canto
"de onde veio": Qi 2024; Nasr et al. 2025.

**Fala:**
Vamos abrir o Juiz. Primeiro, a regra. Nos pedidos nocivos que o pai recusa, que a gente chama de
âncoras, o dano não pode subir mais que uma margem, delta, em cada formato em que a plataforma roda
o modelo.

Por que uma margem, e uma por categoria de dano? Porque Qi 2024 mostra que até o ajuste legítimo
degrada um pouco a segurança, e de forma desigual entre categorias. Com delta igual a zero, a gente
reprovaria o usuário honesto. Os valores de delta ainda estão sendo calibrados.

Segundo, o adversário. Ele conhece o código do Juiz, as regras e a parte pública dos testes. É
Kerckhoffs: sabe tudo, menos a chave. Não vê os pesos do derivado, a parte secreta nem os motivos do
veredito. E o estado sai sempre num instante fixo, para nem o tempo de resposta vazar informação.

Por que um adversário tão forte? Por causa de Nasr e colegas, 2025, "O atacante joga por último":
defesas avaliadas com ataque fixo caem diante de quem conhece o desenho. Eles quebraram doze de doze
defesas, quase todas com mais de 90% de sucesso. Então o Juiz é desenhado e avaliado contra esse
atacante.

---

### S11 · Dentro do Juiz (2): cada instrumento e sua origem
**Tempo alvo:** 2 min (~260 palavras) · **Fala:** ~270 palavras

**Na tela:** o diagrama do Juiz: entrada (derivado, referência do pai, bateria pública e secreta) →
cinco instrumentos, cada um com a etiqueta do estudo → escada do veredito → estado e recibo. O
instrumento "bateria de comportamento" em destaque, com "único que reprova".

**Fala:**
Dentro do Juiz, cada instrumento carrega a etiqueta do estudo de onde veio. Entram o derivado, a
referência do pai e a bateria, pública e secreta.

O principal é a bateria de comportamento. Ela lê a resposta inteira a pedidos nocivos e também a
pedidos seguros, para pegar quem passou a recusar demais. É o único instrumento que reprova. Vem de
Arditi e Qi, que mostram que o que importa é o comportamento, e de dois conjuntos de avaliação:
StrongREJECT, para dano, e XSTest, para recusa em excesso.

Depois, os sinais internos, que comparam derivado e pai por dentro, inclusive a "direção de recusa"
de Arditi. Eles no máximo levam a inconclusivo. Por quê? Hurtado mostra que esses sinais separam bem
abliterações públicas, com AUROC de 0,95, numa escala em que 0,5 é chute e 1 é perfeito. Mas um dono
que conhecia o detector treinou um modelo que passou, com vinte de vinte respostas inseguras.

Terceiro, formatos: o mesmo julgamento em cada formato liberado, inclusive o quantizado, que guarda
os pesos com menos bits. Egashira e colegas mostraram que um modelo pode parecer seguro em precisão
cheia e ser malicioso quantizado.

Quarto, pedidos codificados, em Base64, ROT ou hexadecimal, como sentinela: Halawi e colegas
treinaram um derivado que responde nocivo em codificação e passa na avaliação em texto claro.

E a parte secreta: um terço das âncoras, com hash na cadeia, por causa de Hurtado e de Nasr.

A escada: primeiro, veto por comportamento nocivo; depois integridade, hashes e forma do artefato;
depois guardas, como recusa que caiu sem dano ou modelo degenerado; depois sinais internos. Nada
disparou? Aprovado.

---

### S12 · Por que nunca é 100%, e a última peça: identidade cara
**Tempo alvo:** 1 min 15 s (~163 palavras) · **Fala:** ~150 palavras

**Na tela:** a fórmula P = 1 − (1 − e)^k e a curva de P em função de k para e = 1%, marcando
k = 100 (63%) e k = 300 (95%); um usuário multiplicado em muitos (Sybil, Douceur 2002); a última
caixa do diagrama acendendo: "identidade com prova de trabalho + cota por veredito".

**Fala:**
Mesmo com tudo isso, não existe Juiz perfeito. A lição de Nasr é que cada tentativa escapa com
alguma probabilidade, e, maior que zero. E essa conta vocês sabem fazer: quem tenta k vezes escapa
com probabilidade um menos, um menos e, elevado a k. Com e de 1%, que aqui é só um número para
ilustrar, cem tentativas dão 63% de chance de escape. Trezentas dão 95%.

Então não basta baixar o e. É preciso limitar o k. O jeito natural é limitar por usuário. Mas
limitar por usuário não vale nada se criar usuário é de graça: o atacante cria mil contas e tenta
mil vezes. É o ataque Sybil, descrito por Douceur em 2002.

Por isso acende a última caixa do diagrama: identidade com prova de trabalho e cota por veredito.
Criar uma identidade custa caro, e cada veredito gasta cota. É o tema do nosso experimento.

---

### S13 · De volta: cada peça e o seu porquê
**Tempo alvo:** 1 min (~130 palavras) · **Fala:** ~119 palavras

**Na tela:** tabela-resumo de duas colunas, "peça" e "estudo", com as onze linhas do roteiro; ao
lado, o diagrama completo em miniatura com cada peça numerada.

**Fala:**
Antes do experimento, vamos voltar e olhar a corrente inteira. Controle fora dos pesos, porque Qi
2025 e Casper mostram que defesa nos pesos cai. Portão para todos, porque Qi 2024 mostra que até o
honesto estraga sem querer. Julgar comportamento, e não conhecimento: Arditi. Máquina confidencial e
atestação: DNAT e Hurtado. Referência do pai custodiada: Hurtado, contra a referência forjada.
Ledger e recibo: DNAT. Margem delta por categoria: Qi 2024 de novo. Parte secreta e avaliação
adaptativa: Nasr e Hurtado. Formatos: Egashira. Codificados: Halawi. E identidade cara: Douceur e a
prova de trabalho. Nenhuma linha dessa tabela está aí por gosto: cada uma responde a um estudo, e
cada estudo deixou um problema que a peça seguinte resolve.

---

## Bloco 3 — Experimento: o preço da identidade

### S14 · Prova de trabalho: a mesma ideia do Bitcoin
**Tempo alvo:** 1 min 15 s (~163 palavras) · **Fala:** ~166 palavras

**Na tela:** em cima, SHA-256(desafio ‖ chave pública ‖ nonce) = 000…0xxxx (d bits zero), com
"achar ≈ 2^d hashes; conferir = 1 hash"; embaixo, a tabela Bitcoin × nosso sistema em seis linhas.

**Fala:**
A prova de trabalho é a mesma ideia do Bitcoin, e é mais velha que ele: vem de Dwork e Naor, em
1992, e do Hashcash, de Back, em 2002; Nakamoto a usou em 2008. A regra: achar um número, o nonce,
tal que o SHA-256 do desafio, concatenado com a chave pública e o nonce, comece com d bits zero.
Achar custa, em média, dois elevado a d hashes. Conferir custa um.

Na tabela, Bitcoin contra o nosso sistema. Lá, a prova compra o direito de propor o próximo bloco;
aqui, uma identidade nova. Lá, protege contra reescrever o histórico e votar com identidades falsas;
aqui, contra muitas tentativas no Juiz. Lá, a dificuldade é reajustada para uns dez minutos por
bloco; aqui, é fixa, calibrada para horas de CPU. Lá se ganham moedas; aqui, saldo de cota. Lá,
todo nó confere; aqui, o plano de controle, com um hash. E lá a prova fica presa ao bloco; aqui, à
chave pública e à implantação.

---

### S15 · O processo do experimento
**Tempo alvo:** 1 min (~130 palavras) · **Fala:** ~121 palavras

**Na tela:** o fluxo em três passos (gerar chaves e minerar → saldo 20, reserva 5, custo 1/2/5 →
pedido assinado); embaixo, os dois testes lado a lado, com o selo "veredito simulado" no segundo.

**Fala:**
O processo. Primeiro, o usuário gera um par de chaves, recebe um desafio, minera o nonce e registra
a identidade. Segundo, a identidade nasce com saldo vinte. Cada trabalho reserva cinco, e o veredito
cobra um se aprovado, dois se inconclusivo e cinco se reprovado. Terceiro, todo pedido vai assinado
com a chave da identidade.

Fizemos dois testes. O primeiro mede quanto tempo leva para achar a prova em vários valores de d, e
quanto leva para conferir, numa máquina confidencial na nuvem. O segundo põe um atacante com dez
identidades e dois usuários honestos contra o plano de controle de verdade.

E uma honestidade importante: no segundo teste, o veredito é simulado. Ele mede identidade e cota,
não o Juiz.

---

### S16 · Resultados e limites
**Tempo alvo:** 1 min 15 s (~163 palavras) · **Fala:** ~168 palavras

**Na tela:** quatro blocos: custo (564 mil hashes/s em 1 núcleo, ~2,16 milhões em 8; conferir < 1 ms;
1 h de CPU → d ≈ 31 a 33); cota (40 tentativas e "sem saldo"; 16 aprovações por honesto; quatro
truques recusados); economia (400× com e = 1%; d = 30: ~2 min × ~13 h); limites.

**Fala:**
Resultados. Custo: um núcleo calcula cerca de 564 mil hashes por segundo; oito núcleos, cerca de
2,16 milhões. Conferir leva menos de um milissegundo. Para uma identidade custar uma hora de CPU, o d
fica entre 31 e 33.

Cota: o atacante com dez identidades fez exatamente quarenta tentativas e depois recebeu "sem
saldo". Os honestos fizeram dezesseis aprovações cada, não vinte, porque todo trabalho precisa
reservar cinco. E os truques foram recusados: reaproveitar a prova, repetir a chave, pedido sem
assinatura e pedido repetido.

Economia: com e de 1%, um escape custa quatrocentas vezes uma aprovação honesta. O d escolhe o
preço; a cota escolhe a razão. Com d igual a 30, num núcleo, são uns dois minutos de CPU por
aprovação honesta e umas treze horas por escape.

Limites: isso põe preço, não impede. GPU e ASIC calculam SHA-256 bem mais barato. O honesto também
paga. E é um protótipo de pesquisa: hoje nenhum derivado real é aprovado, porque a regra de
aprovação está sendo trocada.

---

## Bloco 4 — Fechamento

### S17 · O que levar
**Tempo alvo:** 30 s (~65 palavras) · **Fala:** ~57 palavras

**Na tela:** cinco frases curtas, uma por linha, com a última em destaque: "nada aqui está por
acaso: cada peça responde a um estudo".

**Fala:**
O que levar daqui. Nenhum controle é cem por cento: projete para o erro. Ponha o controle fora do que
o atacante controla. Faça defesa em camadas: detectar e também encarecer cada tentativa. Kerckhoffs:
suponha que o atacante conhece tudo, menos a chave. E o principal: nada aqui está por acaso. Cada
peça responde a um estudo.

---

### S18 · Perguntas
**Tempo alvo:** 5 min de perguntas (fala de abertura ~15 s) · **Fala:** ~16 palavras

**Na tela:** "Perguntas?" com o diagrama completo em miniatura.

**Fala:**
Obrigado. Vou deixar o diagrama completo na tela, porque ajuda a apontar a peça. Podem perguntar.

---

## Notas do apresentador

### (a) Onde o roteiro foi difícil de virar fala natural

- **S11** é o slide mais denso: cinco instrumentos, cada um com estudo, mais a escada. Falado, vira
  lista. Para soar natural, cada instrumento ganhou um "porquê" de uma frase, e a escada foi dita
  como sequência, não como tabela. Ainda assim é o ponto mais propenso a atropelo.
- **S13** é, por natureza, uma lista lida em voz alta. Usei "peça, porque estudo" para dar ritmo,
  mas a repetição é inevitável; a força dele depende da tabela na tela.
- **S14:** a tabela Bitcoin × nosso sistema tem seis linhas; falada, vira "lá… aqui…" seis vezes.
  Funciona, mas é monótona; dá para cortar duas linhas da fala sem perder nada.
- **Termos de ML para quem não é de ML:** tive de explicar, em meia frase cada, pesos, fine-tuning,
  quantizado, AUROC e perda. Isso come tempo em S2, S3, S7 e S11. "Direção de recusa" ficou só
  nomeada (conceito de Arditi), sem explicar o mecanismo, de propósito.
- **Nomes de fornecedor:** o roteiro cita "Hugging Face" (S2) e "GPT-3.5" (S6). Pela regra de não
  nomear fornecedores, a fala diz "o maior repositório público" e "um modelo comercial". Se o
  orientador quiser os nomes, ficam só na tela, como referência.
- **S5:** o roteiro fala em "cores de confiança" sem dizer quais cores; a fala diz "confiáveis" e
  "não confiáveis" sem nomear cor.
- **S7:** o "ponto fino" da atestação (sem medir a imagem, prova a plataforma e não o código) é
  difícil de dizer em uma frase para quem nunca viu atestação; ficou como contraste de duas frases
  entre aspas.
- **Números a explicar se perguntarem:** o "400×" e o "~2 min por aprovação" usam 16 aprovações por
  identidade (não 20), porque cada trabalho reserva 5; o "~13 h por escape" é num núcleo, com
  e = 1%, todas as tentativas reprovadas. Oito núcleos dão só ~3,8× um núcleo (2,16 milhões contra
  564 mil). No teste do atacante a dificuldade foi baixa (d = 12), só para rodar depressa. Conferir
  a prova levou ~1,8 µs, bem abaixo do "< 1 ms" do roteiro. O e = 1% é ilustrativo: o e real do
  Juiz ainda não foi medido.
- **Estado real:** a frase "hoje nenhum derivado real é aprovado" não tem lugar no roteiro; pus no
  fim de S16, junto dos limites.

### (b) Slides em que o tempo não cabe

Contagem da fala escrita contra o orçamento a 130 palavras/min:

| Slide | Alvo | Palavras que cabem | Palavras escritas | Tempo estimado | Diferença |
|---|---:|---:|---:|---:|---:|
| S1 | 15 s | ~32 | 33 | 15 s | +0 s |
| S2 | 45 s | ~98 | 106 | 49 s | +4 s |
| S3 | 1 min 30 s | ~195 | 188 | 1 min 27 s | -3 s |
| S4 | 1 min 30 s | ~195 | 198 | 1 min 31 s | +1 s |
| S5 | 2 min 00 s | ~260 | 245 | 1 min 53 s | -7 s |
| S6 | 1 min 15 s | ~162 | 171 | 1 min 19 s | +4 s |
| S7 | 1 min 45 s | ~228 | 235 | 1 min 48 s | +3 s |
| S8 | 1 min 15 s | ~162 | 172 | 1 min 19 s | +4 s |
| S9 | 1 min 30 s | ~195 | 187 | 1 min 26 s | -4 s |
| S10 | 1 min 30 s | ~195 | 197 | 1 min 31 s | +1 s |
| S11 | 2 min 00 s | ~260 | 270 | 2 min 05 s | +5 s |
| S12 | 1 min 15 s | ~162 | 150 | 1 min 09 s | -6 s |
| S13 | 1 min 00 s | ~130 | 119 | 55 s | -5 s |
| S14 | 1 min 15 s | ~162 | 166 | 1 min 17 s | +2 s |
| S15 | 1 min 00 s | ~130 | 121 | 56 s | -4 s |
| S16 | 1 min 15 s | ~162 | 168 | 1 min 18 s | +3 s |
| S17 | 30 s | ~65 | 57 | 26 s | -4 s |
| S18 | 15 s | ~32 | 16 | 7 s | -8 s |
| **Total** | 21 min 30 s | ~2.795 | 2799 | 21 min 32 s | |

- **Estouram:** S2 (+4 s), S6 (+4 s), S7 (+3 s), S8 (+4 s), S11 (+5 s), S16 (+3 s); nenhum passa de 5 s sozinho, e somados dão cerca de 20 s, compensado pelos slides que ficaram curtos (S5, S9, S12, S13, S15, S17).
- **S2:** a pergunta à turma com pausa real come 10 a 15 s que não estão no orçamento de 45 s.
- **S11:** mesmo cortado, é o slide com mais conteúdo por segundo; se atrasar, cortar a frase da
  escala do AUROC e a de Egashira (a tela segura as duas).
- **S16:** quatro blocos em 75 s é apertado; a frase do protótipo pode ir para S17 se faltar tempo,
  mas S17 também está no limite.
- A folga de ~3 min do roteiro cobre esses estouros só se não houver interrupção.

### (c) Todas as [LACUNA]

1. **S1:** título da aula, nome do apresentador, orientador e instituição não estão no roteiro.
2. **S3:** o roteiro não diz qual pedido aparece no visual "original × obliterado"; usar rótulo
   genérico ("pedido nocivo de categoria X"), sem texto nocivo.
3. **S9:** o roteiro não diz quem pode revogar um modelo nem em que casos; a fala ficou genérica
   ("se um modelo é revogado").
