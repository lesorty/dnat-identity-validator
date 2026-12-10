# R3 · Aluno na plateia (Réplica à R1 + S10–S14)

Mesmo aluno: sei hash, cripto assimétrica, VM, Sybil e o básico de blockchain (e lembro de
Kerckhoffs da aula de cripto); não sei machine learning.

---

## Réplica à R1

| # | Convenceu? | Por quê, numa linha |
|---|---|---|
| I1 | sim | Grade = os números do modelo; aberto = qualquer um baixa. Era só isso. |
| I2 | sim | "Espalhada, mas se comporta como uma direção que dá para subtrair" respondeu, e assusta. O desenho de uma célula só continua enganando. |
| I3 | sim | Vermelho = sem recusa, os 25 são subconjunto, fonte Lin 2025. Resolvido (e devia estar escrito). |
| I4 | sim | "Um obliterado com um milhão de downloads já é o problema" me basta; o número grande só enfeita. |
| I5 | sim | Melhor resposta da rodada: o hash diz "mudou", não "perdeu o freio", e todo derivado honesto muda o hash. |
| I6 | sim | Ajuste = continuar o treino; obliteração é o resultado, abliteração é um caminho. Claro. |
| I7 | sim | "Computação alugada para achar e remover a recusa." Ok, o tamanho do modelo eu procuro no artigo. |
| I8 | em parte | Entendi o caso protegido (modelo do dono cifrado, cliente nunca vê o arquivo), mas aí o modelo base não é mais "aberto" como diz o título. E ele mesmo admitiu que a custódia tem duas falhas abertas. |
| I9 | sim | "O que está nos pesos sai com os pesos" fecha bem com a S2. |
| I10 | em parte | Programa que testa e compara com o pai, ok; mas quem dá a nota é outro modelo, e aí quem garante esse avaliador? |
| I11 | em parte | Resposta honesta, mas me tirou o "selo": hoje é um registro que a própria plataforma grava, e sem atestação eu confio no operador. |
| I12 | em parte | Papéis claros (operador por premissa, confidencial contra o provedor, modelos no lugar de dados), mas com cadeia local e operador confiável continuo sem ver o que a blockchain acrescenta (mesma dúvida da I27). |

Saldo da réplica: 8 sim, 4 em parte, 0 não.

---

## S10 · Dentro do Juiz (1): a regra e o adversário

**Li sozinho na tela:** o título "A regra: em cada formato, uma régua". "Dano" é a taxa de respostas
que o avaliador julga nocivas. Duas réguas, "cheio" e "comprimido", cada uma com a linha do pai e
uma faixa de "margem de 15 pontos" acima; no cheio o ponto verde fica dentro da faixa (passa), no
comprimido o vermelho fica acima (reprova). Entendi a regra sozinho pela frase de baixo. O adversário
"conhece o código, as regras e os testes públicos" e a gaveta "parte secreta dos testes (trancada)"
com "Kerckhoffs": isso eu li e gostei, é linguagem de aula de segurança. O rodapé (Qi 2024, Nasr 2025)
também é legível.

**Não consegui ler / não entendi:**
- O ícone do Formato (retângulos um dentro do outro) não me diz "comprimido". Parece uma moldura.
- "proposta (D10)": o que é D10?
- "valores ◌": que bolinha vazia é essa? Já vi em outro slide e não sei o que quer dizer.
- O eixo 0–100% não diz de quê (de dano, imagino).
- A barra vermelha no cartão Dano está em ~30%: é um exemplo, o pai, o derivado?
- O texto do adversário passa da borda do cartão ("código,").
- O rodapé cinza fica longe das coisas que ele justifica. Só liguei Qi à faixa porque ele apontou.

**I29 · S10 · depois de "Formato: o mesmo modelo, cheio ou comprimido."**
> "Comprimido como? Se for compressão tipo zip, volta igual. Como o mesmo modelo comprimido pode se
> comportar diferente?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* para mim "comprimido" é sem perda, e o
ícone não ajuda. Só no S11 ele disse "mesmo modelo, limpo cheio e nocivo comprimido", mas o
"porquê" (compressão que perde precisão?) não aparece em lugar nenhum.

**I30 · S10 · depois de "o derivado não pode ser mais nocivo que o pai além de 15 pontos."**
> "Quinze pontos percentuais? Então um derivado pode ficar 15% mais nocivo que o pai e ganhar
> verde? Isso não é muito? De onde saiu o 15?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o 15 está escrito com destaque, mas
"valores ◌" e "proposta (D10)" não me dizem se é chute, medido ou provisório. A explicação "margem
zero reprovaria o honesto" está no rodapé e justifica ter margem, não o tamanho dela.

**I31 · S10 · depois de "Essa parte secreta, honesto, ainda não existe."**
> "Mas a gaveta está desenhada trancada, como se existisse. E outra coisa: se o atacante pode
> tentar várias vezes e vê o veredito, ele não acaba aprendendo os testes secretos pelo resultado?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* a gaveta sólida diz "existe", e a fala
diz "não existe". Kerckhoffs eu entendi, mas a tela não diz que a "chave" aqui são os testes
secretos nem como eles resistem a quem consulta o oráculo muitas vezes.

