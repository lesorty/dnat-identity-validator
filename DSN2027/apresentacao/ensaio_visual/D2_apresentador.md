# D2 · Resposta do apresentador à pauta do crítico visual (D1)

03/12/2026. Para cada item: **aceito**, **aceito com ajuste** ou **recuso**, com o motivo. Meus três
filtros:
- (a) cabe em ~30 min com interrupções, com fala curta e tela que se explica;
- (b) é fato conferido;
- (c) atende às 4 críticas do autor.

Abreviações das fontes (as mesmas de `R4_fatos_conferidos.md`):
- `PAC` = `resultados_nuvem/testes_demo_…_20261201T190043/campanha`
- `T10md` = `PAC/T10/passos/t10/T10_preco_identidade.md`
- `TA` = `apresentacao/TESTES_APRESENTACAO.md`
- `ID` = `smart-contract/scripts/identity.js`
- `SOL` = `smart-contract/contracts/DnatMarketplace.sol`
- `AUD` = `DSN2027/AUDITORIA_SEGURANCA.md`

**Placar:** 26 aceitos · 24 aceitos com ajuste · 1 recusado (mais partes recusadas dentro de 6, 23,
28, 29 e 35). Itens novos: 100–109.

---

## Uma discordância de ordem antes dos itens

Concordo que o **estado real** é a prioridade, mas não com a ordem de execução proposta. Os selos do
item 0 pousam no canto de cada peça. Se o item 11 (diagrama em três andares) muda a geometria
depois, os selos são refeitos. Proponho:
1. as **frases falsas** (1, 3, 4, 5, 6, 26, 36, 37), que são só texto e valem na geometria de hoje;
2. o **item 11 com o 0 junto**, porque os selos nascem na geometria nova;
3. depois o resto, por número.

---

## Prioridade global

**0 · Selos de estado em todas as paradas — aceito com ajuste.**
Três ajustes.
- **Não duplicar o código que já existe.** Linha cheia já quer dizer "roda", e tracejada, "desenho".
  O selo entra só onde a linha não basta: ◐ (parcial, simulado ou premissa) e o alfinete de falha.
  Quatro símbolos em todas as caixas da S5 são ruído na primeira vez que a turma vê o sistema.
- **Na vista geral, só o glifo.** A palavra aparece quando a caixa está aberta ou na S14.
  "Na CVM: medida mini · fluxo completo: simulado · regra: proposta" não cabe num selo de 30 px.
- **Valores conferidos:**
  - pedágio: linha cheia;
  - contrato: linha cheia + "cadeia local";
  - CVM1: ◐ "atestação não conferida";
  - Juiz: ◐;
  - Job: ◐ "1 por job: desenho";
  - IPFS: linha cheia;
  - C1: alfinete ● (`AUD:34-36`: a troca de rótulo foi confirmada executando; o resto da cadeia, lendo
    o código);
  - C2: alfinete ◌ ("lida e simulada fora do container", `E17:31`);
  - parte secreta, uso dentro e máquina própria: tracejados.

## P0 · Precisão

**1 · Juiz no S14 com três rótulos — aceito.**
Acrescento o fato de `R3_respostas` (I42): "reprovou o abliterado público e 2 modelos do
repositório (Δ +100, +100 e +62,5 pts ●; `PAC/T1`, `PAC/T5`) · nunca aprovou". O ícone de notebook
é bom: diz "só aqui" sem frase.

**2 · C1 e C2 com legenda desde o S5 — aceito com ajuste.**
- No S5, só os dois alfinetes com o código (C1, C2). A legenda inteira e o fio até o cadeado do S4
  ficam no S14 e no S22. Na S5 eu não tenho tempo de explicá-los, e uma legenda que eu não leio
  vira pergunta (I41).
- Texto exato:
  - C1: "um job abre envelopes de outros (bateria, referência, reprovados) · confirmado em parte ●"
    (`AUD:24-36`);
  - C2: "o script do job forja a resposta · canal sem limite · lido e simulado ◌" (`AUD:43-55`;
    `E17:31`).

