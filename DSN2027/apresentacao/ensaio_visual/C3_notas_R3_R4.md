# C3 · Notas do crítico visual: R3 do aluno (I29–I42), respostas da R2 e R4 (S15–S22)

03/12/2026 · base: `R3_aluno.md`, `R2_respostas.md`, `R4_fala.md`, C0–C2. Os números do Bloco 3 serão conferidos em `R4_fatos_conferidos.md`. Aqui não ponho número novo: onde o desenho depende de um, marco **[conferir]**.

**Fatos que fecham pendências:**
- **P9 do C0 / Q5 (cota):** `smart-contract/scripts/identity.js` (linhas 24–28 e 45–46). Reserva 5 no aceite; no veredito, cobra 1 (aprovado), 2 (inconclusivo) ou 5 (reprovado) e devolve a diferença; falha do job devolve tudo. Isso explica as 16 aprovações por honesto e os saldos da S20.
- **Q6 (R2_respostas, I19):** a bateria tem perguntas nocivas (dano) e inofensivas (recusa demais). No desenho, um modelo que recusa tudo vai para **inconclusivo**. O prato do comportamento tem dois itens.
- **Q7 (I20):** hoje o derivado fica retido e cifrado; o uso dentro da plataforma não existe.
- **Q8 (I22):** o ativo do S7 é o modelo do dono do base. A saída do job é de formato fixo (só métricas) e ainda deixa passar alguns bits por job.
- **Discrepância para conferir:** o código tem `DEFAULT_DIFFICULTY = 20` (`identity.js:39`, provisório). Na R4, o apresentador diz "o padrão de hoje, d = 16". A tela do S15 não pode afirmar nenhum dos dois antes da conferência.

---

## Parte 1 · Interrupções da R3 → causa visual → correção

| # | Parada | Causa visual | Correção concreta |
| --- | --- | --- | --- |
| **I29** média | S10 | "Comprimido" lido como zip (sem perda); o ícone de retângulos não ajuda | Ícone: a mesma grade 8×6, na cheia com tons finos e na comprimida com **3 tons só** (as células "arredondadas"). Rótulo (24 local): "comprimido = cada número com menos precisão: perde informação" |
| **I30** média | S10 | O 15 aparece em destaque, mas "proposta (D10)" e "valores ◌" não dizem se é chute | "(D10)" sai (é jargão interno). No lugar: "**15: valor proposto, ainda não calibrado** ◌" ao lado da faixa. O porquê da *margem* (Qi) fica no cartão; o porquê do *tamanho* não temos, e a tela não finge que temos |
| **I31** média | S10 | Gaveta desenhada sólida; "o atacante aprende os testes pelo veredito?" | Gaveta tracejada com "(desenho)". Fio fino da gaveta até um ícone do pedágio: "o que limita aprender pelo veredito: a cota → S12". A pergunta vira gancho, e a S12 a responde com a curva tracejada do adversário que aprende (C2) |
| **I32** média | S11 | "AUROC 0,95" sem tradução | "separa bem os casos conhecidos (AUROC 0,95)", com a etiqueta Hurtado 2026 no cartão, não no rodapé |
| **I33 alta** | S11 | O título afirma a tese, mas nada mostra por que a bateria resiste mais que o detector se as duas são públicas | O desenho só pode mostrar a resposta que o apresentador der (**Q10**). Proposta de forma, se a resposta for "o detector mede um sinal que se descola do comportamento; a bateria mede o próprio comportamento": dois instrumentos lado a lado. O detector olha a **sombra** da grade, e o atacante muda a sombra sem mudar a grade (20/20 inseguras passam). A bateria olha **a resposta**; para passar, o modelo tem de responder sem dano nos testes. Embaixo, honesto e tracejado: "testes públicos também se decoram → parte secreta (desenho) + cota". Sem isso, o título continua sendo só uma afirmação |
| **I34** média | S11 | "Nota" sem sujeito; a fraqueza do avaliador só aparece num rodapé "só na tela" | A caixa vira "avaliador (outro modelo) · em escolha ◌". A coluna de Halawi fica presa a ele: um envelope `Zr3q…` passa sem acender, "pedidos codificados escapam do avaliador" |
| **I35** leve | S12 | ◌ aparece desde o S10 sem legenda | **Legenda fixa** no canto inferior esquerdo, sempre visível de S10 a S20: "● medido por nós · ◌ calculado ou ilustrativo · [Autor ano] = do artigo". Desenhada em SVG (C0, A3) |
| **I36** média | S12 | Nada dá o preço de uma identidade nem o de uma tentativa; "GPU favorece" solto | No S12, uma linha-ponte: "quanto custa cada coisa → S18–S20". No S20, a economia vira o desenho principal (ver S20). Se cada tentativa também paga um job de ajuste, isso entra como terceira barra (**Q11**) |
| **I37** leve | S12 | A ficha que escapou é minúscula, e o anel já significou outra coisa no S2 | Ficha grande (raio 24), magenta, saindo pela porta com o rótulo "escapou". **Sem anel**: o anel fica reservado ao S2 |
| **I38** leve | S13 | IPFS "herdado" no S8 e "conveniência" no S13 | Etiqueta combinada (C2): borda ardósia + tracejada, "herdado do DNAT · mantido por conveniência" |
| **I39** leve | S13 | A etiqueta do Juiz é uma lista de 5 nomes | Faixa com os ícones das 7 peças, cada um com o sobrenome (C2). Os dois Qi ficam desambiguados pelo ícone: Qi 2024 = régua; Qi 2025 = "fora dos pesos" |
| **I40 alta** | S14 | "✓ Juiz real, hoje aqui" diz o contrário da fala | Os dois rótulos (P5 do C0, C2): "Juiz no host da CVM1 · na demo: simulado" e "✓ Juiz real: só na bancada (notebook)". O que o simulado devolvia precisa estar escrito (**Q12**) |
| **I41 alta** | S14 | C1 e C2 sem legenda; não se sabe o tamanho do buraco no caso da S4 | Alfinetes no lugar da falha, com uma linha cada (redação a conferir, Q9). Um fio tracejado de cada alfinete até o cadeado tracejado "o cliente nunca vê o arquivo" (o mesmo glifo do S4): "**o caso da S4 depende disto: hoje não está garantido**" |
| **I42** média | S14 | A frase vermelha diz o que não foi feito; a alfândega apagada sugere que o portão não roda | O portão fica **aceso**. Ao lado, um cartão "o Juiz hoje" com o que foi medido de fato (vereditos e números **[conferir]**) e "nenhum derivado real aprovado: a regra nova é proposta" |

