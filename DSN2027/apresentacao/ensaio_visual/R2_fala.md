# R2 · Fala do apresentador (S5–S9)

Ensaio visual de 03/12/2026. Base: fotos `shots_v1/s05–s09.png` (parada já completa). Tempo-alvo:
S5 1 min 30 s · S6 1 min · S7 1 min 15 s · S8 1 min 15 s · S9 1 min = 6 min.
Marco com **[C1]**, **[C2]** e **[C3]** os pontos ligados às críticas 1–3 do autor.

---

### S5 · A arquitetura inteira, de relance

**Tela:** a plataforma do operador inteira, em linha preta. À esquerda, fora do muro, o "usuário" →
caixa "Pedágio · identidade e cota" (com um ponto amarelo) encaixada no muro esquerdo. Uma linha sobe
do pedágio até "Plano de controle", uma caixa larga e vazia no alto. Dele desce uma seta para "Job ·
máquina confidencial" (caixa com textura de pontos, legenda "computação confidencial"), que segue para
"IPFS · pai medido, cifrado", que segue para "Alfândega · o Juiz" (três luzes) no muro direito,
cercada por um tracejado "máquina própria (desenho)". Do Juiz, "selo" → três figuras ("quem usa",
"dono do base", "auditor"); e uma linha desce do Juiz até a "cadeia de recibos" (seis blocos, o
último amarelado, legenda "blockchain"). Fora do muro, no alto à direita, um tracejado "uso do derivado
dentro". Embaixo, faixa cinza "provedor de nuvem: só disponibilidade". À direita, o quadro "três
atores" (operador: confiável por premissa; provedor: só disponibilidade; usuário: não confiável) e a
legenda linha cheia = roda hoje, tracejada = desenho.
- Clique 1 (fluxo): sigo com o dedo usuário → pedágio → plano de controle → job → IPFS → Juiz →
  cadeia → selo.
- Clique 2: a legenda cheia/tracejada; aponto os dois tracejados (máquina própria do Juiz, uso do
  derivado dentro).
- Clique 3: o quadro dos três atores.
- Clique 4: as faixas de tecnologia (só "computação confidencial" e "blockchain" aparecem como
  legenda em itálico).

**Fala (~1 min 30 s):**
> "Esse é o sistema inteiro. Vou só passar o caminho de um pedido. [clique] O usuário paga o pedágio
> e ganha uma identidade. O pedido chega ao plano de controle, e o plano de controle pergunta à
> blockchain: esse usuário pode rodar isso? Só se a cadeia disser que sim é que ele abre os arquivos
> e manda o job para uma máquina confidencial. O derivado que sai do job fica guardado cifrado no
> IPFS. O Juiz julga, o veredito vira recibo na cadeia e, se aprovado, sai o selo. [clique] Linha
> cheia é o que roda hoje; tracejado é desenho. O Juiz em máquina própria é desenho: hoje ele roda
> dentro do plano de controle, que também é uma máquina confidencial. [clique] Três atores: o
> operador a gente supõe confiável; o provedor de nuvem só entrega disponibilidade, não lê nada; o
> usuário não é confiável. [clique] Agora vamos acender uma peça por vez."

**Onde o visual me falta:**
- **[C1] A cadeia aparece só como "cadeia de recibos", no pé do desenho, recebendo uma seta do Juiz.**
  Não há seta entre o plano de controle e a cadeia. Que a blockchain é quem decide quem pode rodar o
  quê (o contrato: `purchaseAccess` grava o direito, `hasAccess` é consultado antes de rodar) eu
  disse inteiramente de boca. Pelo desenho, a cadeia é um arquivo morto, não um porteiro. Falta uma
  seta de mão dupla plano de controle ⇄ cadeia ("pode rodar?" / "sim"), antes da seta para o job, e
  o título da faixa deveria ser algo como "cadeia: permissões e recibos".
- **[C1] "Plataforma do operador" e "Plano de controle" não dizem quem manda.** O nome sugere que o
  operador decide. Tive de dizer "o plano de controle pergunta à cadeia".