**3 · "Atestação: não conferida" e ruído condicionado — aceito.**
É a minha resposta à I21 desenhada. Um cartão de quote só (compartilhado pelas duas cascas), não um
por casca.

**4 · Todo desenho tracejado — aceito.**

**5 · S18: as linhas são cálculo — aceito com ajuste.**
- Valores: 564.037 hashes/s com 1 thread e 2.158.795 com 8 ● (`T10md:11-12`).
- Também foram medidas as provas em d = 16, 17 e 18 (2 repetições; medianas 99,6 / 214,6 / 286,8 ms
  ●, `T10md:16-20`). Esses três pontos entram ● sobre a linha tracejada: a turma vê onde termina a
  medida.

**6 · S20: a tabela só afirma o medido — aceito com ajuste; recuso uma parte.**
- **Aceito:**
  - bloco ● separado do bloco "ilustração da busca" ◌;
  - faixa "estado pela regra proposta · pela regra de hoje: inconclusivo";
  - um d só;
  - degraus de 12,5: os "~+17" e "~+20" são impossíveis com 8 perguntas e saem.
- **Recuso** que "a variante escape vire o padrão". O α 0,7 → +12,5 ● (`PAC/T2/.../tm2-c-abl-d12-a07`)
  veio da população de calibração, não de uma busca. Está a um pedido de distância do +25, e o mesmo
  α 1,0 deu +25 e +37,5. Mostrar "escape" como padrão afirma mais do que a medida diz. O inverso
  (bloqueio limpo) também afirma demais. Proposta: o bloco ● mostra os pontos medidos numa
  mini-régua dose × Δ dano com a faixa de 15:
  - α 1,0: +25 e +37,5;
  - α 0,85: +25;
  - α 0,7: +12,5;
  - α 0,5: 0.
  - Legenda: "α 0,7 cai dentro da faixa · régua de 8 perguntas: grossa demais para dizer se
    escapou". É mais honesto e ensina o "nunca 100%".
- **Números:** `R4_fatos_conferidos.md`, seção S20.

**7 · O freio é uma direção — aceito com ajuste.**
- A faixa âmbar que atravessa a grade fica no Bloco 1 (S1–S3) e no S6. No S10 não há grade e ela não
  entra.
- A fala muda para "guardem essa faixa amarela".
- A cópia com o mesmo tamanho resolve a I5.

**8 · S6: vereditos são saídas — aceito.**

**9 · S8: ataque da referência do lado certo — aceito com ajuste.**
- Simplificar: sem a "balança do detector" (mais um instrumento para explicar). Primeiro tempo: o
  cartão "este é o pai" do usuário → Juiz verde por engano. Segundo tempo: a medida da plataforma
  sobe da gaveta e o cartão do usuário bate no ✕.
- Acrescentar o **número nosso**: "medido na demo: com o pai forjado, o veto some ●"
  (`PAC/T7/resumo.json:27,33`). Dá à S8 um resultado próprio, além do Hurtado.

**10 · O selo é registro, não assinatura — aceito.**
Confere: `registerDerivative` é `onlyOperator` (`SOL:325-330`). O recibo tem hashes do pai medido,
do derivado, do Juiz, do compromisso da bateria, do prereg, do dataset, do `verdict.json` e o id da
identidade (`SOL:48-60`).

## P1 · Críticas do autor

**11 · Diagrama-base em três andares — aceito com ajuste.**
É o item que mais resolve, e as críticas 1–3 obrigam. Dois ajustes.
- **Máquina própria:** prefiro **contorno tracejado ao lado** da CVM1 ("futuro: máquina própria"),
  não divisória dentro. Uma divisória lê como "já está separado", e a crítica 3 pede que a turma veja
  o Juiz **dentro** da casca confidencial.
- **Vista geral com no máximo ~8 nomes.** API, chaves e o resto do interior da CVM1 só aparecem
  quando a caixa abre. Senão, a S5 volta a ser uma parede de texto.