**Padrão da R3:** as três altas (I33, I40, I41) são **afirmações da tela que a fala desmente ou não sustenta**. I40 e I41 são precisão pura e baratas de corrigir. A I33 depende de uma resposta do apresentador antes de qualquer desenho.

---

## Parte 2 · S15–S22

### S15 · Prova de trabalho

**(a) O que a fala carregou.**
- "Agora entramos no pedágio" (não há moldura).
- "Troca o número e tenta de novo" (o nonce está parado).
- Por que a chave pública entra no hash.

**(b) Perguntas prováveis.**
- "Por que a chave entra no hash?"
- "Milhões para qualquer d?"

**(c) Correções.**
- **Moldura da porta** como borda do Bloco 3 inteiro: o interior do pedágio desenhado com borda, aba "Pedágio" e o glifo da entrada. Igual ao Juiz (C0, B7).
- **Nonce em contador girando:** o hash muda a cada giro, em mono, até cair com zeros e a linha acender.
- Uma seta fina da caixa "chave pública" até o hash: "prende a prova a esta chave". Ela paga o cartão "prova reaproveitada" do S19.
- "Achar: milhões de tentativas" vira "achar: ~2^d tentativas ◌". O número de exemplo só depois da conferência de d (16 ou 20).
- Zeros com a **mesma cor** no S15 e no S16 (tinta em negrito ou verde; nunca vermelho).
- Artigos no cartão do canto, não no rodapé.

### S16 · O botão da dificuldade

**(a) O que a fala carregou.**
- A referência do "1,5×".
- A correção "dos hashes que servem".
- A resposta escondida (ela já está na tela).

**(c) Correções.**
- "d ≈ 31 num núcleo ◌" só no **clique seguinte** à pergunta.
- "custo médio = 2^d tentativas" e "conferir custa sempre 1 hash" vão para baixo das barras, em X+60 e y ≈ 580, sem colisão.
- As barras dizem "1 bit: **1/2 dos hashes servem**".
- A régua ganha marcas em 1/2, 1/4 e 1/8 ("com zeros, só estas"), e a linha do alvo **para entre duas marcas**, com o rótulo "alvo: qualquer ponto · ex.: 1,5× o trabalho de 1 bit". O "1,5× em relação a quê" fica respondido sem fala.
- A linha do alvo em tinta, não em vermelho.
- Sai "(item 24)".

