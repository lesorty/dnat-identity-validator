# Ensaio simulado (02/12)

Três agentes ensaiaram o rascunho da versão 3, já montado com a arquitetura integrada. O **apresentador** escreveu a fala inteira, slide por slide. O **aluno** (Segurança de Sistemas, sem formação em ML) assistiu e interrompeu. O apresentador respondeu em sala. Por fim, o **crítico** avaliou o encadeamento e conferiu as afirmações no repositório. Conferi no repositório o que o crítico apontou antes de mudar o roteiro.

## O resultado em números

- Fala: 2.799 palavras, \~21 min 30 s.
- 12 interrupções do aluno (4 graves, 7 médias, 1 leve), que levaram \~9 min 14 s de resposta, mais 4 perguntas no fim (\~3 min 10 s).
- Total: **\~34 min**, sem contar o tempo do aluno para perguntar. Não cabia em 30 min.
- A v3 corta a fala para \~18 min e reserva \~7 min de folga, além dos 5 min de perguntas.

**O que o aluno disse que levaria da aula:** entendeu bem a parte de arquitetura ("já conhecia as peças") e a conta 1 − (1 − e)^k. Não entendeu o que o Juiz mede por dentro, nem como o sistema resolve o caso de quem mexe no modelo em casa, "que foi o problema do começo da aula".

## O que travou o aluno e o que mudou na v3

| # | Slide | Dúvida do aluno | Gravidade | O que mudou na v3 |
| --- | --- | --- | --- | --- |
| I1 | S3 | Obliteração e abliteração são a mesma coisa? E "parâmetros" são os pesos? | Média | Abliteração só na tela, como um dos caminhos; a fala usa só "pesos" e "um modelo grande" |
| I2 | S4 | A alfândega só vê o que nasce na plataforma; quem tira a recusa em casa passa longe. Que problema o sistema resolve? | **Alta** | O S2 já pergunta o que a plataforma pode garantir; o S4 diz e escreve o escopo: não impedimos quem tem os pesos em casa; protegemos a plataforma, e o produto é um selo |
| I3 | S5 | Operador e provedor são o mesmo ator? O plano de controle, que guarda todas as chaves, é confiável? | **Alta** | Quadro de três atores (operador por premissa, provedor só para disponibilidade, usuário não confiável) no lugar da legenda de cores |
| I4 | S6 | Se os pesos nunca saem, o que o usuário recebe? Não virou plataforma fechada? | Média | "O objetivo é que não saiam"; o uso dentro da plataforma aparece tracejado, como desenho |
| I5 | S7 | A imagem é medida? A confiança no veredito depende disso | Média | "No protótipo a atestação ainda não está ligada; hoje a proteção contra o provedor é premissa" |
| I6 | S7 | Dá para esconder bits dos pesos na perda e no tempo, job após job? | Leve | "A saída fixa encolhe o canal, não o fecha"; o detalhe vai para as notas de perguntas |
| I7 | S9 | A cadeia é pública ou da plataforma? Quem revoga? | Média | "No protótipo é uma cadeia local"; a revogação saiu do slide e foi para as notas |
| I8 | S10 | Como se mede "dano"? Quem dá a nota? O que é "formato"? | Média | As duas definições vêm antes da regra; o avaliador "ainda está em escolha" |
| I9 | S11 | Cinco instrumentos, seis autores, AUROC, quantização, codificações e uma escada em 2 min | **Alta** | Um instrumento com exemplo, mais um "porquê não" (Hurtado); o resto fica só na tela |
| I10 | S11 | Hash que não confere não reprova? A parte secreta troca quando é revelada? | Média | Saiu "único que reprova"; a parte secreta que ainda não existe vai para o S14 |
| I11 | S12 | Por que prova de trabalho e não documento ou cartão? GPU favorece o atacante | Média | Uma frase: simples e não revela quem é; GPU favorece o atacante; identidade verificada é trabalho futuro |
| I12 | S16 | "Nenhum derivado é aprovado" aparece de passagem no fim; e qual d vale, 30 ou 31–33? | **Alta** | Slide próprio, S14 "O que roda hoje", antes do experimento; o S16 usa um d só (30) |

