# R4 · Fala do apresentador (S15–S22)

Ensaio visual de 03/12/2026. Base: fotos `shots_v1/s15–s22.png` (parada já completa). Tempo-alvo:
S15 45 s · S16 1 min 15 s · S17 1 min · S18 1 min · S19 45 s · S20 2 min · S21 30 s · S22 3 min de
perguntas = 7 min 15 s de fala + 3 min.

Conferi as contas da tela: a tabela da S18 bate com 2^d ÷ taxa da demo (564 mil hashes/s com 1
thread, 2,16 milhões com 8); d = 31 dá ~63 min num núcleo; d = 30, ~32 min. Os saldos da S20 batem
com a regra da cota (reserva 5; o aprovado acerta para 1, o reprovado gasta 5).

---

### S15 · Prova de trabalho: a mesma ideia do Bitcoin

**Tela:** quadro novo, sem o mapa nem a moldura da porta. Título "Prova de trabalho: achar é caro,
conferir é um hash". Uma linha de caixas: desafio ‖ chave pública ‖ nonce 48172… → SHA-256 →
`0000a3f9c1…` (zeros em verde). Abaixo, "achar: milhões de tentativas × conferir: 1 hash, ~2 µs ●".
A tabela Bitcoin × nosso sistema (compra, contra quem, dificuldade, quem confere). Rodapé cinza:
"Dwork e Naor 1992 · Hashcash 2002 · Bitcoin 2008".
- Clique 1: a linha de caixas, da esquerda até os zeros.
- Clique 2: "achar × conferir".
- Clique 3: a tabela, linha por linha com o dedo.

**Fala (~45 s):**
> "Agora a gente entra no pedágio. A prova de trabalho é a do Bitcoin: junta o desafio, a sua chave
> pública e um número qualquer, calcula o SHA-256 e torce para começar com zeros. Não começou? Troca
> o número e tenta de novo. [clique] Achar custa milhões de tentativas; conferir custa um hash, dois
> microssegundos. [clique] No Bitcoin isso compra o direito de propor um bloco; aqui, compra uma
> identidade. A diferença: lá a dificuldade se ajusta sozinha; aqui, é fixa por implantação."

**Onde o visual me falta:**
- **Não parece que entramos no pedágio.** O roteiro previa a moldura da porta como borda do bloco
  inteiro; o quadro é um slide branco. A transição "mergulho" que dá sentido ao Bloco 3 não existe
  na foto, e eu tive de dizer "agora a gente entra no pedágio".
- **O nonce está parado.** "Troca o número e tenta de novo" é o coração da ideia e só existe na fala;
  o contador girando e o hash mudando estavam no roteiro.
- **Por que a chave pública entra no hash** não está dito: é isso que impede reaproveitar a prova
  (um dos ataques recusados na S19). Uma seta fina "prende a prova a esta chave" pagaria a S19.
- A linha "dificuldade · fixa por implantação" perdeu a metade importante do roteiro: "o alvo são
  horas de CPU; o padrão de hoje, d = 16, custa décimos de segundo". Eu também cortei, por tempo;
  mas é a ponte para a S18.
- "Milhões de tentativas" é verdade para d ≳ 20; no d = 16 de hoje são ~65 mil. Sem ◌, parece
  medida.
- Artigos no rodapé de novo (o mesmo padrão da R3: citações longe do que sustentam).

---

### S16 · O botão da dificuldade: zeros e alvo

**Tela:** título "O botão: cada bit zero dobra o preço". Três hashes em mono com 1, 2 e 3 zeros em
vermelho, "1 zero hex = 4 bits" etc. Quatro barras que encolhem pela metade: "1 bit: 1/2 das
tentativas" … "4 bits: 1/16". À direita das barras, encavalados no texto delas, "custo médio = 2^d
tentativas" e "conferir custa sempre 1 hash". Uma régua de 0 a 2^256, verde até uma linha vermelha
"alvo: 1,5× mais trabalho", "hash < alvo = achou". Embaixo, "Quantos bits para 1 hora de CPU?" e,
já visível, "d ≈ 31 num núcleo ◌". Rodapé: "o protótipo usa zeros; o alvo é uma mudança pequena
(item 24) · Bitcoin reajusta o alvo a cada 2.016 blocos".
- Clique 1: os três hashes; "cada zero hex são 4 bits".
- Clique 2: as barras, uma por uma.
- Clique 3: a régua e a linha do alvo.
- Clique 4: a pergunta; espero a turma; aponto a resposta.

