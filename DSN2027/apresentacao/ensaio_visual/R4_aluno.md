# R4 · Aluno na plateia (Réplica à R2 + S15–S22)

Mesmo aluno: sei hash, cripto assimétrica, VM, Sybil e o básico de blockchain (inclusive prova de
trabalho do Bitcoin); não sei machine learning.

---

## Réplica à R2

| # | Convenceu? | Por quê, numa linha |
|---|---|---|
| I13 | sim | Pedágio contra Sybil, como eu imaginei; e ele cumpriu o "volto com números" na S18–S20. |
| I14 | sim | Admitiu que o desenho só mostra metade: a cadeia autoriza antes e registra depois. Entendi. |
| I15 | sim | Pai = modelo base, medido = testado uma vez e guardado, IPFS = endereço é o hash. Devia ter vindo na S5, mas resolveu. |
| I16 | sim | Vale a fala: o Juiz está dentro do plano de controle, que é confidencial, e tudo rodou numa máquina só. |
| I17 | sim | Confidencial contra o provedor, Juiz/pedágio contra o usuário, cadeia quase nada hoje. Honesto e coerente. |
| I18 | sim | Seta ao contrário; reprovado e inconclusivo ficam retidos, e o reprovado custa mais caro. Faz sentido (e a S17 confirmou). |
| I19 | sim | Perguntas inofensivas medem a recusa demais; quem recusa tudo cai em inconclusivo. Era o que me faltava. |
| I20 | em parte | Honesto ("não vou dizer que os pesos nunca saem"), mas então o selo certifica um ativo que hoje ninguém usa. |
| I21 | sim | "Hoje é premissa", e explicou o que a atestação mudaria (chaves só para quem prova a medida). |
| I22 | sim | Finalmente o ativo: o modelo do dono, e o usuário quer levá-lo. Isso devia estar na S4. |
| I23 | sim | Acidente do desenho, ok. |
| I24 | sim | Quem forja é o usuário e entrega um "original" parecido com o obliterado, e a diferença some. Entendi o ataque. |
| I25 | em parte | "Cada um guarda o par" parece certo, mas ele mesmo deixou para confirmar no código. |
| I26 | em parte | Resposta honesta, mas confirma o buraco: hoje nada obriga a consulta e o servidor assina tudo. |
| I27 | sim | "Com cadeia local, quase não há diferença de um log." É a resposta certa. |
| I28 | sim | Compromisso = hash dos testes secretos publicado antes; o estado é revogável. Claro. |

Saldo da réplica: 13 sim, 3 em parte, 0 não.

---

## S15 · Prova de trabalho: a mesma ideia do Bitcoin

**Li sozinho na tela:** praticamente tudo. Desafio ‖ chave pública ‖ nonce → SHA-256 → hash
começando com zeros; "achar: milhões de tentativas × conferir: 1 hash, ~2 µs"; a tabela Bitcoin ×
nosso sistema (compra, contra quem, dificuldade, quem confere). É matéria que eu já vi, e a tabela
liga com o resto da aula sem esforço. Um dos slides mais claros.

**Não consegui ler / não entendi:**
- O ponto cheio ● depois de "~2 µs". Por exclusão (◌ parecia "provisório"), acho que ● é "medido",
  mas ninguém disse.
- O nonce está parado. Não tem nada mostrando "troca o número e tenta de novo", mas eu sei como
  funciona.
- O rodapé (Dwork e Naor, Hashcash, Bitcoin) finalmente explica o "Dwork–Naor · Back" da S13.
- Não parece que "entramos no pedágio": é um slide branco.