- **[C3] O Juiz aparece com "máquina própria (desenho)" e sem textura; o plano de controle também sem
  textura.** Pelo código visual, só o Job é confidencial. Na verdade o plano de controle é a CVM1
  (máquina confidencial) e o Juiz roda dentro dela. Precisei corrigir a tela com a fala. O desenho
  devia mostrar a textura de cifrado no plano de controle e o Juiz (cheio) dentro dele, com o
  tracejado "máquina própria" só como destino futuro.
- **[C2] Todas as caixas estão vazias por dentro**, só com nome. O plano de controle é a maior caixa
  do desenho e não mostra nada (API, chaves, nó do IPFS, nó da cadeia). Um pouco mais de detalhe aqui
  (ícones pequenos dentro de cada caixa) me pouparia meia frase por peça.
- O fluxo não diz **o que** corre em cada seta: Job → IPFS é "o derivado", mas a caixa do IPFS diz
  "pai medido". Tive de dizer "o derivado fica guardado no IPFS".
- O pedágio liga ao plano de controle por uma linha que se confunde com o muro; parece que o muro
  continua.
- "Uso do derivado **dentro**" está desenhado **fora** do muro.
- O quadro dos atores é só texto; falta o desenho que o roteiro previa (escudo, olho no chão,
  figura com interrogação). E "provedor: só disponibilidade" aparece duas vezes (quadro e faixa).
- A linha que desce do Juiz para a cadeia corta a palavra "própria".
- Falta a faixa "IPFS" como tecnologia; e o builder isolado (CVM2) não aparece. Esse eu deixaria
  de fora mesmo, para não carregar o desenho.

---

### S6 · O Juiz: a alfândega

**Tela:** zoom na alfândega. Caixa amarela grossa "Alfândega · o Juiz" com três luzes, dentro do
tracejado "máquina própria (desenho)". Na linha de entrada, à esquerda, três quadrados: ✓ verde,
✕ vermelho, ? âmbar. Saída "selo" → as três figuras. No alto, o tracejado "uso do derivado dentro".
Embaixo à direita: "verde = não regrediu em relação ao pai (não 'seguro')", "vale para todos,
honestos inclusive", "~~capacidade~~ × comportamento". Pedaços esmaecidos do IPFS e da cadeia nas
bordas; uma linha vertical desce do alto e atravessa o Juiz até a cadeia.
- Clique 1: aponto os três quadrados e as luzes ("três saídas").
- Clique 2: "verde = não regrediu…" e "vale para todos".
- Clique 3: "capacidade × comportamento".
- Clique 4: o tracejado "uso do derivado dentro".

**Fala (~1 min):**
> "A alfândega. Nenhum derivado vira ativo sem veredito, e são três: aprovado, reprovado,
> inconclusivo. [clique] Aprovado não quer dizer 'seguro': quer dizer 'não piorou em relação ao pai'.
> E vale para todo mundo, honesto inclusive, porque Qi e colegas mostraram que até um ajuste
> benigno estraga a segurança. [clique] O Juiz julga comportamento, não capacidade: Arditi mostra que
> o modelo sem recusa continua indo bem nos testes de conhecimento. [clique] A ideia é que os pesos
> nem saiam; usar o derivado aqui dentro é desenho. E fica a pergunta: por que você confiaria num
> Juiz que roda no servidor dos outros?"

**Onde o visual me falta:**
- **Os três quadrados ✓ ✕ ? estão na linha de entrada, antes do Juiz.** Lêem-se como três derivados
  chegando já com o veredito, ou como três portas. O veredito sai do Juiz; não entra. E repetem as
  três luzes que já estão dentro da caixa.
- **[C3] O tracejado "máquina própria (desenho)" domina a caixa** e reforça a ideia errada de que o
  Juiz está solto. Não há nenhum sinal de que ele roda numa máquina confidencial. O gancho da parada
  ("por que confiar num Juiz no servidor dos outros?") pede justamente que a turma veja a casca
  confidencial na S7; hoje ela não vê.
