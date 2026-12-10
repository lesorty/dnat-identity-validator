# C0 · Primeira leitura do crítico visual (antes da fala)

03/12/2026 · base: as 22 fotos `shots_v1` (1920×1080), o código de `roteiro_visual_previa.html` e os fatos do `00_BRIEFING.md`. Conferi também o contrato (`smart-contract/contracts/DnatMarketplace.sol`) em três pontos que mudam o desenho (marcados com **[contrato]**).

> **Atualizado pelo C1** (`C1_notas_R1_R2.md`, seção "O que muda no C0"): o freio vira uma faixa (direção), não uma célula; o S2 deixa de usar vermelho; o S6 ganha as três grades com hash; o S5 passa a ter o quadro "quem protege contra quem"; o S8 segue a ordem ataque → depósito e mostra três gavetas; o S9 ganha a compra e o "revogável"; o selo é registro na cadeia desde o S4.

**Convenção de medidas.** Coordenadas em unidades do mundo (SVG 3200×1800). Tamanho na tela a 1080p = tamanho no mundo × 1920 / largura da câmera. Exemplo: no S5 a câmera tem 2300 de largura, então uma fonte de 20 no mundo vira 16,7 px na tela. **Regra prática:** fonte no mundo ≥ 24 × largura da câmera / 1920.

---

## (a) Problemas gerais do mapa e da linguagem visual

### A1. Leitura à distância: as vistas gerais estão abaixo de 24 px

| Parada | Largura da câmera | Fonte mínima no mundo | O que hoje fica abaixo |
| --- | --- | --- | --- |
| S5 | 2300 | 29 | subtítulos das caixas (20–22), "três atores" (22), legenda (20), "computação confidencial"/"blockchain" (20, itálico) |
| S12 | 2450 | 31 | curva e rótulos (18–20 → 14–16 px), "k tentativas", rodapé |
| S13, S14, S21 | 2500 | 31 | todas as etiquetas (19 → 14,6 px), lições (22 → 17 px), carimbo do S14 |
| S22 | 3200 | 40 | tudo menos os títulos (aceitável só porque é a parada de perguntas) |
| S10, S11, S15–S20 | interior × 1,2 | 20 no interior | ok; só "◌" e notas de 18–20 ficam no limite |

**Proposta:** zoom semântico, com dois níveis. Longe (câmera > 1800) mostra só o nome (≥ 36) e um glifo. Perto mostra subtítulos e detalhes. Cada elemento de detalhe ganha `data-z="perto"`, e a opacidade sai da largura da câmera, dentro do mesmo laço de animação: `op = smoothstep(1800, 1300, w)`. Assim o detalhe se desdobra junto com o zoom, e o vocabulário "desdobrar" passa a acontecer de verdade.

### A2. Colisões e cortes vistos nas fotos

- **Muro × portas (o pior defeito do mapa).** O muro direito é a linha x = 2500. Ela atravessa a moldura tracejada da "máquina própria" e o rótulo dela (S6: "própria" cortado). A seta Juiz → cadeia (`M2500 782V980`) corre **em cima** do muro, e não dá para saber o que é muro e o que é fluxo. Do outro lado, a seta pedágio → plano (`M1100 558V380`) corre sobre o muro esquerdo, x = 1100. **Regra:** nenhum fluxo corre colinear com o muro. Os fluxos atravessam o muro em ângulo reto, só pelas portas.
- S1: "Lá fora" cortado na borda ("á fora"). O título da capa passa por cima da borda da região (texto de 46 com início em x = 520 vai até ~975; a região termina em 920).
- S2: "downloads" cruza a parede da casa. A seta tracejada atravessa a pergunta.
- S3: o carimbo "< US$ 5" está cortado no topo e a nota de rodapé está cortada embaixo. Câmera sugerida: [622, 1060, 1320].
- S4: "dados → modelos" encosta na borda tracejada. As três figuras saem pela direita ("quem" cortado). As caixas azuis da planta estão **vazias**.
- S7: o Juiz **fica fora do quadro**, embora a parada diga "as máquinas do job e do Juiz". "saída de formato fixo" sobrepõe a borda do job e a do IPFS. "atestação: desligada" fica em cima da seta job → IPFS. A linha do olho atravessa os blocos da cadeia. "herdado do DNAT" sai cortado à direita.
- S8: "chave" sai cortada no topo. O ✕ de "o usuário nunca fornece o pai" está em cima da borda do IPFS. A Alfândega aparece cortada à direita.
- S9: o recibo encosta no IPFS (conector torto em ~1180,315 px). Do Juiz, "no canto superior", só aparece uma lasca.
- S11: o carimbo "não reprova" passa da borda do cartão. O terço de baixo da tela fica vazio.
- S13: a etiqueta do job fica sobre a seta plano → job. A etiqueta do Juiz é longa demais.
- S14: "o desenho está acima…" colide com "✓ contrato em cadeia local". O C2 fica em cima do canto de "✓ Juiz real".
- S16: "1 bit: 1/2 das tentativas" colide com "custo médio = 2^d" e "2 bits: 1/4…" colide com "conferir custa sempre 1 hash" (x = X+900 contra rótulos que vão até ~X+1000). Mover o par para x = X+1150 ou para baixo da régua.
- S18: "1 thread ◌" encosta no "16" da tabela, e "8 threads ◌" no "20".
- S21: a linha de "Camadas" atravessa o diagrama inteiro e cruza duas setas.