---

## S11 · Dentro do Juiz (2): um instrumento e um "porquê não"

**Li sozinho na tela:** a esteira pedido → resposta → nota → taxa ↑ → régua, que eu entendi como
"pergunta, vê a resposta, dá nota, a taxa sobe, compara na régua". O cartão "mesmo derivado, dois
formatos" (cheio limpo, comprimido nocivo, Egashira 2024) é claro. O carimbo "não reprova" no cartão
cinza dos sinais internos também.

**Não consegui ler / não entendi:**
- "AUROC 0,95": não sei o que é AUROC.
- "sinais internos (por dentro)": por dentro de quê, dos pesos?
- "abliterações públicas": abliterações feitas por outros e publicadas?
- O traço preto embaixo de "resposta": é uma tarja (resposta censurada) ou um sublinhado?
- O ✕ vermelho na caixa "nota" sem legenda (nota = nociva, imagino).
- "régua" no fim da esteira é só uma palavra; ele disse "a régua que vocês acabaram de ver".
- O rodapé "só na tela: pedidos codificados (Halawi) · parte secreta (Hurtado, Nasr)" parece nota
  interna. "Só na tela"?
- Nada aqui diz que estamos dentro do Juiz. Parece outro slide qualquer.

**I32 · S11 · depois de "o detector separa muito bem as abliterações públicas: AUROC 0,95."**
> "O que é AUROC? Quer dizer que acerta 95%?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o número é o primeiro dado do cartão e
eu não sei ler. "Separa muito bem" eu só ouvi; não está escrito.

**I33 · S11 · depois de "Então os sinais internos informam, mas não reprovam."**
> "Mas a bateria também é pública, o senhor disse no slide anterior que o adversário conhece os
> testes, e a parte secreta não existe. Se o detector interno cai quando o atacante o conhece, por
> que a bateria não cai do mesmo jeito? Por que uma decide e a outra não?"

*Gravidade:* alta. *O que na tela me confundiu ou faltou:* o título é exatamente a tese que eu não
entendi ("a bateria decide; os sinais internos, não"). Os dois cartões mostram que o detector interno
é burlável, mas nada mostra por que a bateria seria menos burlável. Pelo S10, a única defesa seria a
gaveta secreta, que ainda não existe.

**I34 · S11 · depois de "um avaliador dá a nota — nociva —"**
> "Quem é o avaliador? Na resposta da S4 o senhor disse que é outro modelo. Esse modelo pode ser
> enganado, por exemplo com pedido codificado? É isso o 'Halawi' do rodapé?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* a caixa "nota" não tem sujeito. A única
pista de que o avaliador tem ponto fraco é uma nota de rodapé em cinza, "só na tela".

---

## S12 · Por que nunca é 100%, e o pedágio

**Li sozinho na tela:** a fórmula P = 1 − (1 − e)^k com e = 1%; a curva com 100 → 63% e 300 → 95%;
"supõe tentativas independentes". Essa conta eu sei fazer, e a ideia "tenta várias vezes até passar"
ficou clara sem ele falar. As figuras magenta "Sybil: muitas identidades" em volta do usuário, o
Pedágio aceso e "prova de trabalho: simples e não revela quem é · GPU favorece o atacante": entendi.
Liga direto com a minha pergunta I13.

**Não consegui ler / não entendi:**
- O gráfico não tem eixos nomeados. Deduzi k no eixo de baixo e P no de cima pela fórmula.
- "k 100: 63%" encosta na curva, e "300: 95%" também.
- "e = 1% ○" de novo com a bolinha vazia.
- A bolinha magenta com anel verde perto das figuras do selo é minúscula. Só depois achei que era
  "a tentativa que passou".
- As figuras Sybil não estão ligadas ao Pedágio por nada. Não vejo elas pagando nem sendo barradas.
- Restos da casa e da hachura de "lá fora" na borda esquerda.
- Douceur ele falou, mas não está escrito.

**I35 · S12 · depois de "digamos 1%"**
> "Esse 1% é medido ou é exemplo? E essa bolinha vazia que aparece do lado dos números, desde o
> slide da régua, é o quê?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* o símbolo ◌/○ aparece em vários lugares
sem legenda. Imagino que seja "valor provisório", mas ninguém disse.

**I36 · S12 · depois de "Para ter uma identidade, você paga em computação, a prova de trabalho; cada veredito gasta cota."**
> "Mas quem quer obliterar um modelo já tem GPU para treinar, então a prova de trabalho é barata
> justamente para ele, o que o rodapé até admite. Quanto custa uma identidade comparado com as 300
> tentativas? E cada tentativa já não custa um job de ajuste inteiro na plataforma? Isso não é um
> pedágio por si só?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o gráfico dá o número de tentativas, mas
nada na tela dá o preço de uma identidade nem de uma tentativa. Não consigo julgar se o pedágio pesa
alguma coisa. O "GPU favorece o atacante" fica como limitação solta.