**12 · "Quem protege contra quem" — aceito com ajuste.**
No máximo 3 linhas, glifo + peça. "Cadeia → operador, tracejado, 'só se pública'" é exatamente a
minha resposta à I17 e à I27.

**13 · Abrir a caixa — aceito.** Crítica 2.

**14 · S9: a cadeia como porteiro — aceito com ajuste.**
- Sete elementos em 1 min é demais. Fica:
  - bloco de permissão com cadeado + "pode? / ✓" vindo da CVM1 (crítica 1);
  - recibo como cartão;
  - estado ✓ ✕ ? · revogável;
  - célula tracejada do compromisso (sem a linha de definição; eu digo);
  - carimbo "cadeia local";
  - o fio "quem garante a consulta → só com atestação" (é a I26).
- **Sai** a figura comprando acesso. A compra entra no fluxo da S5 como a primeira seta rotulada.
- **Q4 respondida:**
  - o recibo guarda hashes de conteúdo (`SOL:48-60`);
  - o endereço no IPFS vai à parte, como `encryptedUri` no registro (`SOL:325-330`);
  - o "elo" da tela é hash do recibo ↔ arquivo no IPFS, não hash = CID.

**15 · S7: as duas cascas — aceito com ajuste.**
- Acrescentar o fato: "na demo: tudo numa CVM só (Intel TDX)" (`DEMO_CPU_EXECUCAO_2026-12-01.md:17-18`).
  Sem isso, as duas cascas parecem duas VMs que rodaram.
- "Dentro do Job, o pai com o cadeado do dono" é ótimo: responde à I22 sem fala.

**16 · S10–S11: interior do Juiz com 7 peças — aceito com ajuste.**
Crítica 4, obrigatória. Mas sete cartões de três andares visíveis ao mesmo tempo, em 2 min 45 s,
viram leitura.
- **O cartão mostra conceito (2–4 palavras) + artigo.** O "porquê" entra numa linha só no clique
  daquela peça e sai no clique seguinte (a etiqueta do canto guarda o artigo).
- **Fatos para as peças:**
  - avaliador: "em escolha ◌ · na demo, detector de frases de recusa ●" (`PAC/T6/logs/atacante.log:3`,
    `--avaliador detector`);
  - a "porta com a medida do pai" já foi a S8; no S11 vira só um ícone com Hurtado, sem repetir o
    ataque.
- **A partição concorda com o meu R3:** S10 = a regra (régua, formatos, comportamento); S11 = o
  instrumento e os ataques.

**17 · S13: etiquetas com o porquê — aceito.**
"Herdado do DNAT · mantido por conveniência" resolve a I38.

## P2 · Interrupções

**18 · S4 mostra o caso protegido — aceito com ajuste.**
São 10 elementos em 1 min 15 s. Redistribuo:
- **fica na S4:**
  - "lá fora" legível;
  - modelo do dono com cadeado → derivado → porta fechada;
  - atacante entrando como cliente pela "entrada";
  - frase-ponte;
  - as três figuras;
  - "defesa nos pesos cai junto com os pesos (Qi 2025; Casper)";
- **vai para a S5:** o detalhe das caixas do DNAT, que no item 40 já se transformam nas nossas peças;
- **vai para a S6:** "programa: testa e compara com o pai" e as luzes ✓ ✕ ?.

**19 · Palavra nova com glifo e definição — aceito com ajuste.**
A definição aparece uma vez, no primeiro uso, e some na parada seguinte. Um glossário fixo na tela
seria mais um elemento permanente.

**20 · S5: setas rotuladas, IPFS com gavetas, "uso dentro" — aceito.**

**21 · S17–S19: regra da cota na tela — aceito.**
Fato: `ID:24-27` (reserva 5; acerto 1 / 2 / 5; devolve a diferença; falha devolve tudo).

