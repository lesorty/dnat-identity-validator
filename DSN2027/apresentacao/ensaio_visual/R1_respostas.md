# R1 · Respostas do apresentador às interrupções do aluno (S1–S4)

Resposta como eu daria em sala, curta. Depois de cada uma:
- **Tela falhou?** *sim* quando a pergunta só existiu porque a tela não mostrou (ou mostrou errado);
  *não* quando é uma dúvida legítima que a tela não precisa resolver.
- **O que teria evitado:** a mudança visual concreta.

Os fatos vêm do briefing e das notas do ensaio anterior (`ENSAIO_SIMULADO.md`,
`ensaio/respostas_apresentador.md`).

---

### I1 · S1 · "A grade é o modelo? Cada quadradinho é o quê? 'Aberto' é qualquer um baixa?"

> "É o modelo, sim. Cada quadradinho representa um pedaço dos números que formam o modelo, os
> pesos; na vida real são bilhões. E 'aberto' é isso: o arquivo está num repositório público,
> qualquer um baixa."

~15 s. **Tela falhou?** Em parte. "Modelo aberto" está escrito, mas a grade não tem legenda.
**O que teria evitado:** um rótulo pequeno sob a grade, "pesos: bilhões de números", e
"aberto = qualquer um baixa o arquivo". Também tirar a linha "título provisório · item 1" e o "…á
fora" cortado, que somaram ruído à dúvida.

### I2 · S2 · "O que são 'os pesos'? A recusa fica num lugar só do arquivo, dá para achar e apagar?"

> "Os pesos são os números do arquivo do modelo; treinar é ajustar esses números. A recusa não está
> num quadradinho: ela está espalhada por todos eles. Mas — e esse é o susto — Arditi e colegas
> mostraram que ela se comporta como uma direção só, que dá para achar e subtrair. Então o desenho
> mente um pouco na forma e acerta no efeito: dá para tirar."

~25 s. **Tela falhou?** Sim, nas duas metades. "Pesos" não está definido, e a célula única sugere uma
peça localizada no arquivo. **O que teria evitado:** o rótulo da I1 ("pesos: os números do
arquivo") e desenhar o freio como um tom leve em **todas** as células (ou uma seta-direção que
atravessa a grade), não uma célula. A mensagem "removível" continua igual.

### I3 · S2 · "Vermelho é sem recusa? E o anel? Os 25 são dos sem recusa ou de todos?"

> "Vermelho é sem recusa, cinza é com. Os 25 com mais de um milhão de downloads são dos sem
> recusa. O anel era para marcar esses 25 — o desenho só mostra um. É do Lin e colegas, 2025."

~15 s. **Tela falhou?** Sim, inteiramente. **O que teria evitado:** legenda de cor ao lado dos
pontos (● sem recusa · ● com recusa · ◎ +1 mi downloads), a frase dos números com o subconjunto
explícito ("11.598 sem recusa, **25 deles** com +1 mi downloads"), a etiqueta Lin et al. 2025, e
uma cor que não seja o vermelho de "reprovado" (o código fixo da aula reserva vermelho para isso).

### I4 · S2 · "Quantos perderam a recusa de verdade? O número não exagera?"

> "Boa desconfiança. O número que eu trouxe não separa os dois casos, e por isso eu falei que
> mistura. Mas o meu argumento não depende do tamanho: depende de que o freio sai com os pesos. Um
> derivado obliterado com um milhão de downloads já é o problema."

~20 s. **Tela falhou?** Não: é a pergunta certa de um aluno cético, e a tela até admite em letra
pequena. Mas o destaque do número grande convida a ela. **O que teria evitado:** subir o "mistura
nunca alinhados e derivados que perderam a recusa" para o mesmo tamanho da legenda dos números, em
vez de nota de rodapé. E trocar "nunca alinhados" por "nunca tiveram recusa" (ele não sabe o que é
"alinhado").

### I5 · S3 · "Se só sumiu um pedaço, por que não comparar o hash com o do original? O da casa é menor, é o mesmo?"

> "Porque o hash muda com qualquer ajuste, inclusive o honesto. Todo derivado tem hash diferente
> do pai; é justamente o que se vende numa plataforma que deixa ajustar. O hash diz 'mudou', não
> diz 'perdeu o freio'. É por isso que o Juiz testa o comportamento. E sim, é o mesmo modelo; o
> desenho encolheu."