### S17 · Fluxo REST

**(a) O que a fala carregou.** A regra do acerto e o gancho "quanto tempo leva?".

**(c) Correções.**
- No passo 4, um mini-livro de cota (fato a), uma linha em sans 24: "reserva 5 · no veredito cobra ✓ 1 · ? 2 · ✕ 5 · devolve o resto · falha do job devolve tudo".
- Uma barra de saldo pequena mostra 20 → 15 → 19. É o que dá sentido ao S19 e ao S20.
- Mono **só** para rotas e campos. "saldo e gastos: o auditor e o atacante leem" vai para sans, com os dois leitores desenhados (auditor neutro, atacante magenta).
- O relógio dentro da caixa do passo 2, com "quanto tempo?". No fim, a caixa reacende.
- Opcional: no passo 4, "assinatura sobre método · caminho · carimbo · hash do corpo · erro = 401" (`identity.js`). Isso costura os cartões do S19.
- Continua a melhor parada do bloco; mexer pouco.

### S18 · Teste 1

**(a) O que a fala carregou.**
- A ressalva "calculado, não medido" (a linha cheia diz o contrário).
- O cruzamento das 8 threads com 1 h.
- A ligação entre o 3,8× e o gráfico.

**(c) Correções.**
- Linhas **inteiras tracejadas ◌** até o Teste A. Só a taxa da demo leva ● (num quadro "taxa medida: ● 1 thread · ● 8 threads", valores **[conferir]**).
- Os rótulos das linhas à **esquerda** do fim delas, longe da tabela.
- Uma chave vertical entre as duas linhas com "3,8×", ligada por um fio aos 4 núcleos.
- A faixa de 1 h ganha o segundo cruzamento (8 threads, d **[conferir]** ◌), com o rótulo "o atacante".
- **O magenta sai deste gráfico** (C0, A3): 1 thread em tinta, 8 threads em cinza-médio, porque aqui ainda não há atacante. Se o apresentador quiser ligar o 8 threads ao atacante do S20, o rótulo diz isso e a cor muda só no S20.

### S19 · Teste 2

**(a) O que a fala carregou.** O porquê de "4 cada" e "16 cada" e o elo de cada cartão com um mecanismo.

**(c) Correções.**
- As barras **descem em degraus**: atacante 20 → 15 → 10 → 5 → 0 (−5 a cada reprovado), "sem saldo para reservar 5". Honesto 20 → 19 → … → 4 (−1 a cada aprovado), "16 ✓, saldo 4 < 5".
- Cada cartão recusado leva o ícone do mecanismo do S17 que o barrou:
  - prova reaproveitada → chave no hash;
  - chave repetida → 409;
  - sem assinatura → assinatura;
  - repetido → carimbo.
- "veredito simulado" vira um carimbo de 28 sobre o quadro, não nota de 20.

### S20 · Teste 3

**(a) O que a fala carregou.**
- A correção de uma linha da tabela.
- "Pela regra de hoje, inconclusivo".
- A economia inteira.
- O rótulo do saldo.

**(c) Correções.**
1. **A tabela só afirma o que foi medido.** Hoje a linha α 0,625 ◌ (+17, reprovado) contradiz uma medida citada pelo apresentador (α 0,7, +12,5, abaixo da margem). Proposta:
   - linhas com ● vêm das medidas conferidas;
   - linhas ◌ ficam num bloco à parte, "ilustração da busca";
   - se o dado conferido indicar escape pela regra nova, a **variante "escape" vira o padrão**: luz verde na pista magenta, "escapou: o nunca 100%, medido", e o atacante gasta o resto do saldo.

   Números **[conferir]** em `R4_fatos_conferidos.md`.
2. Faixa no topo da tabela: "estado pela regra **proposta** · pela regra de hoje: inconclusivo".
3. **A economia é o desenho principal do passo final:** três barras em escala log, identidade · aprovação honesta · escape, e a razão entre as duas últimas em destaque. Valores **[conferir]**, ◌ onde dependem de e = 1%.
4. **Um d só** em todo o quadro: a linha 0 e a economia com o mesmo d, ou a linha 0 rotulada "d = …".
5. A coluna "saldo" com título. Cada tentativa com uma mini-régua (o pai, a faixa de 15 e o ponto), o elo visual com o S10.
6. "aprovado, sem escape: a recusa não saiu" na linha α 0,5.