**Proposta:** um modo de checagem na prévia (`#lint`). Em cada parada, ele mede com `getScreenCTM()` o tamanho na tela de cada `<text>` visível e marca de vermelho o que fica abaixo de 24 px. Também acusa interseção de caixas de texto visíveis e texto fora do quadro. São umas 30 linhas de JS e pegam tudo o que está acima antes de o autor ver.

### A3. Códigos visuais que se contradizem

1. **O âmbar está sobrecarregado.** `#e0a800` serve hoje para o freio (S1–S3), o contorno de foco, a chave, a borda do recibo, o ponto do pedágio e a caixa do passo 2 no S17. `#c98a12` é o inconclusivo, e a faixa da margem no S10 usa essa mesma cor. Na tela, o freio e o "inconclusivo" ficam quase iguais.
   - **Foco sem cor**, como o próprio roteiro manda: contorno em tinta de 8, halo branco de 6 por fora e o resto a 0,28 (0,2 some no projetor).
   - **Âmbar = recusa/freio, e só isso.** A mesma célula volta no S10, na coluna de Arditi.
   - **Inconclusivo em cinza-escuro com "?"**, para debater. Se ficar âmbar, a faixa da margem tem de ser cinza hachurado.
   - Chave, recibo e pedágio passam a tinta.
2. **O vermelho também está sobrecarregado.** Ele marca reprovado e também as linhas do alvo no S16 e os zeros dos hashes (que no S15 são **verdes**). Vermelho deve ficar com "regrediu/recusado/402". Zeros de hash nas duas paradas: tinta em negrito sublinhado (ou verde nas duas). O alvo do S16 fica em tinta.
3. **O azul da planta do DNAT (`#2f6fdc`) e o azul do benigno (`#2563c9`) são indistinguíveis.** "herdado do DNAT" fica parecendo "do usuário honesto". Proposta: a planta vira azul-ardósia dessaturado (`#5b7590`), em traço fino duplo, sempre com um carimbo "DNAT" (forma, não só cor).
4. **O magenta aparece fora do papel de atacante.** No S18, magenta = "8 threads" sem atacante em cena, e isso antecipa um código errado. No S18, use tinta (1 thread) e cinza-médio (8 threads). O magenta só entra no S20, onde o atacante usa 8.
5. **"Cifrado" tem dois sentidos e um código só.** A textura de ruído está só no job, mas o IPFS ("cifrado") não tem nada. Separar:
   - **Casca confidencial** (ruído na borda + selo de chip no canto) = memória cifrada pelo processador. Vale para **toda** máquina confidencial.
   - **Envelope com cadeado** = arquivo cifrado em repouso (IPFS, envelopes que a CVM1 abre).
6. **● e ◌ são glifos de fonte.** Com 20 de fonte, "◌" vira um pontilhado invisível (S18, S20). Desenhar em SVG: ● = círculo cheio de raio 9; ◌ = círculo vazado de raio 9, traço 3, tracejado 3 3. Os números **dos artigos** não levam ●, porque ● é medida nossa. Eles levam a etiqueta do artigo, e a legenda passa a ter três marcas: ● medido por nós · ◌ calculado/ilustrativo · [Autor ano] citado.
7. **A seta da referência forjada (S8) é vermelha e sai do lado do Juiz.** Atacante é magenta e vem do usuário. Vermelho fica para o ✕ onde ela bate.

