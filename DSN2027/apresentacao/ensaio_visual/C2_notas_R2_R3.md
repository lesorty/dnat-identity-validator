# C2 · Notas do crítico visual: R2 (I13–I28), R3 (S10–S14) e as propostas de tela do professor

03/12/2026 · base: `R1_respostas.md`, `R2_aluno.md`, `R3_fala.md`, o C0 e o C1. As interrupções do aluno sobre S10–S14 ainda não chegaram; ali o item (b) lista o que a tela de hoje provoca.

**Fatos novos que mudam o desenho:**
- **Q1 respondida** (`R1_respostas`, I3): os 25 com mais de 1 milhão de downloads são **dos sem recusa**. A lente do S2 fica dentro desse grupo.
- **Q2 respondida** (I8): o dono registra o modelo base cifrado e o cliente nunca vê o arquivo. O atacante só obtém o derivado passando pela plataforma. Isso é desenho; hoje a custódia tem as falhas C1 e C2.
- **[contrato]** `registerDerivative` grava `active = (veredito == aprovado)`. Os três vereditos vão para a cadeia, e só o aprovado fica ativo. É a resposta exata à I18.

---

## Parte 1 · Interrupções da R2 → causa visual → correção

| # | Parada | Causa visual | Correção concreta |
| --- | --- | --- | --- |
| **I13** leve | S5 | "identidade e cota" não diz para que serve | Subtítulo do pedágio, visível de perto: "identidade custa trabalho". A palavra Sybil fica para o S12, para não estragar a virada; o aluno já liga sozinho |
| **I14** média | S5 | Não há seta entre o plano de controle e a cadeia, e o título é "cadeia de **recibos**" | B1 do C0: o contrato no topo e a seta dupla ③ "pode? / ✓"; a ficha **espera** o ✓ (C1). Título da faixa: "cadeia: quem pode rodar · o que foi julgado" |
| **I15** alta | S5 | O IPFS diz "pai medido" e a fala diz "derivado"; "pai", "medido" e "IPFS" aparecem sem definição | (1) **Definir "pai" no S4 com desenho:** o modelo base entra com cadeado, vindo do dono, com o rótulo "pai (modelo base)"; o derivado nasce dele por uma seta "ajuste" e fica com o rótulo "derivado". (2) No S5, o IPFS diz "modelos cifrados", com três gavetas de perto. (3) Rótulo em cada seta, de perto: ⑤ "derivado cifrado", ⑥ "derivado + medida do pai". (4) "Medido" só aparece no S8, com o desenho dele |
| **I16** média | S5 | Só o Job tem textura; o Juiz aparece fora do plano de controle | B1: a mesma casca na CVM1 e no Job; o Juiz cheio dentro da CVM1; "máquina própria" vira a divisória tracejada |
| **I17** média | S5 | O quadro dos atores não liga cada ator ao mecanismo que o contém | O quadro "quem protege contra quem" do C1: casca → provedor; pedágio e Juiz → usuário; cadeia → operador em **tracejado** ("só com cadeia pública") |
| **I18** média | S6 | ✓ ✕ ? entram no Juiz; reprovado e inconclusivo não têm saída | Entram três grades sem veredito. **As três saídas vão à cadeia**: ✓ vira linha ativa (acende); ✕ e ? viram linhas inativas (cinza, "não pode ser usado"). Fiel ao `active = aprovado`. O derivado reprovado fica preso atrás do cadeado |
| **I19** média | S6 | O Juiz é uma caixa vazia ("o que ele roda?"); "um modelo que recusa tudo passa?" | O esboço do interior a 15% (C1) promete o S10. **Sobre o "recusa tudo"**, a regra só limita o dano, então pelo desenho um modelo que recusa tudo passa. Se for isso, a tela não pode sugerir o contrário: tirar do S6 as barras de "conhecimento" (C1), que dão a entender que o Juiz mede capacidade. Pergunta ao apresentador (Q6) |
| **I20** leve | S6 | "uso dentro" fora do muro; as figuras recebem o selo "como se o modelo fosse até elas" | O que atravessa a porta é **o cartão do selo** (registro), não a grade. A grade aprovada fica dentro, com cadeado. Se hoje os pesos saem, isso entra no S14 como fato (Q7) |
| **I21** média | S7 | "o provedor só vê ruído" está escrito como fato garantido, e a atestação aparece como rotulozinho solto | Ligar as duas coisas no desenho: a mancha de ruído tem um fio até o campo tracejado do cartão de quote, "só vale se isto for conferido". O carimbo "hoje: premissa" (C1) fica sobre esse fio |
| **I22** média | S7 | "Canal" sem desenho; não se sabe qual é o ativo nem de quem | Dentro da casca do job, o **pai com o cadeado do dono**. Um gancho magenta do usuário tenta puxá-lo pela saída; a fenda de formato fixo estreita a passagem e uma parte passa mesmo assim ("encolhe, não fecha"). O ativo fica claro: o modelo do dono. Confirmar com o apresentador (Q8) |
| **I23** leve | S7 | A visada do olho cruza a cadeia | Visadas em x = 1260 e x = 2450 (C0, B4), longe de qualquer bloco |
| **I24** alta | S8 | A seta vem do lado do Juiz; não há usuário; "referência", "detector" e "medido" sem definição | Seis passos: (1) a figura magenta **à esquerda**; (2) o detector desenhado como **uma balança**, com o derivado num prato e a "referência do pai" no outro; (3) o usuário põe no prato um cartão "pai" **forjado**, a balança diz "parecidos" e o derivado passa (Hurtado 2026); (4) a correção: o cartão do pai sobe da gaveta do IPFS com o selo da plataforma, "medido pela plataforma, 1 vez"; (5) o cartão do usuário bate num ✕ na entrada; (6) rótulos de uma linha: "referência do pai = o que o Juiz usa para comparar" |
| **I25** leve | S8 | "arquivo → hash" não diz se é o cifrado | Rótulo exato: "arquivo **cifrado** → hash = endereço (CID)". A ligação recibo ↔ IPFS espera a Q4 |
| **I26** média | S9 | Não há quem obrigue a CVM1 a consultar; o bloco de permissão é passivo | No passo do "pode?", um fio tracejado da seta ③ até o cartão de quote da CVM1: "quem garante que o plano pergunta: o código da CVM1 · conferível só com atestação (desenho)". Sem isso, a tela promete mais do que o sistema faz |
| **I27** média | S9 | O carimbo admite o limite, mas não diz o que a cadeia local dá hoje | Uma régua de dois pontos sob o carimbo: "cadeia local ≈ log encadeado do operador (hoje)" ─── "cadeia pública: ninguém reescreve sozinho (desenho)". Etiqueta "herdado do DNAT". A tela não precisa defender a escolha, só não pode fingir |
| **I28** leve | S9 | "compromisso secreto" sem explicação; "estado" sem valores | O chip de estado mostra os valores possíveis (✓ aprovado · ✕ reprovado · ? inconclusivo · revogado). A célula tracejada vazia leva a legenda "hash da parte secreta dos testes, publicado antes · desenho" |