- **[C2]** O autor quer a S6 resumida, e está. Mas a caixa está vazia por dentro; um esboço apagado
  do que vai abrir na S10 (régua, esteira) diria "tem coisa aqui, a gente volta".
- "O aprovado sai com selo, os outros voltam" não se vê: não há derivado voltando.
- A linha vertical que atravessa a caixa (vem do plano de controle, vai para a cadeia) não tem rótulo
  e corta "própria".
- Sem etiqueta de origem (Qi 2024, Arditi 2024): os dois estudos só existem na fala.

---

### S7 · Computação confidencial

**Tela:** o Job em foco (amarelo, textura de pontos, "máquina confidencial"). À direita do Job, um
tracejado "atestação: desligada" e a nota "saída de formato fixo: encolhe o canal, não fecha" (que
sobrepõe a borda do IPFS). Embaixo do Job, "nova por job, sem rede, destruída (desenho)". Uma linha
pontilhada desce do Job, atravessa a cadeia de recibos e chega a um olho no chão "provedor de nuvem:
só disponibilidade", com "o provedor só vê ruído". IPFS, pedágio e cadeia esmaecidos; "herdad…"
cortado na borda direita.
- Clique 1: o olho e a linha até o Job ("só vê ruído").
- Clique 2: "atestação: desligada".
- Clique 3: "nova por job, sem rede, destruída".
- Clique 4: "saída de formato fixo".

**Fala (~1 min 15 s):**
> "Computação confidencial. O processador cifra a memória da máquina: o provedor de nuvem roda o
> hardware, mas o que ele enxerga lá dentro é ruído. [clique] E como eu sei que a máquina é mesmo
> confidencial e roda o código certo? Atestação: o hardware assina um relatório do que foi carregado.
> No nosso protótipo, ela ainda não é conferida. Hoje a proteção contra o provedor é premissa.
> [clique] No desenho, cada job ganha uma máquina nova, sem rede, destruída no fim. Na demo a máquina
> foi reaproveitada. [clique] E a saída tem formato fixo: isso encolhe o canal por onde o usuário
> poderia vazar algo, mas não fecha. Isso tudo veio do DNAT. E agora: o Juiz compara com o pai,
> mas quem fornece o pai?"

**Onde o visual me falta:**
- **[C3] O ponto central da crítica: só o Job aparece como máquina confidencial.** O roteiro visual
  previa "as máquinas do job e do Juiz em cima"; a foto mostra só o Job. O plano de controle (CVM1,
  onde o Juiz roda hoje) nem está no quadro. A turma sai desta parada achando que só o job é
  protegido, e o gancho da S6 ("por que confiar no Juiz?") fica sem resposta visual. Tive de dizer
  que o Juiz também está numa máquina confidencial. Falta, no mínimo, o plano de controle com a
  mesma textura e o Juiz dentro dele, e o olho do provedor vendo ruído nas duas.
- **[C2] A caixa do Job não abre.** Não há "dentro": memória cifrada, chip, relatório de atestação.
  "Atestação: desligada" é um rótulo solto ao lado; o que ela é (relatório assinado do que foi
  carregado) só existe na fala. E o selo do chip previsto no roteiro não está.
- A linha do olho atravessa a cadeia de recibos: parece que o provedor também está olhando a cadeia.
- "Nova por job, sem rede, destruída" é texto; o roteiro previa a máquina surgindo e se dissolvendo
  e o cabo de rede cortado. E a linha pontilhada corta a palavra "rede".
- "Saída de formato fixo" está sobre a borda do IPFS, sem a "fenda estreita" desenhada.
- Etiqueta "herdado do DNAT" cortada na borda.

---

### S8 · IPFS e a referência do pai

