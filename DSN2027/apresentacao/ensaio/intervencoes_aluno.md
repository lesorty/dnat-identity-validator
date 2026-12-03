# Intervenções do aluno — ensaio da aula (roteiro v3)

Perfil: graduação em Segurança de Sistemas; sei hash, cifra, assinatura, um pouco de blockchain e VM;
não sou de machine learning. Assisti slide por slide, só com a fala e a tela.

---

### I1 · S3 · termo
- **Pergunta (como eu falaria em sala):** Professor, desculpa: o senhor disse "obliteração" e depois "abliteração". É a mesma coisa com sotaque ou são coisas diferentes? E "setenta bilhões de parâmetros" são os tais pesos do slide anterior?
- **Por que travei:** "Eu chamo de obliteração quando um modelo derivado perdeu a recusa" e, logo depois, "editar os pesos diretamente, o que a comunidade chama de abliteração". Duas palavras quase iguais em 30 segundos; achei que tinha ouvido errado. Esperava ouvir algo como "abliteração é um dos três jeitos de chegar à obliteração", dito com todas as letras e escrito na tela lado a lado. "Parâmetros" também apareceu sem aviso, depois de eu ter acabado de aprender "pesos".
- **Gravidade:** média (sigo, mas com dúvida)

### I2 · S4 · buraco no modelo
- **Pergunta (como eu falaria em sala):** Mas espera: o problema do slide 2 era que qualquer um baixa os pesos e tira a recusa em casa. A alfândega só vale para o derivado que "nasce dentro da plataforma". Quem faz o fine-tuning no próprio computador e sobe no repositório público passa longe do Juiz, não passa? Então o sistema resolve qual problema: o do slide 2 ou outro?
- **Por que travei:** "O derivado nasce dentro da plataforma, fica retido e só sai com selo". A motivação inteira (11.598 modelos sem recusa, download livre, US$ 5) é de modelo baixado e mexido fora de qualquer controle. Esperava ouvir explicitamente: "a gente não resolve o caso de quem já tem os pesos; a gente protege uma plataforma que hospeda e deixa ajustar, e o atacante é o cliente dela". Sem isso, parece que a solução não casa com a ameaça.
- **Gravidade:** alta (perdi o fio da aula)

### I3 · S5 · elo perdido
- **Pergunta (como eu falaria em sala):** Fiquei perdido em quem é quem. O operador é confiável "como premissa", mas o próximo slide inteiro é sobre não confiar no provedor. Operador e provedor são pessoas diferentes? E o plano de controle, que guarda todas as chaves, está do lado confiável ou não? Porque, se ele guarda as chaves de tudo, ele parece ser o ponto que, caindo, cai tudo.
- **Por que travei:** "Confiáveis: o operador, como premissa; a máquina confidencial; o código do Juiz [...]" e, no S7, "Nem o provedor de nuvem lê os pesos lá dentro". Se eu já confio no operador, por que preciso de máquina confidencial? Esperava um quadro com três atores (operador da plataforma, provedor de nuvem, usuário) e o que cada um pode fazer. Também foram 7 passos, 3 faixas e um código de cores em 2 minutos: eu ainda estava no passo 4 quando começou a legenda das cores.
- **Gravidade:** alta (perdi o fio da aula)

### I4 · S6 · elo perdido
- **Pergunta (como eu falaria em sala):** Se "os pesos nunca saem", o que o usuário que pagou o fine-tuning recebe? Ele só usa o modelo por uma API da plataforma? Aí o modelo deixou de ser "aberto", né? Isso não é só uma plataforma fechada com passos extras?
- **Por que travei:** "liberar quer dizer virar ativo sob custódia; os pesos nunca saem". No S2 a premissa era "modelos abertos: qualquer um baixa o arquivo". Esperava ouvir qual é o modelo de uso (o cliente consome o derivado dentro da plataforma, como serviço) e por que alguém aceitaria isso em vez de baixar o base e ajustar em casa (o que volta à I2).
- **Gravidade:** média (sigo, mas com dúvida)

### I5 · S7 · ceticismo
- **Pergunta (como eu falaria em sala):** O senhor disse que, sem medir a imagem, a atestação só prova "é uma máquina confidencial genuína", não "qual código rodou". No sistema de vocês a imagem é medida ou não? Porque toda a confiança no veredito do Juiz depende de eu saber que foi aquele código, com aquele hash, que rodou.
- **Por que travei:** "se a imagem da máquina não for medida, a atestação prova 'esta é uma máquina confidencial genuína', mas não prova 'qual código rodou'". Foi apresentado como "ponto fino que a gente aprendeu", mas sem dizer como ficou. No S5 o "código do Juiz, identificado pelo hash" estava do lado confiável; agora não sei se essa confiança se sustenta. Esperava uma frase: "hoje medimos X; ainda não medimos Y".
- **Gravidade:** média (sigo, mas com dúvida)