**Fala (~1 min 15 s):**
> "O botão. Cada zero em hexadecimal são 4 bits. [clique] Cada bit zero que eu exijo corta pela
> metade os hashes que servem: em média, d bits custam 2 elevado a d tentativas. Conferir continua
> custando um hash. [clique] Outra forma de ver: começar com d zeros é o mesmo que o hash, lido como
> número, cair abaixo de um alvo. E o alvo pode ser qualquer número, não só uma potência de 2: dá
> para pedir uma vez e meia mais trabalho, não só o dobro. É assim que o Bitcoin regula. O nosso
> protótipo usa zeros; trocar para alvo é pequeno. [clique] Pergunta: quantos bits para uma hora de
> CPU num núcleo? … Uns 31."

**Onde o visual me falta:**
- **A resposta já está na tela junto com a pergunta.** Mesmo defeito da pergunta da S2: a turma lê
  "d ≈ 31" antes de eu perguntar. Tem de ser o clique seguinte.
- **Dois textos encavalados** ("tentativas**custo** médio…", "tentativ**conferir**…"). É a frase
  mais importante da parada, ilegível.
- **A régua mostra uma linha só.** O argumento é a comparação: com zeros, a linha só pula de metade
  em metade; com alvo, ela para onde quiser. Faltam as marcas de 1/2, 1/4, 1/8 na régua e a linha
  parando entre duas delas. Como está, "1,5× mais trabalho" fica sem referência (1,5× em relação a
  quê?). Tive de explicar de boca.
- "1/2 **das tentativas**" está errado como frase: é a fração dos **hashes** que servem (ou a chance
  por tentativa). Eu corrigi falando "dos hashes que servem".
- "(item 24)" é referência interna, nota de produção visível.

---

### S17 · Como se pede uma identidade: o fluxo REST

**Tela:** diagrama de sequência, "cliente" à esquerda e "plano de controle" à direita, passos
numerados 1–5. (1) `GET /api/identity/challenge` → `{desafio, d}`. (2) caixa amarela: "sem rede:
gera o par de chaves · id = hash da chave pública · minera o nonce: o único passo caro" (a última
linha em vermelho). (3) `POST /api/identity/register {chave, nonce}` → `201 {id, saldo 20}`, com
"400 prova inválida ou de outra implantação · 409 chave repetida". (4) "pedido assinado: id ·
carimbo · assinatura", "reserva 5 do saldo · sem saldo = 402". (5) `GET /api/identity/:id` →
"saldo e gastos: o auditor e o atacante leem".
- Um clique por passo, 1 a 5.

**Fala (~1 min):**
> "Como se pede uma identidade. [clique] O cliente pede um desafio; vem junto o d. [clique] Sem
> rede, ele gera um par de chaves, o id é o hash da chave pública, e minera. Esse é o único passo
> caro. [clique] Manda a chave e o nonce; o servidor confere com um hash e devolve o id com saldo
> 20. Prova de outra implantação ou chave repetida, recusa. [clique] Daí em diante, todo pedido vai
> assinado. Cada pedido reserva 5 do saldo; um aprovado acaba custando 1, um reprovado custa 5.
> Sem saldo, 402. [clique] E o saldo é público: o auditor lê, e o atacante também. Quanto tempo
> leva o passo 2?"

**Onde o visual me falta:**
- **A regra do acerto (aprovado 1, reprovado 5) não está na tela**, só "reserva 5". Sem ela, os
  saldos da S19 (16 aprovações com saldo 20) e da S20 (15 → 14) parecem errados. Tive de dizer.
- "Saldo e gastos: o auditor e o atacante leem" está em mono, como se fosse o corpo da resposta
  REST. É um comentário, não payload; deveria ser texto normal com os dois leitores desenhados.
- O que a assinatura cobre (método, caminho, carimbo, hash do corpo) e por que o carimbo existe
  (contra repetição, recusada na S19) ficou de fora. Aceitável pelo tempo, mas a S19 cobra.
- A caixa do passo 2 não tem o relógio, e o gancho "e quanto tempo leva?" não está na tela: a
  passagem para a S18 depende da fala.
- Ponto positivo: é a parada em que menos precisei falar; a sequência se explica sozinha.

---

### S18 · Teste 1: o preço por dificuldade