**Tela:** no alto, "Plano de controle" em amarelo com uma chave amarela ("chave", cortado na borda
de cima); um pontilhado amarelo liga a chave ao IPFS. No centro, IPFS em foco: "pai medido,
cifrado", "arquivo → hash = endereço", "bafy…7c2e". À direita, uma seta tracejada vermelha "ref. do
pai forjada" vem do lado da alfândega (cortada, só o "A") e aponta para o IPFS; logo abaixo, "✕ o
usuário nunca fornece o pai". Seta do Job (esmaecido) entrando no IPFS e seta do IPFS para o Juiz.
Rodapé: "integridade, não disponibilidade · herdado do DNAT".
- Clique 1: "arquivo → hash = endereço" e o "bafy…".
- Clique 2: a chave e o pontilhado ("a chave não fica no IPFS").
- Clique 3: a seta vermelha e o ✕.
- Clique 4: o rodapé.

**Fala (~1 min 15 s):**
> "O Juiz compara com o pai. Se for o usuário que entrega a referência do pai, ele entrega uma
> forjada: Hurtado mostrou que isso passa pelo detector sem treino nenhum. [clique] Então a
> plataforma mede o pai uma vez e guarda. O usuário nunca fornece o pai. [clique] Guarda onde? No
> IPFS: o endereço é o hash do conteúdo. Mudou um bit, mudou o endereço. [clique] Tudo entra
> cifrado, e a chave fica no plano de controle, não no IPFS. [clique] O IPFS dá integridade, não
> disponibilidade, e veio do DNAT, não de um estudo. E quem garante o histórico, quem pediu o quê?"

(Reordenei a fala: o ataque primeiro, depois o depósito. A tela não tem ordem, então funciona
igual.)

**Onde o visual me falta:**
- **A seta "ref. do pai forjada" vem da alfândega e entra no IPFS.** Parece que o Juiz manda uma
  referência falsa para o depósito. O ataque é: o usuário entrega uma referência e ela passa pelo
  detector. Falta a figura do usuário como origem e o detector (Juiz) como alvo; e o "antes/depois"
  (passa → barrado) é um quadro só, com a seta e o ✕ ao mesmo tempo.
- O ✕ fica em cima da borda do IPFS, como se o IPFS recusasse algo.
- **"Arquivo → hash = endereço" é estático.** A ideia "mudou uma letra, muda o endereço inteiro"
  precisa do par de hashes com caracteres piscando; hoje eu digo.
- **Cifrado sem textura:** o código fixo diz "cifrado = textura de ruído", e o IPFS não tem textura,
  embora diga "cifrado". Nem o cadeado previsto.
- **[C2] O IPFS guarda mais que o pai** (o derivado vem do job, os modelos do dono), mas a caixa só
  diz "pai medido". Abrir a caixa com três gavetas (modelos base, pai medido, derivados) resolveria.
- **[C1][C3] O plano de controle aparece aqui pela primeira vez de perto, enorme e vazio, com uma
  chave.** É o melhor momento para mostrar que ele é uma máquina confidencial (CVM1: API, chaves,
  nó do IPFS, nó da cadeia, e o Juiz) e que só abre os envelopes depois de a cadeia autorizar. Nada
  disso está; o "chave" ainda está cortado no topo.
- Sem etiqueta de origem (Hurtado 2026); "herdado do DNAT" virou rodapé de texto.

---

### S9 · Blockchain: permissão e lastro

**Tela:** "cadeia de recibos": seis blocos encadeados; o primeiro diz "quem roda o quê", o último é
amarelado e recebe duas setas (uma do recibo, de cima; outra da direita, do Juiz). Acima, o cartão
"recibo": "pai 3f2a… · derivado 9c1e… · Juiz 77ab… · testes 51d0…", "estado · data · id da
identidade", e em letra pequena "compromisso secreto (desenho)". Uma linha amarela fina liga o recibo
ao IPFS. Carimbo vermelho "cadeia local" e a frase "'nem o operador reescreve' só numa cadeia
pública". Job e IPFS esmaecidos no alto, a alfândega cortada no canto (o "A" encavalado no rótulo
da parada).
- Clique 1: o bloco "quem roda o quê".
- Clique 2: o recibo e os campos; o último bloco.
- Clique 3: a linha recibo → IPFS ("o elo").
- Clique 4: o carimbo e a frase.