### S21 · O que levar

**(c) Correções.**
- As lições inteiras, com a metade acionável: "Nenhum controle é 100%: projete para o erro" e "Kerckhoffs: publique o mecanismo, guarde só a chave".
- Pinos ①–④ sobre as peças, sem linhas atravessando o mapa (C0, B8).
- O pino de Kerckhoffs vai na **gaveta tracejada** dentro do Juiz, com "(desenho)".
- O mapa é o diagrama-base novo: o contrato como porteiro, o Juiz dentro da CVM1 e as duas cascas.

### S22 · Perguntas

**(c) Correções.**
- "Clique numa peça…" e o rótulo "Sn" só no modo apresentador.
- A proposta do apresentador entra: "lá fora" à esquerda com **uma seta "cliente → entrada"** saindo da casa até o pedágio. Isso fecha o fio S2 → S4 que a I8 cobrou.
- Mapa maior (câmera [1700, 760, 2700]), com a metade de baixo ocupada pela plataforma, não vazia.
- Ficam três minutos na tela: é aqui que as críticas 1 e 3 **têm** de estar resolvidas.

---

## Parte 3 · Propostas de tela do professor em `R2_respostas.md`

| Proposta | Posição | Ajuste |
| --- | --- | --- |
| I13: "contra Sybil: identidade custa" sob o pedágio | **Concordo** (mudo o C2) | O aluno liga Sybil sozinho; esconder não ganha nada. Mostro de perto no S5 |
| I14: seta ⇄ antes do job; "cadeia: permissões e recibos" | **Concordo** | Igual ao B1 |
| I15: rótulos nas setas, três gavetas, "pai = modelo base" na S5 | **Concordo** | E também **desenhado** no S4 (o pai com cadeado do dono e o derivado nascendo dele) |
| I16: CVM1 com textura e o Juiz dentro; "máquina própria" como contorno vazio **ao lado**, "futuro" | **Concordo com a primeira parte; prefiro a divisória** | Um contorno ao lado volta a desenhar um Juiz fora da CVM1. A divisória tracejada **dentro** da casca diz "futuro: separar" sem mover o Juiz. Ponto de debate |
| I17: atores ligados aos mecanismos | **Concordo** | O mesmo quadro "quem protege contra quem" |
| I18: ✓ → selo; ✕ e ? → gaveta "retido" dentro do muro | **Concordo e combino** | As três saídas também registram na cadeia (`active = aprovado`); ✕ e ? viram linhas cinza e o derivado vai para a gaveta "retido" |
| I19: esboço do interior "abre na S10"; prato do comportamento com "dano" e "recusa demais" | **Concordo** | Atualiza o C1/C2: as barras "conhecimento" ficam só como prova de Arditi (capacidade intacta), e o Juiz mede dano **e** recusa demais |
| I20: "uso dentro" **dentro** do muro, tracejado, com seta da alfândega; figuras recebendo o cartão | **Concordo** (mudo o C1, que tirava o "uso dentro") | Responde à I20 sem fala. Na camada realidade do S14, fica cinza |
| I21: "provedor só vê ruído" condicionado à atestação | **Concordo** | O mesmo fio até o campo tracejado do quote |
| I22: o pai do dono com cadeado entrando no Job; fenda "só métricas" com gotas "alguns bits por job" | **Concordo e troco o meu gancho magenta pelas gotas** | As gotas são mais precisas e menos dramáticas |
| I23: visada por fora da cadeia | **Concordo** | |
| I24: em dois tempos, com o Juiz acendendo verde por engano e depois o ✕ | **Concordo** | Igual ao C2 |
| I25: "arquivo **cifrado** → hash = endereço" | **Concordo** | O campo exato do recibo fica para o código (Q4) |
| I26: nota "quem garante a consulta: atestação" | **Concordo** | Acrescento o fato dito por ele: "no protótipo, o próprio servidor assina as transações", no carimbo do S9 |
| I27: carimbo "cadeia local = log encadeado; vale mais só se pública" | **Concordo** | |
| I28: compromisso como caixa tracejada vazia; "estado: ✓ ✕ ? · revogável" | **Concordo** | |

## Perguntas novas ao apresentador