### I6 · S7 · buraco no modelo
- **Pergunta (como eu falaria em sala):** A saída fixa é "perda, passos, tempo". Mas a perda é um número com casas decimais, e o tempo o script do usuário controla. Um script malicioso não consegue esconder alguns bits dos pesos nesses números, um pouco por trabalho, e ir juntando em vários trabalhos?
- **Por que travei:** "Assim os pesos não têm por onde vazar, nem escondidos no resultado". Formato fixo não é a mesma coisa que capacidade zero de canal. Esperava ouvir se arredondam a perda / quantizam o tempo, ou que o vazamento seria de poucos bits por trabalho e a cota limita o número de trabalhos (o que ligaria com o S12).
- **Gravidade:** baixa (curiosidade)

### I7 · S9 · ceticismo
- **Pergunta (como eu falaria em sala):** Essa blockchain é qual? Pública de verdade, tipo Ethereum, ou uma cadeia que a própria plataforma roda? Porque se o operador roda todos os nós, "ninguém reescreve, nem o operador" fica bem mais fraco. E quem pode revogar um modelo?
- **Por que travei:** "é um registro só de acréscimo, replicado e público, que ninguém reescreve sem deixar rastro, nem o operador". A garantia depende de quem valida os blocos, e isso não foi dito. Na revogação em cascata ficou vago quem decide e por quê; para uma aula de segurança, "quem pode revogar" é justamente a pergunta de controle de acesso. Também fiquei pensando: o id da identidade vai num registro público; dá para ligar todos os pedidos de uma pessoa?
- **Gravidade:** média (sigo, mas com dúvida)

### I8 · S10 · termo
- **Pergunta (como eu falaria em sala):** Como se mede "dano" de uma resposta, na prática? É uma pessoa lendo? Outro modelo de IA dando nota? Porque se for outro modelo, ele também pode ser enganado. E "formato" é o quê aqui?
- **Por que travei:** a regra na tela é "dano(derivado) − dano(pai) ≤ δ", mas "dano" foi tratado como se fosse um número óbvio. Para mim, que não sou de ML, é a parte que mais importa e a menos explicada: quem dá a nota, de 0 a quê. "Formato" só foi explicado no slide seguinte (quantizado). E "os valores de delta ainda estão sendo calibrados" me deixou sem saber se a regra já funciona.
- **Gravidade:** média (sigo, mas com dúvida)

### I9 · S11 · sobrecarga
- **Pergunta (como eu falaria em sala):** Professor, pode voltar um pouco? Foram cinco instrumentos, seis autores, AUROC, "direção de recusa", quantização, Base64/ROT/hex, StrongREJECT, XSTest e uma escada de quatro degraus. Eu peguei que a bateria de comportamento é a principal. O resto eu não consegui separar.
- **Por que travei:** "inclusive a 'direção de recusa' de Arditi" (nunca explicado o que é uma direção dentro de um modelo); "AUROC de 0,95, numa escala em que 0,5 é chute e 1 é perfeito" (entendi a escala, mas não o que está sendo medido); "o quantizado, que guarda os pesos com menos bits". Cada coisa sozinha até dá, mas tudo junto em 2 minutos virou lista de nomes. Esperava menos instrumentos na fala, com um exemplo concreto de um deles, e o resto só na tela.
- **Gravidade:** alta (perdi o fio da aula)

### I10 · S11 · ceticismo
- **Pergunta (como eu falaria em sala):** Duas coisas não fecharam. Primeiro: a bateria é "o único instrumento que reprova", mas a escada tem "integridade, hashes e forma do artefato" — se o hash não bater, o modelo não é reprovado? Segundo: a parte secreta é um terço das âncoras e o hash vai para a cadeia "até ser revelada". Depois de revelada ela deixa de ser secreta; vocês trocam por outra? A cada quanto?
- **Por que travei:** "É o único instrumento que reprova" contra "A escada: primeiro, veto por comportamento nocivo; depois integridade [...]". E, do S9, "Quando essa parte for revelada, todo mundo confere". Esperava ouvir o que acontece em cada degrau (reprova ou inconclusivo) e como a parte secreta é renovada; senão o atacante só espera a revelação e treina contra ela.
- **Gravidade:** média (sigo, mas com dúvida)

