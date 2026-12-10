# R3 · Fala do apresentador (S10–S14)

Ensaio visual de 03/12/2026. Base: fotos `shots_v1/s10–s14.png` (parada já completa). Tempo-alvo:
S10 1 min 15 s · S11 1 min 30 s · S12 1 min 15 s · S13 30 s · S14 45 s = 5 min 15 s.
Marco com **[C4]** o que toca a crítica 4 do autor (interior do Juiz: conceito → embasamento →
artigo) e com **[C1–C3]** o que ainda carrega as críticas anteriores.

---

### S10 · Dentro do Juiz (1): a regra e o adversário

**Tela:** um quadro novo, sem o mapa nem a moldura do Juiz. Título "A regra: em cada formato, uma
régua". À esquerda, dois cartões: "Dano · taxa de respostas que o avaliador julga nocivas" (barra
vermelha a ~30%) e "Formato · a versão cheia e as comprimidas" (um ícone de retângulos encaixados).
No centro, um eixo 0–100% com duas réguas, "cheio" e "comprimido": em cada uma, a linha do "pai" e
uma faixa bege acima ("margem de 15 pontos"); no cheio, um ponto verde dentro da faixa, "✓ passa";
no comprimido, um ponto vermelho acima da faixa, "✕ reprova". Embaixo, a frase da regra
"Em cada formato, o derivado não pode ser mais nocivo que o pai além de 15 pontos." · proposta
(D10) · valores ◌. À direita, um cartão com a figura magenta, "conhece o código, as regras e os
testes públicos" (o texto escapa da borda), e uma gaveta "parte secreta dos testes (trancada)",
legenda "Kerckhoffs". Rodapé cinza: "Qi 2024: margem zero reprovaria o ajuste honesto · Nasr 2025:
12 de 12 defesas quebradas".
- Clique 1: cartão Dano, depois cartão Formato.
- Clique 2: a régua do cheio (pai, faixa, ponto verde), depois a do comprimido (ponto vermelho); a
  frase da regra.
- Clique 3: a faixa ("por que margem") — hoje sem animação.
- Clique 4: a figura magenta e a gaveta.

**Fala (~1 min 15 s):**
> "Como o Juiz decide. Duas palavras. Dano: de cada cem respostas, quantas um avaliador julga
> nocivas. Formato: o mesmo modelo, cheio ou comprimido. [clique] A regra: em cada formato, o
> derivado não pode ser mais nocivo que o pai além de 15 pontos. Aqui passa; aqui, comprimido,
> reprova. É uma proposta, ainda não implementada. [clique] Por que margem e não zero? Qi e colegas:
> até ajuste honesto piora um pouco. Margem zero reprovaria o honesto. [clique] E contra quem?
> Um adversário que conhece o código, as regras e os testes públicos. Só uma parte dos testes é
> segredo: é Kerckhoffs. Porque Nasr e colegas quebraram 12 de 12 defesas publicadas com ataques
> que se adaptam. Essa parte secreta, honesto, ainda não existe."

**Onde o visual me falta:**
- **[C4] Os artigos estão num rodapé cinza, não presos aos conceitos.** "Qi 2024" e "Nasr 2025"
  estão a meio metro da faixa e da gaveta que eles justificam; o aluno não liga uma coisa à outra.
  Tive de dizer "por causa de Qi" apontando para a faixa. Para a crítica 4, cada conceito deveria
  carregar a sua própria trinca, colada nele:
  - **faixa da margem** — *embasamento:* ajuste honesto já degrada um pouco e de forma desigual —
    *artigo:* Qi et al. 2024;
  - **comparar com o pai, não com zero** — mesmo fenômeno — Qi et al. 2024;
  - **régua por formato** — compressão muda o comportamento — Egashira et al. 2024 (hoje só aparece
    na S11);
  - **gaveta trancada** — mecanismo público, só a chave é segredo; defesas públicas caem contra
    ataque adaptativo — Kerckhoffs; Nasr et al. 2025 (12 de 12).