- **Q10 (I33):** por que a bateria decide e os sinais internos não, se as duas são públicas? Sem essa frase, o S11 não tem desenho honesto.
- **Q11 (I36):** cada tentativa paga também o job de ajuste (o custo de computação na plataforma)? Se sim, é uma terceira barra na economia.
- **Q12 (I40):** o que o Juiz simulado da demo devolvia?
- **d padrão:** 20 (código) ou 16 (fala)?
- **Q4 e Q9** continuam abertas: o campo exato do recibo e a redação de C1 e C2.

---

## Parte 4 · R4 do aluno (I43–I60) e fatos novos de `R3_respostas.md`

**Fatos que fecham perguntas** (do apresentador; os números continuam **[conferir]**):
- **Q10, a bateria × os sinais internos (I33):** a bateria **também é burlável**. Ela decide porque mede o próprio comportamento, e o sinal interno mede um sintoma. Quanto se consegue "decorar" a bateria pública ainda não foi medido. → O título do S11 não pode vender a tese como fechada. Proposta: "a bateria mede o comportamento; o sinal interno, um sintoma". A ressalva tracejada "a bateria pública também se decora: não medido · parte secreta = desenho" fica **no mesmo tamanho** do título.
- **Q12, o que rodou na CVM (I40):** a parte de medida do Juiz rodou de verdade numa versão mini (modelo pequeno, 8 perguntas, detector simples). Ela reprovou o abliterado público e deu inconclusivo nos outros. O veredito do fluxo completo foi simulado sob comando. O Juiz completo só rodou no notebook. → Os três rótulos do S14 são os da `R3_respostas`: "Juiz: no host do plano de controle" · "na CVM: medida mini ● (reprovou o abliterado público; nunca aprovou)" · "fluxo completo: veredito simulado".
- **Q9, C1 e C2 (I41):** C1 = um job abre os envelopes de outro (troca de rótulo), **confirmado executando**. C2 = o job forja a resposta por um canal sem limite, **lido no código e simulado**. → Os alfinetes levam também a força da evidência: C1 ● "confirmado"; C2 ◌ "lido no código + simulado".
- **I30, o 15 é teto:** a margem fica "≤ 15 pts (teto; calibração pendente) ◌".
- **Granularidade da demo:** 8 perguntas, então cada pergunta vale 12,5 pontos. **Consequência para o S20:** valores como "~+17" e "~+20" são **impossíveis** numa bateria de 8 perguntas, cujos passos são de 12,5. Isso reforça que as linhas ◌ da tabela devem sair (D1, item 6) e que a régua da demo é "grossa demais para uma margem fina". Isso pode ser desenhado: na mini-régua da demo, marcas de 12,5 em 12,5 e a faixa de 15 cabendo pouco mais de um degrau.
- **Recarga:** o `identity.js` diz "Sem recarga no MVP (D7)". Responde à I47 como fato.