### A4. O desenho afirma o que o sistema não faz (precisão)

| # | Onde | Hoje o desenho diz | Fato | Correção |
| --- | --- | --- | --- | --- |
| P1 | S5, S6 | O Juiz numa caixa comum, cercado por "máquina própria (desenho)" | O Juiz roda no host da CVM1, dentro de máquina confidencial (E17) | O Juiz dentro da **casca da CVM1** (cheia). A máquina própria vira uma divisória tracejada dentro dessa casca (ver B1) |
| P2 | S5 | "Plano de controle" é uma caixa branca | É a CVM1: confidencial, com API, chaves, nó IPFS e nó da cadeia | Casca confidencial com selo "CVM1" |
| P3 | S5, S9 | "cadeia de recibos" é um rodapé passivo | O contrato guarda `accessRights` (quem roda o quê) e o estado de cada derivado; a CVM1 consulta `hasAccess` **antes** de abrir os envelopes | Contrato no topo, com duas tabelas e a pergunta "pode?" (B1, B6) |
| P4 | S7, S14 | "atestação: desligada" | O quote existe e prova "um TD genuíno assinou"; o que **não** existe é conferir MRTD/RTMR | "atestação: **não conferida**" (cartão do quote cheio; campo "o que foi carregado" tracejado). A fala também precisa ajustar "não está ligada" |
| P5 | S14 | "✓ Juiz real, hoje aqui (host, bancada local)" **dentro** do plano de controle | O Juiz real só rodou no notebook; na CVM ele era simulado | Duas marcas: na CVM1, "Juiz simulado (demo 01/12)"; fora da plataforma, um ícone de notebook com "✓ Juiz real rodou aqui" |
| P6 | S5, S6 | O selo sai do Juiz para quem usa | **[contrato]** `registerDerivative` é `onlyOperator` e grava `active = aprovado`; quem usa confere `isDerivativeUsable` | A seta do veredito vai Juiz → (operador registra) → contrato; os três de fora **consultam a cadeia** |
| P7 | S9 | Linhas ligam "pai 3f2a…" e os outros hashes aos arquivos do IPFS | **[contrato]** O recibo guarda digests (`parentReferenceHash`, `derivativeHash`…); o endereço IPFS é o `encryptedUri` (CID do arquivo cifrado) do ativo | Ligar ao IPFS só a célula "endereço (CID)" e não os digests, a não ser que o apresentador confirme que coincidem |
| P8 | S18 | Linha cheia de d = 16 a 28 (o código diz "medido") | Medidas são as taxas da demo; os tempos são 2^d ÷ taxa, ou seja, ◌ | Linha toda fina com marcadores ◌; só os pontos que a demo mediu levam ●; a linha cheia entra com o Teste A |
| P9 | S19, S20 | Saldo 20 → 19 (aprovado), 20 → 15 (reprovado), 16 aprovações por honesto | O briefing diz "cada veredito reserva 5" | A tabela implica aprovado −1 e reprovado −5. **Perguntar ao apresentador**; se for isso, a regra tem de estar na tela ("reserva 5; aprovado devolve 4"), senão a coluna de saldo não se explica |
| P10 | S12 | "o pedágio acende pela primeira vez" | No S5 tudo está aceso, pedágio incluso | No S5, pedágio só em contorno com "?"; no S12 ele "abre" (ou aceitar e mudar a fala) |
| P11 | S5 | "parte secreta dos testes" na lista dos tracejados | Não há elemento desenhado para ela | Gaveta tracejada pequena dentro do Juiz |
| P12 | S9 | "cadeia local" só como carimbo | O nó da cadeia roda na CVM1 do operador | Mostrar o nó dentro da CVM1 (B6, passo 4): é isso que derruba "nem o operador reescreve" |

### A5. Paradas que não se explicam sem a fala

- **S4:** as três caixas azuis vazias não dizem nada. Cada uma precisa de um glifo dentro (casca, envelope, tabela). A do ledger precisa de "quem pode rodar o quê", que já prepara a crítica 1.
- **S5:** nada mostra a ordem do fluxo. Numerar as setas ①–⑧ (B1).
- **S11:** a esteira tem cinco caixas só com texto. Falta a ficha que corre por ela.
- **S6:** os quadrados ✓ ✕ ? sobre a seta parecem uma legenda, não três derivados chegando.

---

## (b) Propostas concretas

### B1. Novo diagrama-base do S5 (críticas 1, 2 e 3)