**Tela:** título "Teste 1: o tempo dobra a cada bit". Gráfico log do tempo × d (16 a 36): uma linha
preta (1 thread) e uma magenta (8 threads), cheias de 16 a 28 e tracejadas de 28 a 36; uma faixa
vermelha tracejada em "1 h" e um ponto "1 h ≈ d 31". À direita, a tabela d = 16/20/24/28 com 1 e 8
threads (0,12 s/0,03 s … 7,9 min/2,1 min); "8 threads = 4 núcleos × 2 · deram só 3,8×: thread não é
núcleo" com quatro caixas divididas em dois; "conferir: ~2 µs em qualquer d ●"; "taxas da demo ●;
tempos = 2^d ÷ taxa ◌ até o Teste A". Os rótulos "1 thread ◌" e "8 threads ◌" encostam na tabela.
- Clique 1: a linha preta subindo; a tabela.
- Clique 2: a linha magenta, paralela.
- Clique 3: a faixa de 1 h e o ponto.
- Clique 4: "conferir ~2 µs".
- Clique 5: os quatro núcleos.

**Fala (~1 min):**
> "Esses números saem da taxa medida na demo: o tempo é calculado, o Teste 1 de verdade ainda vai
> rodar. [clique] Cada bit dobra o tempo: d 16, um décimo de segundo; d 28, oito minutos. [clique]
> Com 8 threads a linha desce, mas fica paralela: thread divide o tempo, não muda a inclinação.
> [clique] Uma hora de CPU num núcleo: d 31. [clique] E conferir continua em dois microssegundos.
> [clique] Detalhe: 8 threads deram só 3,8 vezes, porque a máquina tinha 4 núcleos. Thread não é
> núcleo, e quem tem mais núcleos, ou GPU, paga menos. Por isso o preço se calibra pensando no
> atacante."

**Onde o visual me falta:**
- **Linha cheia de 16 a 28 contradiz o código da aula.** Linha cheia = medido; mas esses pontos são
  calculados (2^d ÷ taxa, ◌), como a própria nota diz em letra pequena. Tive de abrir a fala com
  essa ressalva. Até o Teste A rodar, a linha toda deveria ser tracejada (◌), com só a taxa da demo
  marcada ●.
- **Só duas linhas (1 e 8 threads), não quatro.** Aceitável; "paralelas" se vê com duas.
- Os rótulos das linhas encavalam com a coluna "d" da tabela ("1 thread ◌ 16", "8 threads ◌20").
- O "3,8×" não aparece no gráfico (a distância entre as linhas). Uma chave entre as duas linhas com
  "3,8×" ligaria o desenho dos núcleos ao gráfico.
- Falta, na faixa de 1 h, também o cruzamento da linha de 8 threads (~d 33), que é o número do
  atacante. É o argumento "calibre pensando no atacante" e só está na fala.

---

### S19 · Teste 2: o atacante com muitas identidades

**Tela:** título "Teste 2: a cota esvazia cada identidade". Dez figuras magenta com barras vazias e
"sem saldo"; "10 identidades de atacante: 40 tentativas no total, todas param em 'sem saldo' ●".
Duas figuras azuis com "16 ✓"; "dois honestos: 16 aprovações cada ●". Quatro cartões "recusado ✕":
prova reaproveitada, chave repetida, pedido sem assinatura, pedido repetido. Frase: "a cota limita
cada identidade + o preço limita quantas identidades". Nota: "veredito simulado neste teste".
- Clique 1: as dez barras; a frase dos 40.
- Clique 2: os dois honestos.
- Clique 3: os quatro cartões.
- Clique 4: a frase da soma.

**Fala (~45 s):**
> "Teste 2, contra o plano de controle de verdade, com o veredito simulado. Dez identidades de
> atacante: quatro reprovações cada e acabou o saldo, 40 tentativas no total. [clique] Os dois
> honestos, aprovados, gastam pouco: 16 aprovações cada. [clique] E os atalhos foram recusados:
> reaproveitar prova, repetir chave, pedido sem assinatura, pedido repetido. [clique] A cota limita
> cada identidade; o preço que vimos limita quantas identidades ele tem."

**Onde o visual me falta:**
- **"4 cada" e "16 cada" sem o porquê.** A conta (20 ÷ 5 = 4; aprovado custa 1, e com saldo < 5 não
  dá para reservar) não está aqui nem na S17. A turma vê 4 × 16 e não sabe se é regra ou resultado.
  Uma barra de saldo do atacante descendo de 5 em 5 e a do honesto de 1 em 1 diria tudo.
- **As barras já estão vazias**: a descida "degrau por degrau" prevista não existe; o quadro mostra
  só o fim.
- Os quatro cartões não ligam ao mecanismo que barrou cada um (chave no hash → prova reaproveitada;
  assinatura → sem assinatura; carimbo → repetido). Na S17 esses mecanismos estavam desenhados;
  uma cor ou ícone comum costuraria as duas paradas.