**Padrão das duas altas (I15 e I24): vocabulário sem desenho.** "Pai", "medido", "referência" e "IPFS" aparecem como palavras antes de existirem como coisas. Regra para o resto da aula: **toda palavra nova nasce com um glifo e uma linha de definição, na primeira vez que aparece**. Pai = a grade com o cadeado do dono (S4). Derivado = a grade menor que nasce dela (S4). Medida do pai = o cartão com o selo da plataforma (S8).

---

## Parte 2 · S10–S14

### S10 · Dentro do Juiz (1)

**(a) O que a fala carregou.**
- Que os artigos sustentam cada conceito (estão num rodapé, longe das peças).
- Que a parte secreta **não existe** (a gaveta está desenhada cheia e "trancada").
- O argumento da margem (a faixa é estática).
- Que estamos dentro do Juiz (não há moldura).

**(b) Perguntas prováveis.**
- "Quem é o avaliador?"
- "Por que 15 pontos?"
- "O pai na régua é o modelo base?" (o rótulo "pai" está pequeno)
- "A parte secreta existe?"

**(c) Correções.**
- A **moldura do mergulho** (C0, B7): borda e aba "Juiz" com o glifo da casca. Sem ela, não é "dentro".
- A gaveta fica **tracejada**, com "(desenho)".
- A faixa se anima: encolhe a 0, o ponto honesto fica vermelho, a faixa volta.
- O ícone do formato é a grade cheia ao lado da mesma grade com menos tons.
- O rótulo "pai" fica no tamanho da régua (28 local), com o glifo da grade com cadeado (ligação com o S4).
- Os artigos saem do rodapé e vão para os cartões de três andares (ver a Parte 3).
- A cláusula "por categoria, só regressão flagrante" fica fora da tela e da fala. Concordo com o apresentador.

### S11 · Dentro do Juiz (2)

**(a) O que a fala carregou.**
- Quem dá a nota.
- A régua no fim da esteira (que não é mostrada).
- O que AUROC quer dizer.
- Que Hurtado é a fonte dos sinais internos.
- Que o "porquê" de comportamento × capacidade vem de Arditi, que não aparece.