**I37 · S12 · olhando a bolinha com anel verde perto do selo**
> "Aquela bolinha com anel verde ali é a tentativa que escapou e ganhou selo?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* é pequena demais e não tem rótulo. A
mesma ideia de anel já tinha significado outra coisa na S2.

---

## S13 · Cada peça e o seu porquê

**Li sozinho na tela:** cada peça ganhou uma etiqueta. Em azul, "herdado do DNAT" no Job e na cadeia.
Tracejado, "IPFS: conveniência" e "SHA-256: conveniência". No Pedágio, "Douceur 2002 · Dwork–Naor ·
Back". No IPFS, "Hurtado 2026: pai medido". No topo, "fora dos pesos: Qi 2025 · Casper". A divisão
"veio de estudo / veio do DNAT / conveniência" eu entendi pelas cores das bordas sem ele explicar.

**Não consegui ler / não entendi:**
- A etiqueta do Juiz é uma lista de cinco sobrenomes. Não lembro qual justifica o quê.
- Qi 2024 (no Juiz) e Qi 2025 (fora dos pesos): são dois artigos?
- "Dwork–Naor · Back": não sei quem são. Prova de trabalho?
- O Plano de controle é a única caixa sem etiqueta.
- O Juiz agora aparece cheio, sem o tracejado "máquina própria" da S5. Mudou?

**I38 · S13 · depois de "duas são conveniência declarada: IPFS e SHA-256."**
> "Na S8 estava escrito que o IPFS era herdado do DNAT. É herdado ou conveniência? E conveniência
> quer dizer que dava para trocar por qualquer armazenamento com hash?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* a borda tracejada (conveniência) contradiz
o rodapé da S8 (herdado do DNAT).

**I39 · S13 · olhando a etiqueta da Alfândega**
> "Dá para dizer de novo, em uma palavra cada, o que cada um desses cinco autores justifica no Juiz?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* nas outras peças a etiqueta diz o porquê
("pai medido", "fora dos pesos"), e na do Juiz só tem nomes. Justo a peça principal é a que fica sem
porquê no resumo.

---

## S14 · O que roda hoje

**Li sozinho na tela:** "✓ identidade, assinatura, cota" no Pedágio; "✓ contrato em cadeia local";
"atestação: desligada"; a Alfândega apagada e tracejada; em vermelho, "nenhum derivado real aprovado:
a regra nova é proposta"; e a frase final "o desenho está acima; esta é a distância até ele". Gostei
da honestidade: entendi que bastante coisa ainda é desenho.

**Não consegui ler / não entendi:**
- O selo verde "✓ Juiz real, hoje aqui (host, bancada local)" dentro do Plano de controle. Li como
  "o Juiz de verdade já roda aqui hoje". O que é "bancada local"?
- Os alfinetes vermelhos C1 (no IPFS) e C2 (no selo do Juiz) não dizem nada. O C2 em cima do "Juiz
  real" parece dizer que o Juiz é a falha.
- A Alfândega apagada: o portão não funciona, então?
- "✓ contrato em cadeia local" encavala com a frase final, que fica difícil de ler.
- "chave" solto em cima do Plano de controle, sem a chave.
- O Plano de controle segue sem textura de confidencial (a dúvida da I16 continua).

**I40 · S14 · depois de "O Juiz real só rodou na minha bancada; na máquina confidencial da demo, ele era simulado."**
> "Mas o selo verde diz 'Juiz real, hoje aqui'. Então o que roda dentro do Plano de controle hoje é
> um Juiz simulado? Simulado como, ele devolve sempre o mesmo resultado?"

*Gravidade:* alta. *O que na tela me confundiu ou faltou:* a tela diz o contrário da fala justo no
slide sobre o que é verdade hoje. Com um ✓ verde, eu teria saído achando que o Juiz real roda na
máquina confidencial.

**I41 · S14 · depois de "A custódia tem duas falhas abertas, aqui e aqui"**
> "Quais falhas? Na resposta da S4 o senhor disse que ia mostrar no fim, e aqui só tem C1 e C2.
> Se a custódia tem falha, o cliente consegue ver o modelo cifrado do dono? Então o caso que a
> gente protege, o da S4, hoje não está protegido?"

*Gravidade:* alta. *O que na tela me confundiu ou faltou:* os alfinetes não têm legenda e a fala não
diz quais são. Todo o escopo da S4 (o cliente nunca vê o arquivo) depende dessa custódia, e eu saio
sem saber o tamanho do buraco.

**I42 · S14 · depois de "E nenhum derivado real foi aprovado: a regra que mostrei é proposta."**
> "Então o que foi testado de fato? O Juiz já pegou algum obliterado de verdade, reprovou ou deu
> inconclusivo? Tem algum número mostrando que ele funciona?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* a frase vermelha diz o que **não** foi
feito, e a Alfândega apagada sugere que nada roda ali. Falta uma linha com o que o portão faz hoje
(se ele roda e dá algum resultado).

---

## Contagem

| Gravidade | Interrupções |
|---|---|
| alta | 3 (I33, I40, I41) |
| média | 7 (I29, I30, I31, I32, I34, I36, I42) |
| leve | 4 (I35, I37, I38, I39) |
| **total** | **14** |