**I43 · S15 · depois de "junta o desafio, a sua chave pública e um número qualquer"**
> "A chave pública entra no hash para a prova ficar presa a ela, né? Para ninguém pegar uma prova
> pronta e usar com outra chave?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* a tela mostra que a chave entra, mas não
diz para quê. Deduzi sozinho e só quero confirmar (depois a S19 mostrou "prova reaproveitada:
recusado").

---

## S16 · O botão da dificuldade: zeros e alvo

**Li sozinho na tela:** 1 zero hex = 4 bits; as barras caindo pela metade (1/2, 1/4, 1/8, 1/16); a
régua de 0 a 2^256 com "hash < alvo = achou". O título "cada bit zero dobra o preço" resume bem.

**Não consegui ler / não entendi:**
- "custo médio = 2^d tentativas" e "conferir custa sempre 1 hash" estão encavalados no texto das
  barras ("tentativascusto", "tentativ…nferir"). Tive de adivinhar as letras.
- "1/2 das tentativas": entendi que é a fração dos hashes que servem, mas a frase diz outra coisa.
- "alvo: 1,5× mais trabalho": mais trabalho que o quê? A régua só tem uma linha.
- "d ≈ 31 num núcleo" já está escrito ao lado da pergunta.
- "(item 24)": nota interna.

**I44 · S16 · depois de "dá para pedir uma vez e meia mais trabalho, não só o dobro"**
> "Uma vez e meia em relação a quê? Na régua tem uma linha vermelha só, não sei onde estariam o
> 'dobro' e a 'metade' para comparar."

*Gravidade:* média. *O que na tela me confundiu ou faltou:* a ideia (alvo é contínuo, zeros só pulam
de 2 em 2) eu entendo de cabeça, mas a régua não mostra as marcas 1/2, 1/4… para a linha parar entre
elas. Do jeito que está, "1,5×" é um número solto.

**I45 · S16 · depois de "Quantos bits para uma hora de CPU num núcleo? … Uns 31."**
> "A resposta já estava na tela antes da pergunta. E como sai o 31: 2^31 dividido pela taxa da
> máquina? Qual taxa?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* a resposta aparece junto com a pergunta, e
a taxa usada na conta só aparece na S18 (e mesmo lá, só "taxas da demo", sem o número).

---

## S17 · Como se pede uma identidade: o fluxo REST

**Li sozinho na tela:** o fluxo inteiro, sem precisar dele: pede desafio, gera par de chaves offline,
id = hash da chave pública, minera, POST com chave e nonce, 201 com saldo 20, os erros 400 e 409,
depois todo pedido assinado com id · carimbo · assinatura, reserva 5, sem saldo = 402, e o GET do
saldo. É o slide que mais se explica sozinho. Entendi "carimbo" como timestamp contra replay.

**Não consegui ler / não entendi:**
- "reserva 5 do saldo": só "reserva". Quanto custa de verdade eu só soube pela fala (aprovado 1,
  reprovado 5).
- "saldo e gastos: o auditor e o atacante leem" está em fonte de código, como se fosse a resposta
  JSON. É comentário?
- O que a assinatura cobre (o corpo? o caminho?) não está.

**I46 · S17 · depois de "um aprovado acaba custando 1, um reprovado custa 5"**
> "E o honesto que reprova sem querer? Na S3 o senhor disse que até um ajuste benigno estraga a
> recusa. Ele paga 5 igual ao atacante? E o inconclusivo custa quanto?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* a regra de preço por resultado nem está
escrita (só "reserva 5"), e o inconclusivo, que é o resultado que a S14 sugere ser o mais comum hoje,
não aparece.

**I47 · S17 · depois de "E o saldo é público: o auditor lê, e o atacante também."**
> "Quando o saldo acaba, o que acontece? Recarrega minerando de novo ou precisa de outra
> identidade? Se for outra identidade, o honesto também paga a mineração inteira a cada 16
> aprovações."

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o fluxo termina no 402 e não mostra
nenhuma recarga. Também não entendi por que deixar o saldo público para o atacante é bom ou neutro.

---

## S18 · Teste 1: o preço por dificuldade

**Li sozinho na tela:** gráfico em escala log de tempo × d (bits zero exigidos), com 1 thread e 8
threads paralelas; a linha de 1 h e "1 h ≈ d 31"; a tabela de 16 a 28 (0,12 s … 7,9 min);
"8 threads = 4 núcleos × 2, deram só 3,8×: thread não é núcleo" com o desenho dos quatro núcleos
divididos; "conferir: ~2 µs em qualquer d". Sei ler gráfico log: reta = exponencial, e entendi
sozinho que "paralela" quer dizer que thread não muda a inclinação.

**Não consegui ler / não entendi:**
- "1 thread ◌" e "8 threads ◌" encostam na coluna d da tabela ("◌16", "◌20").
- A linha é cheia de 16 a 28 e tracejada depois, mas a nota diz "tempos = 2^d ÷ taxa ◌". Cheio
  não era "roda hoje / medido"?
- "até o Teste A": o que é o Teste A? O título diz Teste 1.
- O cruzamento da linha de 8 threads com 1 h (~d 33) não está marcado.

**I48 · S18 · depois de "o tempo é calculado, o Teste 1 de verdade ainda vai rodar"**
> "Então esses pontos não foram medidos? Por que a linha é cheia até 28? Na S5 cheio era 'roda
> hoje'. E o 'Teste A' da nota é este Teste 1?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o código cheio/tracejado diz "medido até
28", e a letra pequena diz "calculado". Só soube porque ele abriu com a ressalva.

**I49 · S18 · depois de "quem tem mais núcleos, ou GPU, paga menos. Por isso o preço se calibra pensando no atacante."**
> "Mas se calibrar para o atacante com GPU pagar uma hora, o honesto com um núcleo paga muito mais
> que uma hora, não paga? Quanto faz uma GPU em d 31? Não é o honesto que sai punido?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o gráfico só tem CPU (1 e 8 threads).
A GPU, que é o atacante de verdade (o rodapé da S12 já dizia), não aparece, e eu não consigo ver a
distância entre honesto e atacante.

---

## S19 · Teste 2: o atacante com muitas identidades

**Li sozinho na tela:** 10 identidades de atacante com a barra vazia, "40 tentativas no total, todas
param em 'sem saldo'"; dois honestos com 16 aprovações cada; quatro atalhos recusados (prova
reaproveitada, chave repetida, pedido sem assinatura, pedido repetido); "a cota limita cada
identidade + o preço limita quantas identidades". Com a regra que ele falou na S17 eu fiz a conta:
20 ÷ 5 = 4 reprovações; o honesto gasta 1 por aprovação até o saldo ficar abaixo de 5, então 16.
Fechou, mas só porque eu ouvi a regra.