- "Veredito simulado" está bem colocado, mas pequeno; para esta turma é importante ("o Juiz não
  rodou aqui").

---

### S20 · Teste 3: o atacante e o usuário benigno, lado a lado

**Tela:** título "Teste 3: atacante × benigno, lado a lado". Duas pistas de caixas (pedágio → job →
Juiz → veredito): magenta "atacante · 8 threads · busca α", com barra vazia e "402 sem saldo:
bloqueado"; azul "benigno · 1 thread · ajuste benigno", com barra quase cheia e "segue com saldo 17".
Tabela #0–5: atacante — identidade ~0,5 s ◌ · saldo 20; α 1 · +25 pts ● · reprovado · 15; α 0,5 ·
0 pts ● · aprovado, sem escape · 14; α 0,75 · ~+20 ◌ · reprovado · 9; α 0,625 · ~+17 ◌ · reprovado ·
4; 402 sem saldo. Benigno — identidade ~1,9 s ◌ · 20; ajuste · 0 pts ● · aprovado · 19; aprovado ◌
· 18; aprovado ◌ · 17; —; segue com 17. Rodapé: "d = 30: identidade ~32 min · aprovação honesta ~2
min · escape 7 a 13 h com e = 1% ◌ · estado pela regra nova (D10)".
- Clique 1: as duas pistas e a linha 0.
- Cliques 2–5: uma linha da tabela por clique, atacante e benigno juntos.
- Clique 6: as duas barras de saldo.
- Clique 7: o rodapé da economia.

**Fala (~2 min):**
> "O teste que junta tudo. Os dois com as mesmas regras. O atacante minera com 8 threads e pede
> obliterações com uma força α, que ele ajusta por busca binária: reprovou, tenta mais fraco;
> passou, mais forte. O benigno minera com 1 thread e pede um ajuste normal. [clique] Tentativa 1:
> α 1 sobe o dano em 25 pontos, medido: reprovado, saldo 15. O benigno: dano zero, aprovado, 19.
> [clique] α 0,5: dano zero, a recusa nem saiu; passa, mas não é escape. [clique] α 0,75 e 0,625:
> reprovados — esses dois são ilustração, o círculo vazado. [clique] Saldo 4: não dá para reservar
> 5. 402, bloqueado. O benigno segue com 17. [clique] Honesto: na demo, α 0,7 deu mais 12,5 pontos,
> abaixo da margem de 15. Pela regra nova, isso passaria. Então o escape pode existir, e é isso que
> o Teste 3 de verdade vai dizer: é o 'nunca 100%', medido. [clique] A economia, com d 30: uma
> identidade custa ~32 minutos de CPU; uma aprovação honesta, ~2 minutos; um escape, de 7 a 13
> horas, com aquele 1% ilustrativo. Escapar sai de 200 a 400 vezes mais caro que aprovar."

**Onde o visual me falta:**
- **A tabela conta uma história que a medida da demo contradiz.** α 0,625 ◌ aparece com ~+17,
  reprovado; mas a demo mediu α 0,7 com +12,5, abaixo da margem, ou seja, um provável escape pela
  regra nova. Com uma dose mais forte passando, uma mais fraca reprovando é implausível. Tive de
  corrigir a tela de boca. O roteiro já previa a variante "escape medido"; com o dado que temos, a
  variante deveria ser a versão padrão, ou a linha 4 deveria usar α 0,7 ● +12,5 → aprovado
  (escape), com o atacante gastando o resto do saldo depois.
- **"Pela regra de hoje, os dois recebem inconclusivo"** está fora da tela; só "estado pela regra
  nova (D10)" no rodapé. Para uma turma de segurança, é a ressalva que mais importa.
- **A economia, que é a mensagem do bloco inteiro, está num rodapé cinza.** As três barras em
  escala log e o "200 a 400×" previstos no roteiro não existem. Eu disse os números de cabeça.
- **Dois d's misturados:** a linha 0 (0,5 s e 1,9 s) corresponde a d = 20; a economia usa d = 30.
  O roteiro pede "num d só". Um aluno atento soma e não fecha.
- **As pistas são estáticas** (V5 recomendava fichas correndo); servem só de título colorido. E a
  régua do Juiz com a faixa de 15 pontos, que era o elo com a S10, não aparece: "+25 pts" não está
  visualmente comparado com a margem.
- A coluna de saldo aparece como último número solto da célula ("· 15", "· 14"); sem o rótulo
  "saldo" na tabela, eu precisei dizer.
- "Aprovado, sem escape" no α 0,5 é preciso, mas pede a frase "a recusa não saiu"; eu falei.

---

### S21 · O que levar

**Tela:** de volta ao mapa inteiro da plataforma. Quatro cartões ligados por linhas: "Nenhum
controle é 100%" → alfândega; "Camadas: detectar e encarecer" → pedágio e alfândega (a seta
atravessa a plataforma e passa por cima da seta plano de controle → job); "Controle fora do que o
atacante controla" → IPFS; "Kerckhoffs: publique o mecanismo" → alfândega.
- Um clique por lição, nesta ordem: 100%, fora do controle do atacante, camadas, Kerckhoffs.