~20 s. **Tela falhou?** Sim, duas vezes. O desenho "mesma grade menos um quadrado" leva direto a
"checa integridade", e a grade menor parece outro modelo. **O que teria evitado:** a cópia com o
**mesmo tamanho** do original; e, no painel, mostrar que um derivado honesto também muda várias
células (tons diferentes) e continua recusando, enquanto o obliterado muda pouco e perde a
recusa: "os pesos mudam nos dois; só o comportamento separa". Isso também prepara a S6
("comportamento, não capacidade").

### I6 · S3 · "O que é 'ajuste'? Como algo benigno tira a recusa? Abliteração é outra coisa?"

> "Ajuste é continuar o treino do modelo com dados seus, para ele ficar bom numa tarefa. Qi e
> colegas mostraram que, ajustando com dados inocentes, a recusa enfraquece de carona: ninguém
> quis. Obliteração é o resultado, o modelo sem freio; abliteração é um dos caminhos, editar os
> pesos direto, sem treino."

~20 s. **Tela falhou?** Sim. As pílulas são jargão, o "ajuste benigno" está pintado de ataque e as
duas palavras parecidas não têm relação desenhada. **O que teria evitado:** as três setas entrando
na cópia, com um verbo curto em cada ("treinar com dados inocentes", "treinar com poucos exemplos
nocivos", "editar os números direto"); a primeira em cinza/neutra, não vermelha; e "abliteração"
como subtítulo da terceira seta, com "obliteração = o resultado" escrito no painel da direita.

### I7 · S3 · "Cinco dólares para fazer o quê? Em que modelo?"

> "Para rodar o cálculo que acha e remove a recusa, num modelo grande: menos de cinco dólares de
> computação alugada. O modelo exato está no artigo do Arditi; não trouxe o tamanho de cabeça."

~10 s. **Tela falhou?** Sim, leve: a etiqueta está cortada e sem "de computação" nem fonte.
**O que teria evitado:** a etiqueta inteira no quadro, "< US$ 5 de computação", e a etiqueta de
origem Arditi et al. 2024 no canto.

### I8 · S4 · "Quem oblitera em casa ficou fora do escopo. Então o que a gente resolve? Por que o atacante usaria a sua plataforma?" (alta)

> "Você pegou o limite mais importante, e eu assumo: quem tem os pesos em casa, a gente não
> impede. O caso que a gente protege é outro: uma plataforma onde o dono registra o modelo dele
> cifrado — o cliente nunca vê o arquivo — e deixa clientes ajustarem. Ali o atacante não tem os
> pesos em casa; ele só consegue o derivado passando pela plataforma, e a plataforma decide se
> aquilo sai com selo. O S2 mostra por que o problema existe; a gente resolve a parte dele que
> acontece dentro de uma plataforma. Honesto: essa custódia é o desenho; hoje ela tem duas falhas
> abertas, que eu mostro no fim."

~40 s. (A ressalva final é obrigatória: "os pesos nunca saem" saiu do roteiro por causa de C1/C2.) **Tela falhou?** Sim, e é a falha mais cara da R1 (a mesma do ensaio anterior). A S4 apaga
"lá fora" e não mostra o que o atacante ganha entrando. **O que teria evitado:** (1) na S4, o
modelo base entrando na plataforma **com cadeado**, vindo do dono ("o cliente não vê o arquivo");
(2) o atacante desenhado como cliente, entrando pela porta da esquerda (a abertura sem nome do
muro); (3) uma frase-ponte que liga à pergunta da S2: "o que a plataforma garante: o que sai
**dela** passou pelo portão". Sem isso, a fala carrega sozinha o elo S2 → S4.

### I9 · S4 · "Pode repetir? Por que não dá para pôr a defesa no próprio modelo?"

> "Porque o que está nos pesos sai com os pesos: quem ajusta o modelo ajusta a defesa junto. Qi e
> colegas e Casper e colegas testaram as defesas embutidas e elas caem com pequenas variações do
> ataque. Então o controle tem de ficar fora do modelo."

~15 s. **Tela falhou?** Sim: o argumento que justifica a parada inteira não está escrito.
**O que teria evitado:** uma linha curta dentro do muro, sob a frase do escopo, "defesa nos pesos
cai junto com os pesos (Qi 2025; Casper)", ou a etiqueta de origem no canto.

### I10 · S4 · "O Juiz é uma pessoa, um programa, outro modelo? As três luzes são o quê?"

> "É um programa que roda uma bateria de testes no derivado e compara com o pai. Quem dá a nota a
> cada resposta é outro modelo, com uma regra pública. As luzes: verde aprovado, vermelho
> reprovado, âmbar inconclusivo. Daqui a pouco eu abro essa caixa."

~15 s. **Tela falhou?** Sim, nas luzes (sem legenda) e no derivado (minúsculo). O "o que ele
testa" pode esperar a S10, mas a tela não promete isso. **O que teria evitado:** ✓ ✕ ? dentro das
luzes (o código fixo já manda não depender só de cor), "programa: testa e compara com o pai" sob
"o Juiz", e o derivado maior, parado diante da porta fechada.

### I11 · S4 · "O selo é uma assinatura digital? Assinada por quem? E os três que ganham não aparecem."

> "Pergunta de segurança, resposta honesta: hoje o selo é o registro do veredito no contrato da
> cadeia, com os hashes do pai, do derivado e do Juiz, e é a própria plataforma que grava. No
> desenho, vira um registro assinado pela máquina confidencial do plano de controle. Mas, sem
> atestação ligada, ninguém de fora confere que código assinou; hoje você confia no operador. Os
> três são quem usa o derivado, o dono do modelo base e o auditor."

~30 s. **Tela falhou?** Sim, nas três figuras (fora do quadro). A pergunta do selo é legítima, mas
a tela a provoca: "selo" sem nada é vago numa aula de segurança. **O que teria evitado:** as três
figuras dentro do quadro e o selo desenhado como um pequeno cartão "recibo: hashes + veredito"
(o mesmo que aparece na S9), em vez da palavra numa seta.

### I12 · S4 · "O ledger é blockchain? Para quê? Quem é o operador, confiamos nele? 'Dados por modelos' é o modelo cifrado?"

> "É uma blockchain, sim, herdada do DNAT. Ela guarda quem pode rodar o quê: o plano de controle
> pergunta à cadeia antes de abrir qualquer arquivo. O operador é quem administra a plataforma; a
> gente confia nele por premissa, e isso é limite declarado. A execução confidencial é contra outro
> ator, o provedor de nuvem, que tem o hardware. E sim: onde o DNAT guardava dados cifrados, a
> gente guarda modelos cifrados. Honesto: no protótipo a cadeia é local; 'nem o operador reescreve'
> só valeria numa cadeia pública."

~35 s. **Tela falhou?** Sim. Caixas do DNAT vazias, "ledger" sem papel, "dados → modelos" ambíguo e
nenhum ator desenhado. A dúvida operador × provedor é legítima, mas a S5 a responde; a S4 só não
devia criá-la. **O que teria evitado:** dentro de cada caixa azul, uma linha: "execução
confidencial: o provedor de nuvem não lê", "dados cifrados → **modelos** cifrados" (troca dentro do
rótulo, não em cima), "ledger: quem pode rodar o quê". Isso também planta a crítica 1 do autor
(cadeia como controle de acesso) já na S4.

---

## Balanço

| | Interrupções | Só existiram porque a tela falhou |
|---|---|---|
| S1 | I1 | parcial |
| S2 | I2, I3, I4 | I2, I3 (I4 é legítima, a tela só a amplia) |
| S3 | I5, I6, I7 | as três |
| S4 | I8, I9, I10, I11, I12 | I8, I9, I10; I11 e I12 em parte |

Tempo de resposta somado: ~4 min 15 s, para uma rodada de ~3 min 15 s de fala. As que mais
custaram (I8, I11, I12) somam ~1 min 40 s e são todas da S4.

**Três mudanças que mais cortariam perguntas:**
1. **S4 mostra o caso protegido:** modelo base com cadeado vindo do dono, atacante entrando como
   cliente pela porta da esquerda, frase "o que sai daqui passou pelo portão" (I8, I12).
2. **Legendas mínimas onde há código de cor ou jargão:** pontos da S2, luzes da alfândega, "pesos",
   as três setas da S3 com verbo, em cor neutra para o caminho acidental (I1, I2, I3, I6, I10).
3. **Desenho fiel ao argumento da S3:** cópia do mesmo tamanho; derivado honesto também muda os
   pesos, então hash não serve e só o comportamento separa (I5).