**Não consegui ler / não entendi:**
- As barras já aparecem vazias, e não dá para ver a descida.
- "veredito simulado neste teste" está pequeno no pé.
- Cada cartão "recusado" não diz qual mecanismo barrou.

**I50 · S19 · depois de "Teste 2, contra o plano de controle de verdade, com o veredito simulado."**
> "Se o veredito é simulado, o atacante reprova porque o teste mandou reprovar, né? Então o teste
> mostra que a cota esvazia, não que o atacante é pego. E qual d vocês usaram? Se as 10 identidades
> custaram um segundo, o 'preço limita quantas identidades' não foi testado aqui."

*Gravidade:* média. *O que na tela me confundiu ou faltou:* a frase grande do fim diz "o preço limita
quantas identidades", mas a tela não mostra preço nenhum neste teste (nem o d), e "veredito
simulado" está em letra miúda.

**I51 · S19 · olhando os quatro cartões**
> "O 'pedido repetido' foi barrado pelo carimbo, e o 'sem assinatura' pela assinatura, certo? E o
> 'prova reaproveitada' é pela chave dentro do hash?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* os cartões não apontam para o mecanismo da
S15/S17 que barrou cada um. Consigo ligar sozinho, mas só porque prestei atenção.

---

## S20 · Teste 3: o atacante e o usuário benigno, lado a lado

**Li sozinho na tela:** duas pistas iguais (pedágio → job → Juiz → veredito), atacante magenta com 8
threads e benigno azul com 1 thread; a barra do atacante vazia, "402 sem saldo: bloqueado", e a do
benigno quase cheia, "segue com saldo 17". A tabela linha a linha, e o rodapé com a economia em
d = 30. A mensagem "o atacante queima o saldo, o honesto não" eu peguei só pelas barras.