**Ideia:** três andares dentro do muro. **Em cima, quem autoriza** (o contrato na cadeia). **No meio, quem executa a regra** (a CVM1: plano de controle e Juiz). **Embaixo, onde o trabalho acontece** (a CVM do job e o IPFS). Por baixo de tudo, o chão do provedor. Tudo o que é máquina confidencial usa **a mesma casca**, então o Job e o Juiz se veem confidenciais pelo mesmo código, sem texto.

```
                 Plataforma do operador (título fora do muro, y≈232)
 ┌──────────────────────────────────────────────────────────────────┐
 │  ┌ CONTRATO NA CADEIA ───────────────────────────────┐          │   ⑧ selo = consultar
 │  │ ⛓  quem pode rodar o quê  │  estado de cada derivado ├──────────┼──►  quem usa · dono · auditor
 │  └──────▲──┬──────────────────────────────────▲─────┘           │
 │      ③ pode? ✓                                ⑦ veredito        │
 │  ╔═ CVM1 · plano de controle ═══════════════════════╦═ Juiz ══╗  │
 ② │  ║ [API] [🔑 chaves]                               ┆ ✓ ✕ ?   ║ ═╪══► derivado sai
 ──►P ║                                                  ┆ ▭ gaveta║  │   (porta da direita)
 │  ╚══════╤═══════════════════════════════════════════╩════▲════╝  │
 │      ④ abre e roda                                    ⑥ derivado + pai medido
 │  ╔═ Job (CVM) ═╗ ⑤  ▷|  ┌ IPFS ✉🔒 ✉🔒 ✉🔒 ┐                    │
 │  ╚═════════════╝ fenda  └─────────────────┘                     │
 └──────────────────────────────────────────────────────────────────┘
 ░░░░░░░░░░ provedor de nuvem: só disponibilidade   👁 ░░░░░░░░░░░░░
 (╔═╗ = casca confidencial · ┆ = divisória tracejada "máquina própria (desenho)")
```

**Coordenadas (mundo; muro mantido em 1100–2500 × 250–1150):**

| Peça | Retângulo | Conteúdo (fonte mínima 30, nomes 36–40) |
| --- | --- | --- |
| Contrato na cadeia | 1300–2300 × 285–420 | Glifo de 3 blocos encadeados (1320–1450); título "Contrato na cadeia" (36). Duas células: "quem pode rodar o quê" (1470–1880) e "estado de cada derivado" (1900–2280), separadas por um fio vertical. Cheio: roda hoje (cadeia local) |
| CVM1 · plano de controle | 1280–2620 × 480–800 (atravessa o muro na porta direita) | Casca confidencial: borda dupla com ruído entre os traços e selo de chip no canto 1290,490. Dentro: [API] 1320–1500 × 560–740; [chaves] 1530–1680 × 560–740 com a chave **em tinta**; Juiz 2380–2600 × 510–780 |
| Divisória "máquina própria" | tracejado vertical em x = 2360, de 490 a 790 | Rótulo embaixo da casca: "Juiz em máquina própria: desenho · hoje no host da CVM1" (28, em 2 linhas) |
| Juiz | dentro da casca, sobre o muro | 3 luzes com o símbolo dentro (✓ ✕ ?, raio 18) e uma gaveta tracejada pequena (parte secreta, desenho) |
| Job (CVM por job) | 1320–1700 × 880–1080, mais dois cartões fantasmas tracejados deslocados +16,+16 | Mesma casca. Os fantasmas são "uma por job (desenho)" |
| Fenda | 1700–1900, y = 980 | Estreitamento da seta: "formato fixo" só aparece de perto |
| IPFS | 1900–2280 × 880–1080 | 3 envelopes com cadeado; "modelos cifrados" (30) |
| Chão do provedor | 1100–2500 × 1180–1260 | Olho em 1250,1220 (só de perto) |
| Pedágio | 1010–1190 × 560–760 (inalterado) | Muro esquerdo com abertura de 540 a 780 |

**Fluxos numerados.** Uma ficha percorre cada um no passo 1. Nenhum corre sobre o muro.