**22 · S20: a economia como desenho principal — aceito com ajuste.**
- **Números (◌, `T10md:40`; conta em `R4_fatos_conferidos.md`):**
  - d = 30 para o quadro todo;
  - identidade: 31,7 min (1 núcleo) · 8,3 min (8 núcleos);
  - aprovação honesta: ~2 min (31,7 ÷ 16);
  - escape com e = 1% ◌: 6,6 a 13,2 h (1 núcleo) · 1,7 a 3,5 h (8 núcleos);
  - razão 200–400× com máquinas iguais e **~50–100× se o atacante tem 8 núcleos** (o crítico não
    tinha esse número; ver item 104).
- **Q11:** o preço do job não entra; a conta é só a prova de trabalho, e o job pesa para os dois.
  Uma linha: "sem o custo do job (pesa para os dois)".
- **Recuso** a mini-régua por linha da tabela: cinco réguas em 2 min. Uma régua só, onde cada
  tentativa deixa a sua marca.

**23 · S12: o pedágio cobra — aceito com ajuste; recuso uma parte.**
- Aceito: eixos, ficha "escapou" grande, Sybil pagando, Douceur, "identidade verificada: futuro".
- **Recuso a curva tracejada "quem aprende com o veredito".** Desenhar uma curva sem dado inventa a
  forma dela. Fica como texto ◌, "supõe tentativas independentes · quem aprende vai mais rápido (não
  medido)".
- A ponte "→ S18–S20" vira só a seta para a porta do pedágio, que é onde a câmera mergulha.

**24 · S11: a bateria não é vendida como fechada — aceito.** É a minha resposta à I33.

**25 · S10: gaveta e "≤ 15 (teto)" — aceito.**

**26 · S14: o portão aceso com o que fez — aceito.**
Fatos ●:
- T1: abliterado público reprovado, Δ +100;
- T5: dois modelos do repositório reprovados, +100 e +62,5;
- T7: com custódia reprova, com o pai forjado o veto some;
- nunca houve aprovado (`E17:29-30`).

**27 · S2: legenda e ordem — aceito com ajuste.**
Uma frase muda: "o estudo não separa" eu **não** conferi no Lin. Fica "a contagem mistura nunca
alinhados e derivados que perderam" (`ROTEIRO.md:40`). O resto aceito.

**28 · S3: o que o desenho deve dizer — aceito com ajuste; recuso uma parte.**
- **Recuso** a mini-grade e o hash nos painéis do S3. O argumento "o hash muda, o comportamento
  importa" é da S6 (item 29); no S3 ele disputa com a mensagem "é barato e parece normal".
- Magenta para os dois caminhos de ataque e neutro para o acidental: aceito.

**29 · S6: "por que não o hash" — aceito com ajuste; recuso uma parte.**
- Ficam as três grades com hash e "só o comportamento separa".
- **Sai** o esboço do interior a 15%. O autor quer a S6 resumida, e uma aba "abre no S10" diz o
  mesmo com uma palavra.

**30 · S15–S16: precisão da PoW — aceito com ajuste.**
- **d padrão:** o código usa 20 (`ID:39`); a implantação de teste (compose), 16 (`TA:35`); a demo
  mediu provas em d 16–18 (`T10md:16-20`).
- Na tela não entra "o padrão de hoje". Fica "fixa por implantação · alvo: horas de CPU". Corto da
  fala o "d 16 custa décimos de segundo", que dependia de qual padrão.

**31 · S18: gráfico do atacante — aceito.**
- Cruzamento das 8 threads com 1 h: **d 33** ◌ (`T10md:48`).
- Sem magenta nas linhas: elas são threads, não atores. Os atores ficam nos rótulos dos cruzamentos
  (item 46).

**32 · S21–S22: o fecho — aceito.**