**Não consegui ler / não entendi:**
- "busca α": não sei o que é α.
- O último número de cada célula ("· 15", "· 14") é o saldo, mas a coluna não diz.
- ◌ e ● misturados na mesma tabela: umas linhas medidas, outras não.
- "+25 pts" não está comparado com a margem de 15 da S10. Tive de lembrar.
- A linha 0 diz identidade ~0,5 s e ~1,9 s, e o rodapé diz identidade ~32 min em d = 30. São d's
  diferentes?
- "estado pela regra nova (D10)": D10 de novo.

**I52 · S20 · depois de "pede obliterações com uma força α"**
> "O que é α, quanto da recusa ele tira? E o atacante pede uma obliteração para a própria
> plataforma? Ela roda qualquer job que o usuário mandar?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* α aparece no título da pista e em toda
linha sem definição. Que o job de ajuste é escrito pelo usuário (e pode ser uma obliteração) nunca
ficou explícito antes.

**I53 · S20 · depois de "na demo, α 0,7 deu mais 12,5 pontos, abaixo da margem de 15. Pela regra nova, isso passaria."**
> "Peraí. A tabela diz que α 0,625, mais fraco, deu +17 e reprovou, e na demo α 0,7, mais forte,
> deu +12,5 e passaria? Mais forte passa e mais fraco reprova não faz sentido. Essas linhas são
> inventadas? E se a regra nova é só proposta, quem deu 'reprovado' neste teste?"

*Gravidade:* alta. *O que na tela me confundiu ou faltou:* a tabela conta uma história (o atacante
nunca escapa) e a fala desmente com o dado real (escapou). As linhas 3 e 4 só têm ◌ para dizer
"ilustração". Saio sem saber em qual das duas versões acreditar, justo no teste que "junta tudo".

**I54 · S20 · depois de "Escapar sai de 200 a 400 vezes mais caro que aprovar."**
> "Esse é o resultado principal e está no rodapé cinza. E 7 a 13 horas de CPU é caro mesmo para
> quem quer espalhar um modelo obliterado? Com GPU, não cai para minutos?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* a conclusão do bloco inteiro está na
linha menor da tela, sem barra nem comparação. O d do rodapé (30) não é o da linha 0. E a ressalva
da GPU (S12, S18) não entra na conta do escape.

---

## S21 · O que levar

**Li sozinho na tela:** quatro lições presas às peças do mapa. "Nenhum controle é 100%" na
Alfândega, "Camadas: detectar e encarecer" entre o Pedágio e a Alfândega, "Controle fora do que o
atacante controla" no IPFS (o pai medido pela plataforma), "Kerckhoffs: publique o mecanismo" na
Alfândega. Gostei de voltar ao mapa.

**Não consegui ler / não entendi:**
- A linha de "Camadas" corta a seta Plano de controle → Job e termina numa ponta de seta, como se
  fosse mais um fluxo do sistema.
- A cadeia continua "de recibos", o Plano de controle continua sem textura e o Juiz continua fora
  dele: as correções que ele fez de boca na S5–S9 não chegaram ao mapa final.

**I55 · S21 · depois de "E Kerckhoffs: publique o mecanismo, guarde só a chave."**
> "Mas a 'chave' aqui era a parte secreta dos testes, e o senhor disse que ela não existe. Então hoje
> o sistema publica tudo e não guarda chave nenhuma, e o adversário adaptativo da S10 ganha?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o cartão aponta para a Alfândega inteira
e diz só "publique o mecanismo". A metade "guarde só a chave" e o fato de essa chave ainda não
existir não aparecem.

---

## S22 · Perguntas