**Fala (~1 min):**
> "A blockchain faz duas coisas. [clique] Primeiro, ela é o controle de acesso: quem comprou acesso
> a qual modelo fica gravado no contrato, e o plano de controle consulta a cadeia antes de rodar
> qualquer coisa. Isso veio do DNAT. [clique] Segundo, cada veredito vira um recibo: os hashes do
> pai, do derivado, do Juiz e dos testes, o estado, a data e quem pediu. Só as impressões digitais;
> [clique] os arquivos estão no IPFS, e o hash fecha o elo. [clique] Honesto: no protótipo é uma
> cadeia local, da própria plataforma. 'Nem o operador reescreve' só vale numa cadeia pública. A
> casca está montada; agora, como o Juiz decide?"

**Onde o visual me falta:**
- **[C1] O controle de acesso é um bloco passivo no começo da fila, "quem roda o quê".** Nada mostra
  a cadeia **decidindo**: não há o plano de controle perguntando ("hasAccess?") e esperando o "sim"
  antes de abrir os envelopes e mandar o job; não há o usuário comprando o acesso (`purchaseAccess`).
  Pelo desenho, a cadeia só anota. Foi a fala que transformou o bloco em porteiro. O plano de
  controle nem está no quadro desta parada, e é ele quem consulta.
- **[C1] O título "cadeia de recibos" contradiz a fala.** Para o autor, a cadeia é primeiro
  "permissões" e depois "recibos". Proponho dois tipos de bloco com forma distinta (permissão =
  cadeado/chave; recibo = cartão), e o rótulo "cadeia: quem pode rodar · o que foi julgado".
- O estado do derivado também vive na cadeia (registrar, revogar, "ainda pode ser usado?"); a tela
  mostra só o registro. Não precisei dizer, mas um "revogável" no recibo custa pouco e responde
  à pergunta óbvia "e se descobrirem depois?".
- O último bloco recebe duas setas (recibo e Juiz): parece que entram duas coisas.
- "Compromisso secreto (desenho)" é uma linha de texto pequena, não o campo tracejado vazio do
  roteiro.
- O "elo" recibo → IPFS é uma linha amarela fina que parece decoração; não liga cada hash ao seu
  arquivo.
- Sem etiqueta "herdado do DNAT"; a alfândega cortada no canto encavala com o rótulo da parada.

---

## Resumo para o crítico visual (R2)

1. **[C1] Cadeia como controle de acesso:** em S5 e S9 a cadeia só aparece como "cadeia de recibos",
   recebendo do Juiz. Falta a consulta plano de controle ⇄ cadeia antes do job (S5) e o bloco de
   permissão agindo (S9). Hoje é a fala que faz da cadeia o porteiro.
2. **[C3] Juiz também confidencial:** em S5/S6 o Juiz está em "máquina própria (desenho)" sem textura,
   e em S7 só o Job aparece. Falta o plano de controle (CVM1) com textura de cifrado e o Juiz dentro
   dele, e o olho do provedor vendo ruído nos dois.
3. **[C2] Caixas que não abrem:** plano de controle, Job, IPFS e Juiz são caixas vazias com nome.
   Proposta de conteúdo mínimo ao chegar perto: plano de controle = API · chaves · nó IPFS · nó da
   cadeia · Juiz; Job = memória cifrada · relatório de atestação (desligado); IPFS = modelos base ·
   pai medido · derivados, com textura de cifrado; cadeia = blocos de permissão × recibos.
4. **Setas que mentem:** os veredictos ✓✕? entrando no Juiz (S6), "ref. forjada" vindo da alfândega
   para o IPFS (S8), olho do provedor atravessando a cadeia (S7), "uso do derivado dentro" fora do
   muro (S5).
5. **Repetições da R1:** sem etiquetas de origem (Qi, Arditi, Hurtado, DNAT), texto cortado nas
   bordas ("chave", "herdad…", "A"), linhas cortando palavras ("própria", "rede").