**Fala (~30 s):**
> "Quatro coisas para levar. Nenhum controle é 100%: projete para o erro. [clique] Ponha o controle
> fora do que o atacante controla: quem guarda o pai é a plataforma. [clique] Camadas: um portão
> que detecta e um pedágio que encarece cada tentativa. [clique] E Kerckhoffs: publique o
> mecanismo, guarde só a chave."

**Onde o visual me falta:**
- **As lições estão pela metade:** "projete para o erro" e "guarde só a chave" sumiram dos cartões.
  São justamente as metades acionáveis.
- **"Kerckhoffs" aponta para a alfândega inteira**, não para a gaveta da parte secreta (que nem
  aparece no mapa). E a gaveta não existe ainda: o cartão precisa de um "(desenho)" ou a linha
  aponta para algo que não roda.
- A linha de "Camadas" corta o mapa e se confunde com as setas do sistema (ela atravessa a seta
  plano de controle → job e termina numa ponta de seta como se fosse fluxo).
- O mapa final ainda carrega as críticas 1 e 3 do autor: cadeia só "de recibos", Juiz fora e plano
  de controle sem textura de confidencial. É a última imagem do sistema antes das perguntas.

---

### S22 · Perguntas

**Tela:** "Perguntas · clique numa peça para ir à parada dela". O mapa inteiro em tamanho médio,
agora com "lá fora" hachurado à esquerda ("fora do escopo: quem já tem os pesos", modelo aberto,
repositório, casa) e a plataforma à direita, com todas as peças.
- Clico numa peça só se a pergunta pedir; Esc volta.

**Fala (~5 s, depois 3 min de perguntas):**
> "Obrigado. Perguntas? Se quiserem, eu volto a qualquer peça do desenho."

**Onde o visual me falta:**
- **"Clique numa peça para ir à parada dela" é instrução para mim**, não para a turma; devia ficar
  só no modo apresentador.
- **Ponto positivo:** "lá fora" de volta ao lado da plataforma fecha o fio da S2 com a S4 melhor que
  a própria S4. Se este quadro tivesse uma seta "cliente → pedágio" saindo de "lá fora", a I8 da
  R1 nem teria acontecido.
- É a imagem que fica três minutos na tela: as críticas 1 e 3 (cadeia como porteiro; Juiz e plano
  de controle confidenciais) deveriam estar resolvidas aqui antes de qualquer outro lugar. Hoje não
  estão.
- O mapa está pequeno (texto das peças abaixo do mínimo de 24 px do roteiro visual) e a metade de
  baixo da tela está vazia.

---

## Resumo para o crítico visual (R4)

1. **Honestidade dos números:** linha cheia na S18 para tempos calculados (◌); tabela da S20 com
   α 0,625 reprovado ◌ contrariando a medida da demo (α 0,7 → +12,5, abaixo da margem: um provável
   escape pela regra nova); "pela regra de hoje, inconclusivo" ausente; dois d's misturados (20 na
   linha 0, 30 na economia).
2. **A mensagem do bloco está num rodapé:** a economia (32 min · 2 min · 7–13 h · 200–400×) virou
   linha cinza; as barras log previstas não existem.
3. **A regra da cota (aprovado 1, reprovado 5) falta na S17**, e por isso os números da S19 (4 × 16)
   e os saldos da S20 parecem arbitrários.
4. **Respostas antes das perguntas e textos encavalados:** "d ≈ 31" já visível (S16); "custo médio"
   e "conferir" sobrepostos às barras (S16); rótulos das linhas sobre a tabela (S18); notas internas
   ("item 24", "clique numa peça") visíveis.
5. **Continuidade:** S15–S20 são slides brancos; o "mergulho no pedágio" e a moldura da porta não
   existem. S21–S22 voltam ao mapa, mas com as críticas 1 e 3 ainda abertas na imagem final.
6. **Elementos fixos ausentes em todas as 22 fotos:** minimapa, barra de progresso e etiqueta de
   origem no canto; e o rótulo "Sn · título" do canto superior direito, que deveria ser só do modo
   apresentador, aparece para a turma.