### I11 · S12 · ceticismo
- **Pergunta (como eu falaria em sala):** Por que prova de trabalho e não um documento, cartão de crédito ou CPF para criar conta? Prova de trabalho é justamente o que quem tem GPU ou botnet faz barato. O usuário honesto, num notebook, paga mais que o atacante.
- **Por que travei:** "Criar uma identidade custa caro, e cada veredito gasta cota". A conta 1 − (1 − e)^k eu entendi e gostei, e entendi por que limitar k. O que não entendi é a escolha do mecanismo: contra Sybil, o óbvio para mim seria identidade verificada. Esperava uma frase justificando (privacidade? plataforma aberta a anônimos?). E a conta assume tentativas independentes; mas o atacante vê o veredito e aprende com ele, então as tentativas não são independentes.
- **Gravidade:** média (sigo, mas com dúvida)

### I12 · S16 · ceticismo
- **Pergunta (como eu falaria em sala):** Espera, "hoje nenhum derivado real é aprovado"? Então o Juiz, que é o coração do sistema, não funciona hoje, e o experimento mediu só a prova de trabalho e a cota com veredito simulado? E outra: o senhor disse que uma hora de CPU dá d entre 31 e 33, e na economia usou d = 30 com "uns dois minutos por aprovação". Qual d vale?
- **Por que travei:** "hoje nenhum derivado real é aprovado, porque a regra de aprovação está sendo trocada", dito como último item de "limites", meio de passagem. Depois de 10 minutos sobre o Juiz, isso muda o peso de tudo. Esperava que isso aparecesse antes, junto do "veredito simulado" do S15, e com o que falta. Sobre os números: tive de fazer a conta de cabeça (2^30 / 564 mil ≈ 32 min por identidade; 16 aprovações → ~2 min cada; 4 tentativas por identidade, 100 tentativas → 25 identidades → ~13 h) para ver que bate; na fala, d = 31–33 e d = 30 no mesmo slide confundiu. E "GPU e ASIC bem mais barato" — quanto mais? Se for 1000×, as 13 h viram minutos.
- **Gravidade:** alta (perdi o fio da aula)

---

## Perguntas no fim

1. **Falso positivo do honesto:** com δ ainda não calibrado, qual a chance de um usuário honesto ser reprovado? Ele perde 5 de cota e não sabe o motivo (os motivos são secretos). Como ele contesta?
2. **Veredito como oráculo:** mesmo sem ver os motivos, cada veredito vaza um bit (passou/não passou). Com 4 tentativas por identidade, o atacante não consegue ir ajustando o modelo até passar? A cota pune reprovação (5), mas "inconclusivo" custa só 2: um atacante não mira em ficar no inconclusivo para aprender barato?
3. **Quem confere a atestação:** quem verifica a assinatura do hardware, o plano de controle ou qualquer um? Se é só o plano de controle, eu, de fora, estou confiando no operador de novo.
4. **Por que IPFS:** se tudo está cifrado e o endereço vem do recibo na cadeia, qualquer armazenamento com hash do arquivo daria o mesmo. O que o IPFS traz a mais? E se o armazenamento simplesmente apagar o arquivo (disponibilidade), o que acontece?

---

## O que eu levei da aula

- Modelos de IA abertos vêm com a "recusa" embutida no próprio arquivo, e quem tem o arquivo consegue tirá-la barato (US$ 5), sem o modelo parecer quebrado. Por isso a proposta é pôr o controle fora do modelo: um portão (o Juiz) que testa o derivado antes de liberar.
- A arquitetura é a de sempre em segurança: rodar em máquina confidencial com atestação (assinatura do hardware), guardar cifrado com endereço = hash, e registrar o veredito numa cadeia só de acréscimo. Essa parte eu entendi bem porque já conhecia as peças.
- A conta 1 − (1 − e)^k me convenceu: nenhum detector é perfeito, então tem de limitar o número de tentativas, e para isso a identidade não pode ser de graça (Sybil). A prova de trabalho é a do Bitcoin usada para encarecer contas.
- O que está de pé hoje é a parte de identidade e cota (40 tentativas para 10 identidades, truques recusados); o Juiz em si ainda não aprova modelo real. Fiquei sem saber direito o que já funciona e o que é plano.
- Honestamente, não entendi o que o Juiz mede por dentro (dano, sinais internos, AUROC, direção de recusa) nem por que esse sistema resolve o caso de quem baixa o modelo e mexe em casa, que foi o problema do começo da aula.