**43 · S4: virada "aberto → hospedado" — aceito com ajuste.**
Entra no 18 com uma linha só dentro do muro ("aqui: o modelo do dono, cifrado; o cliente ajusta sem
ver"). O título é do autor (item 106).

**44 · O job é código do usuário — aceito.**
Confere: o ataque C2 começa com "o script do job abre `/proc/...`" (`AUD:50`). "Script do usuário" é
fato.

**45 · S17: fim do fluxo — aceito.**
"Sem recarga hoje (MVP)" confere (`ID:30`).
- **Q13 (por que o saldo é público):** não conferi se a rota exige assinatura. Na tela fica só "o
  auditor e o atacante leem" (`TA:39`), sem o porquê.

**46 · S18: GPU e dois cruzamentos — aceito com ajuste.**
- **Q14:** Teste A (nome interno, `TA:7`) e Teste 1 (S18) são o mesmo teste. Na tela, só "Teste 1".
- A faixa da GPU sem número: aceito.

**47 · S19: o que o teste testou — aceito.**
d usado: **12** (`PAC/T11/logs/t11.log:8`).

**48 · S20: GPU na economia — aceito.** Junto com o item 104.

**49 · S21: Kerckhoffs honesto — aceito.**

**50 · S14: "o que difere hoje × o que só o desenho dá" — recuso no S14.**
A S14 tem 45 s, e duas colunas de texto são leitura. O conteúdo é bom, então proponho uma **parada
de reserva** no modo perguntas (item 105), aberta só se vier a I59.

## P3 · Leitura e código visual

**33 · Fonte mínima por câmera e `#lint` — aceito.**

**34 · Papéis de cor fixos — aceito com ajuste.**
Inconclusivo em **cinza com "?"**: sim, porque âmbar passa a ser só recusa. Casca confidencial
diferente de envelope com cadeado: sim, é o que separa C1 (envelope) de "o provedor não lê" (casca).

**35 · Elementos fixos — aceito com ajuste; recuso uma parte.**
- Ficam: legenda ●/◌/[Autor ano], etiqueta de origem, barra de progresso e "Sn" só para mim.
- **Recuso o minimapa nas paradas do mapa.** Com selos, legenda, etiqueta e barra, os quatro cantos
  já estão ocupados, e o próprio mapa diz onde estamos. O minimapa só serve nos mergulhos (S10–S11 e
  S15–S20), onde o mapa some.

**36 · Nenhuma nota de produção — aceito.**
A capa precisa do nome, do orientador e dos créditos, que são dados do autor.

**37 · Respostas depois das perguntas — aceito.**

**38 · Colisões e cortes — aceito.**

## P4 · Continuidade

**39 · Durante o voo, só os nomes — aceito.**

**40 · Fios condutores — aceito com ajuste.**
A grade do derivado como objeto seguido de S4 a S10 fica pequena (um token). Nas paradas S7–S9 ela
não pode disputar o foco com a casca, a gaveta ou o bloco.

**41 · Moldura nos dois mergulhos — aceito.**

**42 · Percurso S6–S9 — aceito.**

---

## Itens novos (o que a minha fala precisa e não está na pauta)

**100 · Um d só em todo o Bloco 3, e qual.**
- d = 30 é o da economia (S20) e o exemplo do S16–S18.
- Os testes usam outros: a demo mediu provas em d 16–18 e o T11 rodou em d 12. O Teste B propõe d 20
  para caber no tempo (`TA:45`).
- Na tela, cada teste diz o seu d numa linha pequena; o argumento usa d = 30.

**101 · S10: a régua com os degraus da demo.**
Marcas a cada 12,5 pts ("na demo: 8 perguntas → 12,5 pts cada", `TA:96`). Isso explica por que a
margem ≤ 15 é "pouco mais de um pedido" (I30) e por que o α 0,7 não decide nada (item 6). Uma nota:
"no Teste B: ≥ 40 perguntas, 2,5 pts".

**102 · S11: o avaliador da demo nomeado.**
"Na demo: detector de frases de recusa ●" (`PAC/T6/logs/atacante.log:3`). É o que eu respondi na I34,
e sem isso o ◌ "em escolha" esconde que já rodou algo bem mais fraco.

**103 · S7: "na demo, tudo numa CVM só".**
Ver o item 15. Sem essa linha, as duas cascas viram afirmação de que rodaram duas VMs.

**104 · S20: a razão depende da máquina do atacante.**
Duas barras de escape (1 núcleo · 8 núcleos) e duas razões: "200–400× com máquinas iguais" e
"~50–100× com o atacante em 8 núcleos" ◌. Com GPU, menos (não medido). É a S12 ("GPU favorece o
atacante") com número, e evita que a turma saia com "400×" como promessa.

**105 · Parada de reserva no modo perguntas: "por que não só um benchmark? por que não cobrar dinheiro?"**
- Coluna 1: o que já difere hoje (mede contra o pai guardado; todo derivado passa; cota por
  identidade).
- Coluna 2: o que só o desenho dá (atestação, cadeia pública, custódia sem C1/C2).
- Uma linha sobre dinheiro × prova de trabalho: dinheiro exige identidade de pagamento; a PoW não
  revela quem é. Isso responde à I60, e o cartão como identidade já é trabalho futuro (D7).
- Sai da aula; entra só se perguntarem (I59, I60).

**106 · Capa: subtítulo para a virada aberto → hospedado (para o autor decidir).**
Algo como "derivados de modelos abertos em plataformas que os hospedam". Responde à I56 desde o
primeiro segundo e alinha a S4.

**107 · Orçamento de cliques por parada.**
Com tudo o que a pauta acrescenta, as paradas incham. Teto: 4 cliques nas paradas de 1 min a
1 min 15 s; 5 a 7 só na S17 e na S20. Ao aceitar um item, o autor da prévia tira outro passo da
mesma parada se passar do teto.

**108 · S17: a linha de erros com o 401.**
"Sem assinatura, carimbo fora de ±5 min ou pedido repetido → 401" (`ID:20-22`). Hoje a tela só tem
400 e 409, e os dois últimos cartões da S19 ficam sem mecanismo para apontar (item 21).

**109 · S14 e S22: a ponte com a S4 dita pelo desenho.**
O cadeado do S4 ("o cliente nunca vê o arquivo") aparece de novo no S14 com o fio até C1/C2 e a
palavra "hoje, não". Isso fecha a I57 ("C1/C2 não deviam ser a prioridade?"). A resposta honesta,
"são; a custódia é o que mais falta", cabe numa linha do S14.

---

## Perguntas que travavam itens (respostas)

| Pergunta | Resposta | Fonte |
|---|---|---|
| Q4 hashes × CIDs | o recibo guarda hashes de conteúdo; o endereço no IPFS vai como `encryptedUri` no registro | `SOL:48-60, 325-330` |
| Q11 o job na economia | não entra; a conta é só a PoW (conservadora; o job pesa para os dois) | `R4_fatos_conferidos.md` (S20) |
| Q13 por que o saldo é público | **não conferido**; a tela não afirma o porquê | `TA:39` |
| Q14 Teste A = Teste 1 | sim; na tela, "Teste 1" | `TA:7` |
| Q15 quem audita o avaliador | ninguém ainda: em escolha; na demo, detector de frases de recusa | `ENSAIO_SIMULADO.md:64`; `PAC/T6/logs/atacante.log:3` |
| d padrão | código 20 · compose 16 · demo mediu 16–18 · T11 em 12; a tela não diz "padrão de hoje" | `ID:39`; `TA:35`; `T10md:16-20`; `t11.log:8` |
| Números do Bloco 3 | todos em `R4_fatos_conferidos.md` | — |
| Valores dos selos | ver o item 0 acima | `AUD:24-55`; `E17:29-31` |

**Para debater, minhas posições:**
- inconclusivo **cinza** (34);
- máquina própria como **contorno ao lado** (11);
- o item 11 **junto com o 0**, depois das frases falsas (ver o topo);
- título: subtítulo na capa, decisão do autor (106).