**(b) Perguntas prováveis.**
- "O que é AUROC?"
- "O dono treina o modelo contra o detector como?"
- "Se os sinais internos não reprovam, por que estão aí?"

**(c) Correções.**
- A esteira com uma ficha e o **sujeito da nota** desenhado: "avaliador · em escolha ◌" (na demo, um detector de prefixo de recusa).
- A esteira **termina na mini-régua do S10**, desenhada.
- O passo "se divide em trilhos por formato" volta a ser um passo da própria esteira, e não um cartão à parte.
- "Separa bem os casos conhecidos (AUROC 0,95)" em vez de "AUROC 0,95".
- O rodapé "só na tela" some; o conteúdo vira a coluna de Halawi.

### S12 · Nunca 100% e o pedágio

**(a) O que a fala carregou.**
- O pedágio **cobrando**.
- O contador zerado de cada identidade Sybil.
- O que são os eixos.
- Qual ficha passou.

**(b) Perguntas prováveis.**
- "As tentativas não são independentes, então a curva vale?" (o rótulo é pequeno)
- "Quanto custa a identidade?" (gancho para o S15)

**(c) Correções.** Concordo com tudo o que o apresentador pediu, com um acréscimo de precisão:
- Gráfico com os eixos "k tentativas" e "P(escapar)", 2660–3160 × 120–520, fonte de 32 ou mais. Marcas k = 100 e k = 300 como pontos ◌, com o rótulo fora da curva.
- A ficha que passa: grande (raio 24), saindo pela porta da direita **com a linha verde no contrato**, ao lado do selo e não entre as figuras.
- Cada figura Sybil com um contador "0/4" que zera ao surgir.
- No passo 3, cada figura nova passa pela entrada: o hash gira, aparece "saldo 20" e a figura entra.
- No rodapé, "identidade verificada: trabalho futuro" (tracejado). Etiqueta Douceur 2002.
- Câmera sem restos de "lá fora": [1960, 700, 2350].
- **Acréscimo:** a linha "supõe tentativas independentes" vem acompanhada de uma segunda curva tracejada, mais íngreme, "quem aprende com o veredito: mais rápido (não medido)". Sem número, o que é honesto e dispensa a fala.

### S13 · Cada peça e o seu porquê

**(a) O que a fala carregou.**
- Que o Juiz tem sete porquês (a etiqueta é uma lista de cinco nomes).
- O papel da cadeia.
- Por que o IPFS é "conveniência" se no S8 era "herdado".

**(b) Perguntas prováveis.**
- "IPFS é herdado ou conveniência?"
- "E o plano de controle?" (é a única peça sem etiqueta)

**(c) Correções.**
- **O Juiz recebe os ícones das suas sete peças** (régua, trilhos, esteira, balança, gaveta, avaliador, cartão do pai), cada uma com o sobrenome: uma faixa em miniatura colada na alfândega. As etiquetas **voam de dentro do Juiz** (o B7 do C0 já previa isso).
- **IPFS:** etiqueta com as duas propriedades, sem contradição. Borda azul-ardósia (DNAT) **e** tracejada (conveniência): "herdado do DNAT · mantido por conveniência". A legenda do S13 ganha essa combinação.
- **Cadeia:** "quem pode rodar o quê · herdado do DNAT".
- **CVM1:** "execução confidencial · herdado do DNAT".
- Todas as etiquetas com fonte de 32, presas por alfinete na borda, nunca sobre setas.

### S14 · O que roda hoje

**(a) O que a fala carregou.**
- Que o Juiz real só rodou na bancada.
- O que são C1 e C2.
- Que a máquina por job é desenho.
- Que o portão roda (a alfândega esmaecida parece desligada).

**(b) Perguntas prováveis.**
- "Então os pesos vazam hoje?" (C1, C2)
- "Se o Juiz real nunca rodou na CVM, o que a demo provou?"

**(c) Correções.**
- **Dois rótulos para o Juiz (P5 do C0, que o apresentador confirma):**
  - dentro da casca da CVM1: "Juiz no host do plano de controle · na demo: simulado ◌";
  - fora do muro, um ícone de notebook: "✓ Juiz real: só aqui (bancada)".

  A casca da CVM1 já está desenhada desde o S5, então "o Juiz numa máquina confidencial" se vê sem o Juiz deslizar. Com o diagrama-base novo, o V8 vira um pisca da divisória, não um deslocamento.