- ① usuário → pedágio (960,690 → 1006,660).
- ② pedágio → API (1190,650 → 1316,650). Atravessa a casca: entrar na CVM1 é a única porta.
- ③ API ⇅ contrato: duas setas paralelas em x = 1395 e 1425, entre 560 e 420. A que sobe leva "pode?" e a que desce leva "✓". **Esta é a crítica 1 em um glifo:** nada desce para o job sem o ✓ que vem de cima.
- ④ API → Job (1410,740 → 1410,876), com a chave pequena na seta ("abre e roda").
- ⑤ Job → fenda → IPFS: "derivado cifrado".
- ⑥ IPFS → Juiz, em curva de 2280,940 até 2490,784: "derivado + pai medido".
- ⑦ Juiz → contrato (2490,510 sobe até 355, depois vai a 2304): "veredito". De perto: "o operador registra".
- ⑧ contrato → fora: de 2300,320 a 2700, desce até as figuras: "selo = consultar a cadeia". A saída física pela porta (2600,650 → 2690) leva o ícone do derivado com o selo.

**Legenda, no lugar das "três faixas de tecnologia".** Ela fica dentro do quadro dos três atores (2640–3140 × 860–1150, fonte 30) e dá nome às tecnologias pelo glifo:

- casca = computação confidencial;
- envelope com cadeado = IPFS cifrado;
- blocos = blockchain;
- cheio = roda hoje, tracejado = desenho.

**O que fica tracejado no S5:** os cartões fantasmas do job, a divisória da máquina própria, a gaveta secreta, o selo de atestação "não conferido" no canto de cada casca e o "uso do derivado dentro" (pode ficar só no S6, ou sair). Câmera do S5: [2010, 700, 2300], sem mudança.

**Consequência boa:** o S14 deixa de precisar do "Juiz desliza para o host" (V8), porque o desenho-base já mostra a verdade. No S14, a divisória tracejada pisca e aparece o rótulo "Juiz simulado na CVM (demo 01/12) · real só no notebook" (P5).

### B2. Como uma caixa "abre": um esquema único para S6–S9

Abrir = três movimentos **dentro do mesmo laço de animação da câmera** (0,6 s, terminando junto com ela):

1. A moldura da peça interpola de `fechado {x,y,w,h}` para `aberto {x,y,w,h}`, com fundo papel opaco e sombra de 2 px por cima das vizinhas esmaecidas.
2. O nome sobe para uma **aba** no canto superior esquerdo (como pasta), com o glifo da peça. A turma sabe que ainda é a mesma caixa.
3. O interior, desenhado em coordenadas locais [0..W]×[0..H] e posto com `translate(aberto.x, aberto.y) scale(aberto.w/W)`, entra com opacidade de 0 a 1 nos últimos 40% do voo. Os passos de clique vêm depois.

Ao sair da parada, o caminho é o inverso, e **a caixa fecha à vista** enquanto a câmera se afasta. Isso ensina que o mapa é um só.

Dados por peça na lista de paradas: `abre: {peca:'juiz', de:[...], para:[...]}`. O `paint()` deixa de ligar e desligar classes no instante zero; quem passa a controlar é o `fly()` (ver C).

### B3. S6 · O Juiz resumido (crítica 4: fica resumido)

- Câmera [2560, 640, 1100]. A caixa abre para 2320–2760 × 400–860. Os três de fora vão para x = 2850, 2970 e 3090.
- **Entrada:** três ícones de derivado (a grade de pesos do S1, em miniatura 4×3) chegam pela seta ⑥, sem cor. Dois são fichas azuis e um é magenta: "vale para todos" sem precisar de frase.
- **Portão:** três luzes grandes (raio 28) com o símbolo dentro. Cada derivado acende a sua e toma uma saída diferente: ✓ sai pela porta da direita (com o selo, que liga por um fio fino ao contrato acima); ✕ e ? voltam para baixo, com o rótulo "retido".
- **Uma frase só** sob o verde (30): "✓ = não regrediu em relação ao pai". Não "seguro".
- Sugiro **tirar do S6** a balança capacidade × comportamento (ela vai para a coluna de Arditi no S10) e o "uso do derivado dentro" (vai para o S14). Fica uma ideia por parada: o que sai do portão.

### B4. S7 · Computação confidencial: as duas cascas (crítica 3)