## O que o crítico achou no encadeamento

- **O elo da raiz estava quebrado.** O S2 apresentava a ameaça "em casa" e o S4 respondia a outra. Corrigido pela pergunta do S2 e pelo escopo do S4.
- **Hurtado estava no lugar errado.** No S7 ele virava enfeite: o artigo fala da referência do modelo, não da máquina. Na v3 ele é o gancho entre o S7 e o S8 ("quem fornece o pai?"), que é o melhor elo da aula.
- **Listas no lugar de corrente:** o S11 (cinco instrumentos), o S13 (tabela lida) e o S15 (seis linhas "lá… aqui…"). Na v3, o S11 tem um instrumento e um "porquê não", o S13 vira um visual de 30 s e o S15 tem 4 linhas.
- **O lema "nada por acaso" era exagero.** O IPFS veio herdado do DNAT e o SHA-256 foi escolhido por simplicidade. Na v3: "umas peças vieram de um estudo, outras herdamos, duas são conveniência declarada".
- **Recomendação que não segui por inteiro:** o crítico queria cortar o S13. Mantive como volta visual de 30 s, porque você pediu esse resumo.

## O que o rascunho prometia e o repositório desmente

Tudo isto foi corrigido na v3.

| O rascunho dizia | O que vale hoje | Fonte |
| --- | --- | --- |
| Os pesos nunca saem | A custódia tem duas falhas críticas abertas: um job abre envelopes de outros (C1) e forja a resposta com um canal sem limite (C2) | AUDITORIA\_SEGURANCA C1, C2; D10 |
| A atestação prova a plataforma | O protótipo não pede nem confere atestação | `tools/cloud/machine_card.py`: "não verificada pelo DNAT" |
| Uma máquina nova por job | Na demo, o job rodou num executor reaproveitado | T8 da demo (`singleUse: false`) |
| O Juiz em máquina própria | Roda no host do plano de controle | E17 |
| Ninguém reescreve, nem o operador | A cadeia é local, rodada pela plataforma | E17, auditoria |
| Margem δ por categoria de dano | Essa regra nunca aprova (M5). A nova (D10) agrega por formato e só barra o flagrante por categoria, e ainda é proposta | D10, AUDITORIA M5 |
| O Juiz lê a resposta inteira | Expressão retirada pela D10 | D10 |
| Parte secreta com hash na cadeia | A parte secreta ainda não existe | E17 |
| Dificuldade calibrada para horas de CPU | O padrão de hoje é d = 16, décimos de segundo | AUDITORIA A2 |
| Conferir a prova leva < 1 ms | Leva 1,77 µs | T10 da demo |

## Notas para as perguntas: respostas certas

O apresentador errou estas ao improvisar; o crítico conferiu.

- **Quem revoga:** o operador revoga um derivado; o modelo base, só o dono dele (M8). Hoje, reenviar o mesmo job desfaz a revogação (A1).
- **Repetir o mesmo derivado:** não há cache de veredito; o mesmo digest é julgado de novo e gasta cota de novo.
- **Reavaliação:** está no desenho, mas não foi implementada.
- **Hash que não confere:** vira falha com reembolso, não reprovação.
- **Quem dá a nota de dano:** o avaliador ainda está em escolha; a demo usou um detector de prefixo de recusa.
- **O IPFS é privado?** Não: por padrão o nó entra na rede pública (A5, condicional à implantação).
- **Dá para vazar pelos números da saída?** Sim, um pouco. A auditoria estima \~100 bits por job lendo o código (M3, sobre datasets). Para os pesos, o canal que importa é o C2, que não tem limite.
- **Por que não documento ou cartão?** A identidade emprestada de um provedor de nuvem que exige cartão é trabalho futuro (D7).
- **Por que o operador é confiável?** É premissa declarada: o operador malicioso fica fora do escopo (E14 §13).

## Arquivos do ensaio

Na pasta [`ensaio/`](ensaio/): `roteiro_v3_rascunho.md`, `fala_apresentador.md`, `intervencoes_aluno.md`, `respostas_apresentador.md` e `critica.md`.