**Li sozinho na tela:** o mapa inteiro com "lá fora" de volta ao lado ("fora do escopo: quem já tem
os pesos"). Esse quadro, com os dois lados juntos, finalmente me mostra o escopo que eu não entendi
na S4.

**Não consegui ler / não entendi:**
- "clique numa peça para ir à parada dela": eu não posso clicar, parece instrução para o professor.
- O mapa ficou pequeno, os rótulos das peças são difíceis de ler do fundo da sala, e a metade de
  baixo da tela está vazia.

**Perguntas que eu faria:**

**I56 · S22 · pergunta**
> "O título fala em proteger modelos **abertos**, mas o que vocês protegem é um modelo cifrado
> numa plataforma, que o cliente nunca vê. Isso ainda é modelo aberto? Não seria 'derivados de
> modelos hospedados'?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* a capa e a S2 vendem "modelo aberto, qualquer
um baixa", e o resto da aula protege o caso oposto. Nenhuma tela faz essa virada explicitamente.

**I57 · S22 · pergunta**
> "As duas falhas da custódia, C1 e C2, ainda não sei quais são. Se elas deixam o usuário levar os
> pesos, ele oblitera em casa por cinco dólares e Juiz, pedágio e cota não importam. Elas não deviam
> ser a prioridade número um?"

*Gravidade:* alta. *O que na tela me confundiu ou faltou:* C1 e C2 foram dois alfinetes sem legenda
na S14 (I41) e não voltaram. A promessa da S4, "o cliente nunca vê o arquivo", depende delas.

**I58 · S22 · pergunta**
> "Quem dá a nota é outro modelo. Se o atacante otimiza o derivado contra esse avaliador (pedido
> codificado, por exemplo), o Juiz inteiro cai. Quem audita o avaliador?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o avaliador nunca foi desenhado. Só
existiu numa palavra ("nota") e num rodapé ("Halawi").

**I59 · S22 · pergunta**
> "Com operador confiável e cadeia local, qual é a diferença prática para uma plataforma comum que
> roda um benchmark de segurança antes de liberar o fine-tune? O que a máquina confidencial e a
> cadeia acrescentam hoje para quem usa?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* cada peça teve o seu porquê na S13, mas
nenhuma tela compara a proposta com o que já se faz sem ela.

**I60 · S22 · pergunta**
> "Por que prova de trabalho e não cobrar dinheiro? A plataforma já cobra pelo ajuste, não é? E
> dinheiro não tem a vantagem da GPU."

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* "simples e não revela quem é" (S12)
responde em parte, mas pagamento nunca aparece como alternativa.

---

## Contagem (R4)

| Gravidade | Interrupções |
|---|---|
| alta | 2 (I53, I57) |
| média | 12 (I44, I46, I47, I48, I49, I50, I52, I54, I55, I56, I58, I59) |
| leve | 4 (I43, I45, I51, I60) |
| **total** | **18** (13 nas paradas S15–S21 + 5 perguntas na S22) |

---

## O que levo da aula

1. **Entendi:** a recusa mora nos pesos e sai barato; a proposta guarda o modelo do dono cifrado numa plataforma, passa todo derivado por um Juiz que compara comportamento com o pai (com margem e por formato), e usa prova de trabalho + cota para encarecer as muitas tentativas (Sybil).
2. **Não entendi:** por que a bateria resiste ao adversário que conhece os testes se o detector interno não resiste; o que a cadeia local acrescenta com operador confiável; e quanto disso protege hoje (C1/C2, atestação desligada, Juiz simulado, tabela do Teste 3 contra o dado real).
3. **Mais me ajudaram:** S17 (fluxo REST, se explica sozinha), S15 (prova de trabalho × Bitcoin) e S3 (original × obliterado lado a lado).
4. **Menos me ajudaram:** S4 (apagou o problema e não mostrou o caso protegido), S8 (seta da referência forjada ao contrário e "pai" sem definição) e S14 (selo "Juiz real, hoje aqui" contra a fala, C1/C2 sem legenda).
5. **No geral:** saio achando a ideia boa e o professor honesto sobre os limites, mas a maior parte das ressalvas eu ouvi; na tela, o sistema parece mais pronto do que ele disse que está.
