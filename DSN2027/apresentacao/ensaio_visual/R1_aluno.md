# R1 · Aluno na plateia (S1–S4)

Escrevo como aluno de Segurança de Sistemas: sei hash, cripto assimétrica, VM, Sybil e o básico de
blockchain; não sei machine learning. Só tenho o que o professor fala e o que está no telão.

---

## S1 · Capa

**Li sozinho na tela:** o título ("Protegendo modelos abertos contra a obliteração"), a disciplina e
o ano. Uma grade de quadradinhos cinza com um amarelo, escrito "modelo aberto". Embaixo, "repositório
público" com bolinhas, e o contorno de uma casa.

**Não consegui ler / não entendi:**
- "título provisório · autor e créditos: item 1": parece um lembrete que ficou no slide. Achei que
  ele tinha esquecido de pôr o nome.
- "…á fora" cortado no canto de cima à esquerda: não sei o que é. "Lá fora"? Fora de onde?
- A linha cinza vertical que corta o "s" de "modelos" parece um erro de montagem.
- A casa cortada e as bolinhas no pé parecem pedaços de outro slide.

**I1 · S1 · depois de "Guardem esse quadradinho amarelo: ele vai sumir daqui a pouco."**
> "Professor, rapidinho: essa grade é o modelo? Cada quadradinho é o quê, um parâmetro, um
> neurônio? E 'aberto' é tipo código aberto, qualquer um baixa?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* a grade não diz o que cada quadrado
representa, e "obliteração" aparece no título sem nenhuma pista do que seja. Aceito esperar, porque
ele disse que o amarelo vai sumir.

---

## S2 · O freio vem junto com os pesos

**Li sozinho na tela:** "recusa: comportamento aprendido" apontando para o quadradinho amarelo;
uma seta do modelo até "a casa de quem baixou", onde tem uma cópia com o amarelo; "repositório
público" com muitas bolinhas; os números "17.104 modelos · 11.598 sem recusa · 25 com +1 mi
downloads"; e a pergunta grande da direita. Li a pergunta inteira antes de ele começar a falar.

**Não consegui ler / não entendi:**
- O rótulo "recusa: comportamento aprendido" está colado na borda de cima.
- Bolinhas vermelhas e cinza sem legenda. Chutei que vermelha é "sem recusa" porque é mais ou menos
  2/3 delas, mas é chute. Vermelho, para mim, é "ruim" ou "reprovado".
- Uma bolinha tem um anel preto, e não sei o que ela quer dizer.
- "esquemático · mistura nunca alinhados e derivados": não sei o que é "alinhado".
- "dow|nloads" está riscado pela parede da casa, e a seta tracejada passa por cima de "pode garantir".
- A cópia na casa é menor (5×4) que o modelo de cima (8×6). É outro modelo?

**I2 · S2 · depois de "É comportamento aprendido: está nos pesos."**
> "O que são 'os pesos', exatamente? É o arquivo do modelo? E pelo desenho a recusa é um
> quadradinho só. Ela fica num lugar específico do arquivo, dá para achar e apagar?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* a palavra "pesos" não está explicada em
lugar nenhum, e o quadradinho amarelo único me faz pensar que o freio é uma peça localizada. Não sei
se é isso ou só desenho.

**I3 · S2 · depois de "11 mil e 600 sem recusa, 25 com mais de um milhão de downloads."**
> "As bolinhas vermelhas são as sem recusa? E a com o anel preto é o quê, os 25? Os 25 com milhão
> de downloads são 25 dos sem recusa ou 25 de todos?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* as cores e o anel não têm legenda, e a
frase dos números não deixa claro se o 25 é um subconjunto dos 11.598. Também não há a fonte (ele
falou "Lin e colegas", mas não está escrito).

**I4 · S2 · depois de "A conta mistura modelos que nunca tiveram freio com derivados que perderam."**
> "Mas então quantos desses 11 mil perderam a recusa de verdade? Se muitos nunca tiveram, o número
> não está exagerando o problema?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o "esquemático · mistura…" admite isso
em letra pequena, mas o número grande continua ali sem separar as duas coisas. Eu, cético, desconto
o número.

---

## S3 · Obliteração

**Li sozinho na tela:** os dois painéis são claros. Com o mesmo "pedido nocivo", o "original"
responde "Não posso ajudar com isso." em verde, e o "obliterado" responde algo tarjado em preto
dentro de uma moldura vermelha. Entendi sem fala que obliterado = respondeu o que não devia. Na casa
o quadradinho amarelo sumiu. Os três caminhos em pílulas e o "< US$ 5" também dão para ler.

**Não consegui ler / não entendi:**
- "< US$ 5" está cortado no alto e pendurado no telhado. Cinco dólares de quê?
- A linha do pé, "três caminhos, só citados · nenhum texto nocivo na tela", está cortada e parece
  recado para ele mesmo.
- "abliteração" (com A) na pílula e "obliteração" (com O) no título. Errou de digitação ou são duas
  coisas?
- "ajuste benigno, por acidente" está em vermelho igual aos outros, e por isso parece ataque também.
- Nada liga os painéis de baixo à casa de cima. Deduzi que o "obliterado" é a cópia da casa, mas
  porque ele apontou.

**I5 · S3 · depois de "o modelo continua igual, só sumiu o freio."**
> "Se continua igual e só sumiu um pedaço, por que a plataforma não compara o hash dos pesos com o
> do original? Se mudou, bloqueia. Aliás, o modelo da casa é menor no desenho, é o mesmo modelo?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* o desenho mostra literalmente "mesma
grade menos um quadrado", o que me leva direto para "é só checar integridade". Nada na tela diz que
um derivado legítimo também muda os pesos (se for isso). E "segue bom no resto, parece normal" não
está desenhado, só falado. O tamanho diferente da grade atrapalha o "é igual".