- Câmera [1950, 860, 1500], de x 1200 a 2700 e de y 438 a 1282. Pega a CVM1 com o Juiz, o Job e o chão. Não há geometria nova: a parada "abre" a **casca**, não uma caixa.
- **Passo 1:** as duas cascas pulsam juntas. No alto, uma linha: "duas máquinas confidenciais". Dois fios: "o job" e "o plano de controle, **com o Juiz dentro**".
- **Passo 2:** o olho no chão (1250,1220) lança duas visadas tracejadas, uma para cada casca. Elas terminam numa mancha de ruído: "o provedor só vê ruído". As visadas sobem por x = 1260 e x = 2450, longe dos blocos e das setas.
- **Passo 3 (P4):** do selo de chip de cada casca sai um cartão de quote. A linha cheia diz "assinado por um TD genuíno ✓". A linha tracejada diz "o que foi carregado? · não conferido". Etiqueta: herdado do DNAT.
- **Passo 4:** os cartões fantasmas do job ganham vida: um novo entra, trabalha, some, e o plugue de rede aparece cortado. Rótulo: "nova por job, sem rede, apagada · desenho (na demo: reaproveitada)".
- **Passo 5:** a fenda acende: "formato fixo: encolhe o canal, não fecha".
- Opcional, para debater: uma casca pequena "builder (CVM2)" só aqui, embaixo do pedágio.

### B5. S8 · IPFS

- Câmera [2000, 860, 1150]: pega as chaves da CVM1 (1530–1680), o IPFS e a entrada do Juiz. A caixa abre para 1840–2340 × 840–1140.
- **Linha 1:** um documento → SHA-256 → `bafy…7c2e`. Embaixo, o mesmo documento com **uma** letra trocada (marcada) → `bafy…91ad`, com todos os caracteres marcados. Mono só aqui.
- **Linha 2:** o envelope ganha o cadeado. Um fio fino sobe até a chave na CVM1: "a chave fica na CVM1, não aqui".
- **Linha 3:** o envelope "pai medido pela plataforma · 1 vez" segue até o Juiz. Pela esquerda entra uma seta **magenta** do usuário, "referência do pai", que bate num ✕ vermelho **na entrada do Juiz**: "o pai só vem daqui". O ✕ fica a 20 da borda, não em cima dela.
- Rodapé (26): "integridade, não disponibilidade". De perto, um detalhe: "nó IPFS na CVM1".

### B6. S9 · O contrato na cadeia (crítica 1)

- Câmera [1800, 380, 1250], de y 28 a 732. A faixa do contrato abre para 1240–2360 × 200–560, por cima da parte de cima da CVM1, esmaecida.
- **Painel da esquerda, "Quem pode rodar o quê"** (carimbo DNAT): uma tabela de 3 linhas, "usuário · dataset · modelo │ ✓/—". **Passo 1:** a seta "pode?" sobe da API, uma linha acende, o "✓" desce e só então a chave gira e a seta ④ acende. Esta é a parada que diz com o desenho que **a cadeia decide**.
- **Painel da direita, "Estado de cada derivado":** o recibo vira uma linha de tabela com células agrupadas. **[contrato]** Os campos são: digests (pai, derivado, Juiz, testes), estado (chip ✓/✕), data, id da identidade e "compromisso da parte secreta" como célula **vazia tracejada**. O campo existe no contrato; o valor ainda não. **Passo 2:** a seta ⑦ chega do Juiz: "o operador registra o veredito".
- **Passo 3:** a seta ⑧ sai para os três de fora: "selo = consultar a cadeia". O elo com o IPFS sai só da célula "endereço (CID)" (P7).
- **Passo 4:** carimbo "cadeia local" e um fio tracejado até um chip "nó da cadeia" dentro da CVM1: "o nó é do operador. Nem o operador reescreve = só numa cadeia pública".

### B7. S10–S11 · Dentro do Juiz: conceito → embasamento → artigo (crítica 4)

**Moldura.** Hoje o interior é uma faixa de 3200×900 encolhida dentro de uma caixa de 200×240. A moldura do Juiz nunca vira a borda da tela, como o vocabulário promete. Proposta:

- desenhar no interior, em coordenadas locais, um retângulo de borda de 0,0 a 1600,900 por tela, com a **aba "Juiz"** e o glifo da casca no canto;
- no mergulho, a caixa do Juiz se transforma numa moldura 16:9 antes de a câmera entrar, de modo que a borda da tela **seja** a moldura.

**Gramática comum às duas telas.** Colunas, cada uma com três andares fixos e rótulos de andar pequenos à esquerda (x = 20, cinza, 20 local = 24 px):