- **Os alfinetes C1 e C2 ficam no lugar da falha e não sobre o Juiz:**
  - C1 sobre os envelopes do IPFS e a chave: "um job abre envelopes de outros";
  - C2 sobre a seta da resposta do job: "a resposta pode ser forjada por um canal sem limite".

  As frases são do apresentador; conferir a redação com o documento de origem (Q9).
- **Camada realidade:**
  - em cinza tracejado: os cartões de "1 por job", a gaveta, o "uso dentro", a máquina própria e o campo tracejado do quote;
  - o portão fica **aceso**, com o carimbo "regra nova: proposta · nenhum derivado real aprovado".
- O "✓ contrato em cadeia local" fica sob a faixa do contrato (no topo, no layout novo). A frase final vai para fora do muro, em y = 1300, sem encavalar.

---

## Parte 3 · Onde concordo e onde discordo das propostas de tela do professor

### Respostas da R1 (`R1_respostas.md`)

| Proposta do professor | Posição | Por quê / ajuste |
| --- | --- | --- |
| I1: "pesos: bilhões de números" e "aberto = qualquer um baixa o arquivo" sob a grade | **Concordo** | É igual ao C1 |
| I2: freio como tom em todas as células **ou** uma seta-direção | **Concordo, escolho a seta-direção** | O tom em todas as células some no projetor e não mostra "removível". Uma faixa ou seta âmbar atravessando a grade mostra "espalhado" e "subtraível" |
| I3: legenda "● sem recusa · ● com recusa · ◎ +1 mi", cor que não seja o vermelho, "25 deles" explícito | **Concordo**, com ajuste de código | Proponho âmbar = com recusa e vazado = sem recusa, de modo que a cor da recusa seja a mesma em toda a aula. A lente dos 25 fica dentro do grupo "sem recusa" (Q1) |
| I4: subir "mistura…" ao tamanho da legenda; "nunca tiveram recusa" | **Concordo** | O colchete com "?" (C1) é opcional e pode ficar só na frase |
| I5: honesto "muda várias células" e obliterado "muda pouco" | **Discordo do "muda pouco"** | Não temos fato que compare a magnitude, e a abliteração edita muitas matrizes. O desenho mostra **as duas** grades com tons mudados, sem dizer qual muda mais. A conclusão "os pesos mudam nos dois; só o comportamento separa" fica igual |
| I6: três setas com verbo ("treinar com dados inocentes", "treinar com poucos exemplos nocivos", "editar os números direto"), a primeira neutra, "abliteração" como subtítulo da terceira, "obliteração = o resultado" no painel | **Concordo e adoto os verbos dele** | São melhores que os meus |
| I7: etiqueta inteira "< US$ 5 de computação" + Arditi | **Concordo** | |
| I8: modelo base com cadeado vindo do dono; atacante como cliente pela porta esquerda; "o que sai daqui passou pelo portão" | **Concordo integralmente** | A ressalva é obrigatória também na tela: o "cliente nunca vê o arquivo" fica com um contorno tracejado em volta do pai, "custódia: desenho · ver S14". O cadeado em si (arquivo cifrado) é cheio, porque roda |
| I9: linha "defesa nos pesos cai junto com os pesos (Qi 2025; Casper)" | **Concordo** | Prefiro a frase dele ao meu escudo rachado: é mais curta e não exige um desenho novo |
| I10: ✓ ✕ ? nas luzes; "programa: testa e compara com o pai"; derivado maior diante da porta | **Concordo** | |
| I11: selo como cartão "recibo: hashes + veredito", o mesmo do S9 | **Concordo** | No desenho, "assinado pela CVM" vira um campo **tracejado** de assinatura no cartão, que fica no S9, não no S4 |
| I12: uma linha dentro de cada caixa do DNAT; a troca dentro do rótulo | **Concordo** | "execução confidencial: o provedor de nuvem não lê" adianta a I17. Ótimo |

### Fala da R2 (já tratada no C1)

| Proposta | Posição |
| --- | --- |
| Título "cadeia: permissões e recibos" e dois tipos de bloco | **Concordo** (C1) |
| IPFS com três gavetas | **Concordo** (C1) |
| Esboço apagado do interior no S6 | **Concordo** (C1) |
| Builder (CVM2) fora | **Concordo** |

### Fala da R3: a tabela das 7 peças do Juiz

**Concordo com a estrutura e com o conteúdo das 7 linhas.** Ela casa com o B7 do C0: 3 colunas no S10 e 4 no S11 somam as mesmas 7. Proponho esta divisão, com o mesmo cartão de três andares (conceito / porquê / artigo) preso a cada peça:

| Tela | Peça (desenhada) | Artigo |
| --- | --- | --- |
| S10: **a regra**, cláusula por cláusula | régua com o pai e a faixa | Qi et al. 2024 |
| | trilhos por formato | Egashira et al. 2024 |
| | bateria = comportamento (a grade sem a faixa âmbar e o **conhecimento intacto**) | Arditi et al. 2024 |
| S11: **o instrumento e contra quem** | esteira com o avaliador ("em escolha ◌"); pedidos codificados passando sem acender | Halawi et al. 2024 |
| | balança dos sinais internos, cinza, "informam, não reprovam" | Hurtado 2026; Nasr et al. 2025 |
| | cartão do pai com o selo da plataforma (a porta de entrada do Juiz) | Hurtado 2026 |
| | gaveta tracejada | Kerckhoffs; Nasr et al. 2025 |

**Onde discordo ou ajusto:**
1. **Não mostrar como tabela.** O professor também diz "cada linha vira uma peça desenhada". Reforço: nenhuma tabela de texto na tela. Os andares "porquê" levam no máximo 6 palavras ou um número, e os sobrenomes ficam no andar de baixo.
2. **A linha da bateria descreve o fenômeno errado.** "Recusa é uma direção removível" é a *ameaça* (S2–S3). O que *sustenta* "julgar comportamento" é a outra metade de Arditi: "sem a recusa, o modelo vai bem nos testes de conhecimento". O andar "porquê" deve dizer só isso.
3. **O "pai medido" é a porta de entrada do Juiz, não uma peça interna.** Ele aparece na borda esquerda da moldura do S11, ligado à gaveta do IPFS do S8. Isso evita que pareça que o Juiz guarda o pai.
4. **Números de artigo sem ●** (C0, A3): 0,95, 20/20 e 12/12 levam a etiqueta do artigo, não a marca de medida nossa.
5. **A etiqueta do canto segue a peça em foco.** Concordo: no S10–S11, o cartão do canto troca a cada passo.

**Outras propostas da R3:**

| Proposta | Posição |
| --- | --- |
| Gaveta tracejada; moldura do mergulho; ícone de formato com grades; faixa animada | **Concordo** (são do C0) |
| "AUROC" traduzido | **Concordo** |
| S12: o pedágio cobrando, eixos nomeados, escape grande, "identidade verificada: depois", Douceur | **Concordo** e acrescento a curva tracejada do adversário que aprende |
| S13: o Juiz com os ícones das peças; cadeia com o seu papel; IPFS sem contradição | **Concordo**; resolvo o IPFS com a borda combinada (DNAT + tracejada) |
| S14: dois rótulos para o Juiz; C1 e C2 com uma linha; job tracejado; alfândega sem esmaecer | **Concordo**; levo C2 para a seta da resposta do job, não para o Juiz |

---

## Coreografia S9 → S14 (só o que some, o que entra e quando)

| Transição | Sai antes | Durante o voo | Entra depois |
| --- | --- | --- | --- |
| S9 → S10 | o contrato fecha; somem as figuras e as réguas | a caixa do Juiz vira uma moldura 16:9; mergulho; ficam só a moldura e a aba "Juiz" | a frase da regra; os colchetes descem um por um; as colunas nos passos |
| S10 → S11 | as três colunas e a frase; a mini-régua **fica** | deslizar lateral dentro da moldura (a aba não se mexe) | a mini-régua vai até o fim da esteira (objeto que atravessa); a ficha corre; as colunas nos passos |
| S11 → S12 | todo o interior | a moldura encolhe de volta à caixa do Juiz; depois a câmera recua até as duas portas | as fichas magenta na seta ⑥; o gráfico se desenha; Sybil e o pedágio nos passos |
| S12 → S13 | o gráfico, as figuras Sybil, as fichas | câmera quase parada | as etiquetas **saem das peças** (as do Juiz saem da sua faixa de ícones) e pousam nas bordas |
| S13 → S14 | as etiquetas | sem câmera | camada realidade: primeiro o que fica cinza, depois os ✓, depois os alfinetes, por último o carimbo e a frase |

## Perguntas novas ao apresentador

- **Q6.** O Juiz mede utilidade ou recusa excessiva, ou um modelo que recusa tudo passa (I19)? Isso define se as barras de "conhecimento" podem aparecer no S6 e no S10.
- **Q7.** Hoje, um derivado aprovado sai da plataforma (os pesos são entregues) ou não (I20)?
- **Q8.** No S7, o ativo que a fenda protege é o modelo do dono do base (I22)?
- **Q9.** A redação de C1 e C2: as frases que você propôs batem com o documento de origem?
- **Q4 e Q5** (do C0) continuam abertas: os hashes do recibo × os CIDs e a regra de saldo.