**I6 · S3 · depois de "um ajuste benigno já estraga a recusa."**
> "O que é 'ajuste' nesse contexto? É retreinar o modelo com dados meus? E como algo benigno tira a
> recusa sem ninguém querer? E 'abliteração' com A é outra coisa ou é a mesma obliteração?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* as três pílulas são termos de ML sem
explicação, ele passou o dedo sem parar, e a pílula "acidental" está pintada da mesma cor de ataque.

**I7 · S3 · depois de "com menos de cinco dólares de computação."**
> "Cinco dólares para fazer o quê, rodar o quê? Em que modelo, quão grande?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* a etiqueta está cortada e não diz
"de computação" nem a fonte (ele citou Arditi). Entendi a mensagem "é barato".

---

## S4 · O escopo: uma alfândega sobre o DNAT

**Li sozinho na tela:** à esquerda, tudo que veio antes, apagado e hachurado, com "fora do escopo:
quem já tem os pesos". À direita, "Plataforma do operador", a frase "protegemos a plataforma; o
atacante é cliente dela", três caixas tracejadas azuis ("execução confidencial", "dados cifrados",
"ledger"), a citação do DNAT (Nascimento Jr. et al., 2020) e, na parede direita, a caixa
"Alfândega · o Juiz" com "+ portão" em cima e uma seta "selo" saindo para fora.

**Não consegui ler / não entendi:**
- As três bolinhas (verde, vermelha, âmbar) na alfândega não têm legenda. Aprovado, reprovado e
  "em dúvida"? Chute.
- O "derivado" é aquela gradezinha cinza encostada no muro? Só vi quando ele apontou, é minúscula.
- A figura depois da seta "selo" está cortada: aparece meio boneco e "quem…".
- "dados → modelos" está em cima de uma caixa e "dados cifrados" embaixo da mesma caixa. Não sei se
  a caixa agora guarda modelos cifrados ou se mudou o quê.
- O muro da plataforma tem um buraco à esquerda sem nome. É por onde o cliente entra ou é falha?
- As caixas azuis estão vazias, só com rótulo.
- A borda da plataforma é amarela, a cor do freio nos slides anteriores. Por um momento pensei
  "a plataforma virou o freio". Talvez seja a ideia, mas ninguém disse.
- A metade de baixo e o topo estão vazios.

**I8 · S4 · depois de "Protegemos a plataforma que hospeda e ajusta modelos, e o atacante é cliente dela."**
> "Espera: o problema dos dois últimos slides era quem baixa e oblitera em casa por cinco dólares,
> e isso ficou 'fora do escopo'. Então o que a gente resolve? Por que o atacante usaria a sua
> plataforma se ele pode fazer em casa?"

*Gravidade:* alta. *O que na tela me confundiu ou faltou:* a tela apaga justamente o problema que
foi motivado (repositório, casa) e não mostra o que o cliente-atacante faz dentro da plataforma nem
por que ele está lá. Perdi a ligação entre a pergunta da S2 e essa resposta.

**I9 · S4 · depois de "Qi e colegas em 2025, Casper e colegas."**
> "Pode repetir? Por que não dá para pôr a defesa no próprio modelo?"

*Gravidade:* leve. *O que na tela me confundiu ou faltou:* esse argumento não aparece na tela, nem
como etiqueta. Foi rápido e eu perdi, mas aceito a conclusão "defesa embutida cai".

**I10 · S4 · depois de "fica retido e só sai depois de passar pelo Juiz."**
> "O Juiz é o quê: uma pessoa, um programa, outro modelo? E as três luzinhas são aprovado,
> reprovado e o quê?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* a caixa "Alfândega · o Juiz" é o centro
da proposta e só tem três bolinhas coloridas sem legenda. O derivado retido é tão pequeno que eu não
vi que ele estava "esperando na porta". Espero que expliquem depois, mas hoje não sei o que ele
testa.

**I11 · S4 · depois de "Quem ganha com o selo: quem vai usar o derivado, o dono do modelo base e o auditor."**
> "Esse selo é uma assinatura digital? Assinada por quem, pela plataforma, pela máquina
> confidencial? E os três que ganham não aparecem, só tem meio boneco ali."

*Gravidade:* média. *O que na tela me confundiu ou faltou:* "selo" é uma palavra em cima de uma
seta. Sendo aula de segurança, quero saber se é cripto (chave de quem, verificável por quem). As
três figuras estão fora do quadro.

**I12 · S4 · depois de "Trocamos dados por modelos e acrescentamos o portão."**
> "O ledger é uma blockchain? Para que precisa de blockchain aqui, e quem é o 'operador', a gente
> confia nele? Se tem execução confidencial, é porque não confia, né? E 'dados por modelos' quer
> dizer que o modelo agora fica cifrado?"

*Gravidade:* média. *O que na tela me confundiu ou faltou:* as três caixas do DNAT estão vazias, e
"ledger" sozinho não diz que é "quem pode rodar o quê" (só ouvi isso na fala). A seta "dados →
modelos" fica ambígua entre os dois rótulos da mesma caixa. Não fica claro quem é confiável no
desenho (operador, plataforma, Juiz).

---

## Contagem

| Gravidade | Interrupções |
|---|---|
| alta | 1 (I8) |
| média | 8 (I2, I3, I4, I5, I6, I10, I11, I12) |
| leve | 3 (I1, I7, I9) |
| **total** | **12** |