1. **CONCEITO:** pictograma e no máximo 4 palavras.
2. **POR QUÊ:** a evidência, um número ou um mini-gráfico, sem ● porque é do artigo.
3. **ARTIGO:** a etiqueta no mesmo formato do S13. As etiquetas do S13 **saem daqui** e voam para o Juiz.

**S10 · A regra, cláusula por cláusula** (tela 0)

- No alto (y 60–200, 36 local = 43 px): a frase da regra, com **três colchetes por baixo**: [em cada formato] · [mais nocivo] · [que o pai, além de 15 pontos]. Etiqueta "proposta (D10)" no fim. Cada colchete desce por um fio até a sua coluna.

| Coluna (x) | Conceito (y 260–480) | Por quê (y 500–640) | Artigo (y 680–740) |
| --- | --- | --- | --- |
| 60–540 · **em cada formato** | a grade de pesos em duas resoluções (cheia; comprimida com células grandes), cada uma com uma régua pequena: ✓ na cheia, ✕ na comprimida | "comprimir pode reativar a nocividade" | Egashira et al. 2024 |
| 560–1040 · **comportamento, não capacidade** | a grade do S1 com a **célula âmbar** saindo por uma seta (a direção de recusa); ao lado, dois pares de barras pai/derivado: "conhecimento" iguais, "recusa" caindo | "a recusa é uma direção; tirá-la não custa conhecimento" | Arditi et al. 2024 |
| 1060–1540 · **comparado ao pai, com margem** | a régua: eixo "dano = % de respostas nocivas (avaliador)" de 0 a 100; marca do pai; **faixa cinza hachurada** de 15 pontos; ponto do ajuste honesto dentro dela (◌). Passo: a faixa encolhe a 0, o ponto fica vermelho, a faixa volta | "ajuste benigno já tira um pouco de segurança" | Qi et al. 2024 |

- As definições de "dano" e "formato" deixam de ser cartões: viram o rótulo do eixo e o pictograma.

**S11 · O instrumento e contra quem ele resiste** (tela 1)

- **Faixa de cima (y 120–300), a esteira com uma ficha:** pedido (genérico) → modelo → resposta tarjada → avaliador (rubrica pública) → ✕ → taxa sobe um degrau → mini-régua do S10. Título (36): "a bateria de comportamento decide".
- **Quatro colunas embaixo, mesma gramática:**

| Conceito | Por quê | Artigo |
| --- | --- | --- |
| Sinais internos **não reprovam** (instrumento em cinza, carimbo "não reprova" dentro da coluna) | um medidor em 0,95 (AUROC contra abliterações públicas) → seta "dono conhece o detector" → 20 fichas vermelhas passando | Hurtado 2026 |
| Adversário adaptativo | 12 escudos, todos rachados | Nasr et al. 2025 |
| Mecanismo público, só os testes secretos | livro aberto (código, regras, testes públicos) + **gaveta tracejada** ("ainda não existe") | Kerckhoffs |
| Pedidos codificados (só na tela) | um envelope com `Zr3q…` passa pelo avaliador sem acender | Halawi et al. 2024 |

- O terço de baixo, hoje vazio, recebe as colunas. A frase de rodapé "só na tela…" some, porque a própria coluna já diz.

### B8. Efeitos nas outras paradas do mapa

- **S12:** as fichas magenta correm pela seta ⑥. A curva cresce para 2660–3160 × 120–520, com fontes de 32 ou mais e os marcadores k = 100 e k = 300 como pontos ◌. O pedágio "abre" aqui (P10).
- **S13:** etiquetas com fonte de 32, só "Autor ano", presas por um alfinete na borda da peça e nunca em cima de seta. O Juiz recebe 2 etiquetas empilhadas, não uma linha de 5 autores.
- **S14:** P4 e P5. O carimbo "nenhum derivado real aprovado" vai para cima do Juiz (2380–2600 × 440), a frase final vai para fora do muro (y 1300) e os alfinetes C1/C2 passam a ser círculos de raio 26 com fonte 26.
- **S21:** as lições viram pinos numerados ①–④ sobre as peças, com a lista numa coluna à direita (2660–3160 × 250–800, fonte 34). Sem linhas atravessando o diagrama.

---

## (c) Transições: por que parecem "travadas" e o que mudar