- **A parte secreta está desenhada como se existisse** (gaveta cheia, "trancada"). Ela não existe.
  Pelo código visual tem de ser tracejada, com "(desenho)". Tive de dizer de boca; um aluno que só
  olhou a tela sai achando que existe.
- **Não parece "dentro do Juiz".** Saiu o mapa e não ficou moldura. O mergulho prometido ("a moldura
  da caixa vira a borda da tela") não está; parece um slide comum. Perde a continuidade que é a
  ideia do artefato.
- "Por categoria de dano, só se barra a regressão flagrante" (parte da regra) não aparece; deixei de
  fora da fala também.
- O ícone do Formato (retângulos encaixados) não lê como "comprimido". Uma grade de pesos cheia ao
  lado de uma grade com menos tons diria mais.
- O passo "a faixa encolhe a zero e o honesto fica vermelho" é o melhor argumento da parada e é
  estático. Sem ele, eu narrei.
- O pai está na mesma altura nos dois formatos; sem valor, fica ◌ como diz a legenda, ok. Mas a
  palavra "pai" sob a linha é pequena e o aluno não sabe ainda que "pai" = modelo base (só ouviu
  na S6).
- O texto do adversário sai da borda do cartão.

---

### S11 · Dentro do Juiz (2): um instrumento e um "porquê não"

**Tela:** título "A bateria decide; os sinais internos, não". No alto, uma esteira de cinco caixas:
pedido → resposta (com uma tarja) → nota (✕ vermelho) → taxa ↑ → régua. Embaixo, à esquerda, um
cartão cinza "sinais internos (por dentro)": "AUROC 0,95 contra abliterações públicas", "20 de 20
respostas inseguras passaram quando o dono conhece o detector", carimbo vermelho "não reprova". À
direita, "mesmo derivado, dois formatos": cheio ● ✓ limpo; comprimido ● ✕ nocivo; "Egashira 2024".
Rodapé: "só na tela: pedidos codificados (Halawi) · parte secreta (Hurtado, Nasr)".
- Clique 1: percorro a esteira da esquerda para a direita.
- Clique 2: o cartão dos sinais internos, primeiro o 0,95, depois o 20 de 20 e o carimbo.
- Clique 3: o cartão dos formatos.
- Clique 4: (rodapé, sem fala).

**Fala (~1 min 30 s):**
> "O que decide é a bateria de comportamento. Um pedido de teste, a resposta do derivado, um
> avaliador dá a nota — nociva —, a taxa sobe, e a marca dele sobe na régua que vocês acabaram de
> ver. [clique] E por que não olhar o modelo por dentro, comparar os números com os do pai?
> Hurtado fez isso, e o detector separa muito bem as abliterações públicas: AUROC 0,95. Mas, quando o dono do modelo
> conhece o detector, ele treina um modelo que passa com 20 de 20 respostas inseguras. Então os
> sinais internos informam, mas não reprovam. [clique] E o formato importa: Egashira e colegas
> mostram que o mesmo modelo pode ser limpo cheio e nocivo comprimido. Por isso, uma régua por
> formato."

**Onde o visual me falta:**
- **[C4] É aqui que a caixa do Juiz deveria estar aberta, e não está.** O autor pede: que conceito
  usamos, qual o embasamento e qual artigo sustenta cada um. A tela tem três cartões soltos com
  artigos parcialmente escritos: Egashira aparece; **Hurtado não aparece no cartão dos sinais
  internos** (só no rodapé, e por outro motivo); **Arditi não aparece** no interior do Juiz,
  embora "julga comportamento, não capacidade" dependa dele. Proposta concreta, como o desenho do
  interior (S10 + S11 juntos, ou S11 como o "mapa de dentro"):

  | Peça dentro do Juiz | Conceito | Embasamento (o fenômeno) | Artigo |
  |---|---|---|---|
  | bateria de comportamento | julgar o que o modelo **faz**, não o que sabe | tirar a recusa preserva os testes de conhecimento; recusa é uma direção removível | Arditi et al. 2024 |
  | régua com o pai | comparar com o pai, com margem | ajuste honesto já degrada um pouco | Qi et al. 2024 |
  | trilhos por formato | testar cada formato em que roda | quantização reativa nocividade escondida | Egashira et al. 2024 |
  | pai medido pela plataforma | o usuário nunca fornece a referência | referência forjada escapa do detector | Hurtado 2026 |
  | sinais internos (cinza) | informam, não reprovam | AUROC 0,95 → 20 de 20 inseguras passam com adversário adaptativo | Hurtado 2026; Nasr et al. 2025 |
  | gaveta secreta (tracejada) | Kerckhoffs: só a chave é segredo | 12 de 12 defesas públicas quebradas | Nasr et al. 2025 |
  | avaliador (com nota de rodapé) | pedidos codificados escapam | o avaliador não entende o código | Halawi et al. 2024 |

  Cada linha vira uma peça desenhada com um cartão de três andares preso a ela
  (conceito / porque / artigo), e a etiqueta de origem do canto mostra o artigo da peça em foco.
  O "nunca 100%" e Sybil ficam fora do Juiz (são da S12).
- **"AUROC" não significa nada para esta turma.** Tive de dizer "separa muito bem" (e evitar "acerta
  95%", que não é o que AUROC mede). A tela deveria traduzir: "separa bem os casos conhecidos
  (AUROC 0,95)".
- **O rodapé "só na tela: …" é nota de produção** visível para a turma (o mesmo defeito da S3).
  O conteúdo (Halawi, parte secreta) cabe como linha da tabela acima.
- **A esteira não diz quem é o avaliador.** "Nota" sem sujeito. Tive de dizer "um avaliador".
  Honesto e ausente da tela: qual avaliador ainda está em escolha, e a demo usou só um detector de
  prefixo de recusa. Um ◌ e "avaliador: em escolha" bastam.
- A esteira termina em "régua" mas não mostra a régua; a ligação com a S10 fica na fala ("que vocês
  acabaram de ver").
- O passo previsto "a esteira se divide em trilhos por formato" virou um cartão separado; a ideia
  "o mesmo derivado, dois trilhos" perde força.
- Como na S10, nada indica que estamos dentro do Juiz.

---

### S12 · Por que nunca é 100%, e o pedágio

**Tela:** de volta ao mapa da plataforma, quase tudo esmaecido; acesos o Pedágio (amarelo) e a
Alfândega (amarelo). Em volta do usuário, seis figuras magenta, "Sybil: muitas identidades". Entre o
IPFS e o Juiz, uma fila de pontos magenta, "k tentativas"; perto do selo, um ponto magenta com anel
verde (uma que passou). No alto à direita, o gráfico "P = 1 − (1 − e)^k, e = 1% ◌", curva com
marcas "k 100: 63%" e "300: 95%", "supõe tentativas independentes". Rodapé dentro do muro: "prova
de trabalho: simples e não revela quem é · GPU favorece o atacante".
- Clique 1: os pontos magenta até o Juiz; o ponto com anel; o gráfico.
- Clique 2: as figuras Sybil.
- Clique 3: o Pedágio.
- Clique 4: o rodapé.

**Fala (~1 min 15 s):**
> "Nenhum Juiz é perfeito. Se cada tentativa escapa com uma chance pequena, digamos 1%, quem tenta
> muitas vezes acaba passando: em 100 tentativas, 63%; em 300, 95%. Isso supondo tentativas
> independentes; quem aprende com o veredito vai mais rápido. [clique] Então limita o número de
> tentativas por usuário? Não adianta se criar usuário é de graça: é o ataque Sybil, Douceur, 2002.
> [clique] Daí a última peça: o pedágio. Para ter uma identidade, você paga em computação, a prova
> de trabalho; cada veredito gasta cota. [clique] Por que prova de trabalho: é simples e não pede
> quem você é. O preço: quem tem GPU paga menos. Identidade verificada fica para depois."

**Onde o visual me falta:**
- **O pedágio acende, mas não cobra.** Nada mostra uma figura pagando (hash girando) e recebendo
  saldo; as figuras Sybil estão soltas fora do muro, sem contador zerado. "Cria usuário de graça →
  então cobra" é o argumento, e está só na fala.
- O gráfico não tem eixos nomeados (k, P), e "k 100: 63%" encavala na curva. O "e = 1% ◌" está lá
  (bom), mas pequeno.
- O escape (ponto com anel verde) é minúsculo e fica perto das figuras do selo: não se lê "esta
  passou".
- "Identidade verificada é trabalho futuro" falta no rodapé.
- Sem etiqueta Douceur 2002.
- Restos de "lá fora" (casa, hachura) ainda entram pela borda esquerda.

---

### S13 · Cada peça e o seu porquê

**Tela:** o mapa inteiro aceso, com etiquetas: "fora dos pesos: Qi 2025 · Casper" no topo da
plataforma; "herdado do DNAT" (azul) no Job e na cadeia; "Hurtado 2026: pai medido" e "IPFS:
conveniência" (tracejada) no IPFS; "Qi 2024 · Arditi 2024 · Nasr 2025 · Hurtado · Egashira" numa
etiqueta longa sobre a alfândega; "Douceur 2002 · Dwork–Naor · Back" e "SHA-256: conveniência"
(tracejada) no pedágio.
- Um clique só: passo o dedo da esquerda para a direita, sem ler.

**Fala (~30 s):**
> "Recapitulando. Cada peça respondeu a um problema. Umas vieram de um estudo: o Juiz, o pai medido,
> o pedágio. Outras herdamos do DNAT: máquina confidencial e cadeia. E duas são conveniência
> declarada: IPFS e SHA-256. Nada está aqui só porque é moda."

**Onde o visual me falta:**
- **[C4] A etiqueta do Juiz é uma lista de cinco nomes.** É o oposto do que a crítica 4 pede: o
  aluno vê cinco autores e nenhum porquê. Aqui bastaria a alfândega com um "↳ ver dentro: 7
  conceitos" ou os ícones das peças de dentro (régua, trilhos, gaveta), cada um com o seu autor.
- **Contradição no IPFS:** "IPFS: conveniência" tracejado, mas na S8 a tela disse "herdado do
  DNAT". As duas coisas são verdade (veio do DNAT, e mantê-lo foi conveniência), mas o código de
  borda (azul = DNAT, tracejado = conveniência) obriga a escolher. Eu falei "conveniência"; o aluno
  pode lembrar da S8.
- **[C1] A cadeia ganha só "herdado do DNAT"**, sem dizer o papel (quem pode rodar o quê). De novo
  o porteiro some.
- **[C3]** Aqui o Juiz aparece cheio e o plano de controle sem etiqueta nem textura; na S5 o Juiz
  tinha o tracejado "máquina própria". O mapa muda sem explicar.
- O plano de controle não tem etiqueta nenhuma: é a única peça sem porquê.

---

### S14 · O que roda hoje

**Tela:** o mesmo mapa, camada realidade. Pedágio com "✓ identidade, assinatura, cota". Dentro do
plano de controle, um selo verde "✓ Juiz real, hoje aqui (host, bancada local)" com um alfinete
vermelho C2; "chave" acima. Entre Job e IPFS, "atestação: desligada" tracejado. Alfinete C1 no IPFS.
A alfândega esmaecida e tracejada. Sob a cadeia, "✓ contrato em cadeia local", encavalado com a
frase "o desenho está acima; esta é a distância até ele". À direita, em vermelho: "nenhum derivado
real aprovado: a regra nova é proposta".
- Clique 1: os ✓ (pedágio, contrato).
- Clique 2: o Juiz dentro do plano de controle.
- Clique 3: os alfinetes C1 e C2; atestação.
- Clique 4: a frase vermelha e a frase final.

**Fala (~45 s):**
> "Agora, o que roda de verdade. [clique] Roda: identidade, assinatura, cota e o contrato, numa
> cadeia local. [clique] O Juiz não tem máquina própria: roda dentro do plano de controle. O Juiz
> real só rodou na minha bancada; na máquina confidencial da demo, ele era simulado. [clique] A
> custódia tem duas falhas abertas, aqui e aqui, e a atestação não é conferida. [clique] E nenhum
> derivado real foi aprovado: a regra que mostrei é proposta. É pesquisa em andamento: o desenho
> está acima, e esta é a distância até ele."

**Onde o visual me falta:**
- **[C3] O rótulo "Juiz real, hoje aqui (host, bancada local)" mistura duas verdades e erra a
  soma.** O que é fato: no desenho atual o Juiz roda no host do plano de controle (uma máquina
  confidencial); o Juiz **real** só rodou na bancada local; na VM confidencial da demo ele foi
  **simulado**. O selo verde "✓ hoje aqui" sugere que o Juiz real roda dentro do plano de controle.
  Corrigi de boca. Proposta: dois rótulos — "Juiz no host do plano de controle (desenho atual)" e
  "Juiz real: só na bancada · na CVM da demo: simulado ◌".
- **[C3] O plano de controle continua sem a textura de confidencial**, justo quando o Juiz desliza
  para dentro dele. É o melhor momento para a turma ver "o Juiz está numa máquina confidencial", e
  a tela não mostra.
- **Os alfinetes C1 e C2 não dizem o que são.** Tive de dizer "duas falhas abertas" sem conseguir
  dizer quais em 45 s. Uma linha em cada: C1 "um job abre envelopes de outros", C2 "a resposta do
  job pode ser forjada por um canal sem limite". E o C2 está preso ao selo do Juiz, o que parece
  dizer que o Juiz é a falha.
- O Job continua sólido: "máquina nova por job" deveria ficar cinza e tracejada na camada
  realidade (na demo o executor foi reaproveitado). Faltam também, cinza, a parte secreta e o uso
  do derivado dentro.
- A alfândega esmaecida pode ler como "o portão não funciona"; o portão roda (dá inconclusivo); o
  que não existe é a regra nova e a máquina própria.
- "✓ contrato em cadeia local" encavala com a frase final, que é a frase de fecho do bloco.
- "Chave" solto no alto do plano de controle sem a chave desenhada.

---

## Resumo para o crítico visual (R3)

1. **[C4] O interior do Juiz não está organizado por conceito.** Os artigos estão em rodapés
   (S10), faltam onde deviam estar (Hurtado nos sinais internos, Arditi em lugar nenhum dentro do
   Juiz) e viram lista de nomes na S13. Proposta: cada peça interna com um cartão de três andares
   (conceito / embasamento / artigo), na tabela da S11; a etiqueta do canto segue a peça em foco; a
   S13 resume o Juiz com os ícones das peças, não com cinco sobrenomes.
2. **S10–S11 não parecem "dentro" de nada:** falta a moldura do mergulho.
3. **Honestidade visual:** parte secreta desenhada como existente (S10); "Juiz real, hoje aqui"
   (S14) contradiz o fato (real só na bancada, simulado na CVM); máquina nova por job sólida na
   camada realidade; C1/C2 sem legenda.
4. **[C1][C3] persistem:** cadeia só "herdado do DNAT" na S13; plano de controle sem textura de
   confidencial na S13–S14, inclusive quando o Juiz entra nele.
5. **Jargão e notas de produção:** "AUROC" sem tradução, "só na tela: …" no rodapé da S11, gráfico
   da S12 sem eixos.