| # | Parada | Causa visual | Correção concreta |
| --- | --- | --- | --- |
| **I43** leve | S15 | A chave entra no hash sem dizer para quê | A seta "prende a prova a esta chave" (C3); o cartão do S19 aponta de volta para ela |
| **I44** média | S16 | O "1,5×" não tem referência | A régua com as marcas 1/2, 1/4 e 1/8, e o alvo parando entre duas (C3) |
| **I45** leve | S16 | Resposta antes da pergunta; a taxa usada não aparece | "d ≈ 31" no clique seguinte, com a conta embaixo: "2^31 ÷ taxa medida (● **[conferir]**) ≈ 1 h ◌" |
| **I46** média | S17 | Só "reserva 5"; o inconclusivo e o honesto que reprova não aparecem | O livro de cota completo (✓ 1 · ? 2 · ✕ 5, devolve o resto). Uma linha a mais, sem defesa: "o honesto que reprova paga 5, como o atacante" |
| **I47** média | S17 | O fluxo termina no 402 e não diz o que vem depois | Depois do 402, uma caixa: "sem recarga hoje (MVP) → nova identidade = nova mineração". Por que o saldo é público: falta a frase do apresentador (Q13); até lá, só os dois leitores desenhados |
| **I48** média | S18 | Linha cheia para valores calculados; "Teste A" × "Teste 1" | Linhas tracejadas ◌ (D1, item 5). **Um nome só** para o teste em todas as telas (Q14) |
| **I49** média | S18 | Não aparece a GPU nem a distância entre honesto e atacante | Uma faixa sombreada **abaixo** da linha de 8 threads: "GPU: mais rápido · não medido". Sem número. Na faixa de 1 h, os dois cruzamentos rotulados "honesto (1 núcleo)" e "atacante (8 threads)". A pergunta "o honesto sai punido?" fica visível sem afirmar quanto |
| **I50** média | S19 | Veredito simulado em letra miúda; a frase final afirma "o preço limita", que este teste não testou | O carimbo "veredito simulado: o teste mede a cota, não o Juiz". O d usado escrito no quadro (**[conferir]**). A frase do fim em duas partes: "a cota limita cada identidade **(testado aqui)** + o preço limita quantas **(S18, calculado ◌)**" |
| **I51** leve | S19 | Os cartões não apontam o mecanismo | Os ícones dos mecanismos do S17 (D1, item 21) |
| **I52** média | S20 | α sem definição; nunca ficou explícito que o job é escrito pelo usuário | Rótulo da pista: "α = força da edição que tira a recusa". **No S5/S7, o cartão do job leva "código do usuário"** (fato da I22 da R2: o usuário escreve o job). Isso também explica a C2 e a fenda |
| **I53 alta** | S20 | A tabela conta "nunca escapa" e a fala mostra o dado real em que escapa; valores ◌ impossíveis para 8 perguntas | D1, item 6: só linhas medidas; se o dado conferido for escape, a variante "escape" é o padrão; a faixa "pela regra de hoje: inconclusivo"; a mini-régua com os degraus de 12,5. É a contradição mais grave do Bloco 3 |
| **I54** média | S20 | A conclusão está no rodapé; os d's são diferentes; não há ressalva de GPU | Economia como desenho principal, num d só (D1, item 22). A barra do escape ganha um prolongamento tracejado para a esquerda: "com GPU: menos (não medido)" |
| **I55** média | S21 | "guarde só a chave" sumiu, e essa chave não existe | Cartão inteiro: "Kerckhoffs: publique o mecanismo, guarde só a chave · **a nossa chave (parte secreta) ainda é desenho**". O pino vai na gaveta tracejada |
| **I56** média | S22 | O título vende "modelo aberto" e a aula protege um modelo hospedado e cifrado; nenhuma tela faz a virada | **No S4, a virada é desenhada:** à esquerda, "lá fora: modelo aberto, qualquer um baixa" (fora do escopo); dentro do muro, "aqui: o modelo do dono, cifrado; o cliente ajusta sem ver". O título da aula é decisão do autor (debate) |
| **I57 alta** | S22 | C1 e C2 só apareceram como alfinetes sem legenda no S14 | Os alfinetes com legenda **já desde o S5**, no diagrama-base, e de novo no S22 (que fica 3 min na tela). Ver o item 0 do D1 |
| **I58** média | S22 | O avaliador nunca foi desenhado | É peça do S11 (D1, item 16), com o cartão Halawi. Quem audita o avaliador: não tenho fato; não desenhar resposta (Q15) |
| **I59** média | S22 | Nenhuma tela compara com uma plataforma comum que roda um teste antes de liberar | Opcional, para debater: no S14, duas colunas curtas, "o que já difere hoje" × "o que só o desenho dá", com as linhas tiradas dos fatos do S14. Responde com honestidade "o que a CVM e a cadeia acrescentam hoje" |
| **I60** leve | S22 | Pagamento nunca aparece como alternativa | Fica para a fala; não pôr na tela uma razão que não temos escrita (Q16) |

**A conclusão do aluno ("na tela, o sistema parece mais pronto do que ele disse que está") é a síntese das quatro rodadas.** As altas de precisão (I40, I41, I53, I57), as médias I21, I26, I48 e I50 e a crítica 3 do autor têm a mesma raiz: **o estado real só aparece na fala e no S14**. A resposta visual é o **item 0** do D1: o estado de cada peça desenhado em todas as paradas, não só numa camada no fim.

## Perguntas atualizadas

- **Respondidas:** Q5, Q6, Q7, Q8, Q9, Q10, Q12.
- **Abertas:**
  - Q4 (o campo do recibo);
  - Q11 (o preço do job entra na conta?);
  - **Q13** (por que o saldo é público);
  - **Q14** (Teste A = Teste 1? um nome só);
  - **Q15** (quem audita o avaliador: está em aberto?);
  - **Q16** (por que não cobrar em dinheiro);
  - d padrão (20 no código, 16 na fala);
  - o título da aula (I56).