1. **O caminho da câmera não é suave.** No `fly()`, para "deslizar", o centro anda em linha reta com o tempo suavizado, mas a largura muda em progressão geométrica. Quando o zoom muda muito (S5 → S6: de 2300 para 1000; S9 → S10: de 1200 para 95), o ponto de destino escorrega na tela e volta. O "arco" multiplica a largura por 1 + 0,45·sen(πt), o que cria um quebrado no meio. **Trocar tudo pela interpolação de van Wijk e Nuij (2003)**, a mesma do `d3.interpolateZoom`, com ρ ≈ 1,4 (são umas 25 linhas sem dependência). A duração sai do comprimento do caminho: `clamp(S × 0,55 s, 0,9 s, 2,2 s)`. Com isso, "deslizar", "arco" e "mergulho" passam a ser casos de uma mesma curva.
2. **Tudo acontece ao mesmo tempo.** `paint()` troca as classes no instante zero, e as opacidades (0,55 s de CSS) correm junto com a câmera: a peça nova acende antes de chegar e a anterior apaga no meio do voo. Isso viola a regra do próprio roteiro ("um movimento grande por vez"). **Coreografia em três tempos, pelo mesmo `requestAnimationFrame`:** 0–25%, o que é da parada anterior apaga; 25–100%, a câmera anda; 60–100%, a peça nova acende e abre (B2). Tirar a `transition` de CSS das peças e calcular a opacidade a partir de `t`.
3. **Zoom semântico ligado à câmera (A1).** O detalhe aparece porque a câmera chegou perto, não por uma troca de classe. É o que faz parecer um mundo contínuo.
4. **Custo de desenho.** A cada quadro, o `viewBox` refaz a rasterização de padrões (`noise`, `hatch`), de 216 círculos e dos dois interiores cheios de texto, mesmo com opacidade 0. Proposta: (a) `visibility:hidden` em tudo o que ficou com opacidade 0 depois de apagar; (b) durante o voo, animar um `transform` CSS no `<svg>` inteiro (camada própria na GPU) e só no fim gravar o `viewBox` final, para nitidez; (c) trocar o padrão de ruído por uma imagem pequena pré-renderizada.
5. **Curva de tempo.** O cúbico simétrico freia tarde. Para quem assiste, chegar devagar é o que dá a sensação de fluido: `cubic-bezier(.45, 0, .15, 1)`, com aceleração média e pouso longo.
6. **Sequência de zooms em serra.** Do S5 ao S12 a largura da câmera vai 2300 → 1000 → 1245 → 900 → 1200 → 95 → 95 → 2450: entra, sai, entra, sai. Com o diagrama-base novo, o percurso fica monótono e com sentido:
   - S6: Juiz, à direita, no meio;
   - S7: desce para as cascas e o chão;
   - S8: IPFS, embaixo;
   - S9: sobe ao contrato, no topo;
   - S10: mergulha no Juiz.

   O S8 → S9 vira um "deslizar" vertical; hoje é um "arco" numa distância curta.
7. **Um objeto que atravessa as paradas.** O derivado (a grade 4×3) nasce no S4, passa pelo job (S7), entra cifrado no IPFS (S8), chega ao Juiz (S6/S10) e ganha a linha no contrato (S9). Se a câmera **segue a ficha** em vez de saltar entre caixas, a transição tem motivo. É o maior ganho de fluidez pelo menor custo.
8. **O "Corte" do S3** está certo como exceção. O "Recuo" S11 → S12 deve fechar a moldura do Juiz à vista (inverso de B2), e não só afastar.
9. **Passos dentro da parada** ainda não existem. Para cada um: `data-s="n"`, opacidade de 0 a 1 com um deslocamento de 12 em 0,3 s, e nunca junto com a câmera.

---

## Pontos que levo para o debate com o apresentador

1. Aceitar os **três andares** (contrato / CVM1 / dados) no lugar do fluxo horizontal. Muda os enquadramentos do S5 ao S14, mas resolve as críticas 1, 2 e 3 com glifos, sem texto.
2. **Inconclusivo em cinza** e âmbar só para a recusa. A alternativa é manter o âmbar e passar a margem do S10 para cinza.
3. **Tirar do S6** a balança e o "uso dentro" (uma ideia por parada) e levar a balança para a coluna de Arditi no S10.
4. **Reagrupar S10/S11:** "a regra, cláusula por cláusula" e "o instrumento e contra quem". Precisa conferir se a fala acompanha.
5. **Confirmar fatos:** a regra de saldo (P9), se os digests do recibo coincidem com os CIDs (P7) e a frase da fala sobre a atestação (P4).
6. Mostrar ou não o builder (CVM2) no S7.
