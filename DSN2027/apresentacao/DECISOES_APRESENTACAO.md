# Decisões e pontos em aberto

Responda na coluna **Sua resposta** e mude o **Status**; depois eu ajusto o roteiro. Valem primeiro os itens 23 (escopo do S4) e 4 (o que roda hoje), que vieram do ensaio simulado. Os itens 7, 15 e 17 já foram respondidos no chat de 02/12.

| # | Ponto em aberto | Minha recomendação | Sua resposta | Status |
| --- | --- | --- | --- | --- |
| 1 | Título da apresentação | "Quanto custa enganar o portão? Modelos abertos, obliteração e identidade cara". Alternativa: "Um freio que se remove: proteger modelos abertos contra obliteração" |  | Aberto |
| 2 | Termo: obliteração ou abliteração | "Obliteração" como termo geral (derivado que perdeu a recusa); "abliteração" só para a edição direta dos pesos, só na tela do S3 |  | Aberto |
| 3 | Os 4 artigos | Arditi, Qi 2024, Hurtado e Nasr. Na v3 entram também Qi 2025 (*Durability of Safeguards*) e Casper no S4, o DNAT como arquitetura-base, e Egashira e Halawi só na tela do S11 |  | Aberto |
| 4 | Quanto do estado real mostrar | Hoje o portão não aprova nenhum derivado real (a regra de aprovação está sendo trocada) e o teste do atacante usa veredito simulado. O ensaio mostrou que uma frase de passagem não basta: virou o slide S14, "O que roda hoje", e o diagrama usa linha tracejada para o que ainda é desenho |  | Aberto |
| 5 | Demo ao vivo da prova de trabalho | Sim, no notebook, com d = 16, 20 e 24 (de segundos a \~1 min), e um vídeo gravado de reserva. Custa \~1 min a mais |  | Aberto |
| 6 | Fonte do gráfico do S16 | As duas medidas de hoje são fracas: a da nuvem cobriu só d = 16 a 18 (inclinação 0,60 ± 0,93, longe de 1) e a do notebook vai de d = 12 a 24. Rodar o teste de novo no notebook, d = 16 a 27 com 3 repetições (\~45 min, sem nuvem, custo zero), e citar as taxas da máquina confidencial como referência |  | Aberto |
| 7 | Números de agentes no S2 (Zou et al. 2025) | Conferir no PDF antes; no repositório só o resumo foi lido. Se não der, usar um exemplo qualitativo de agente com acesso a e-mail e terminal | Saiu: o foco é o modelo, não agentes (chat, 02/12) | Decidido |
| 8 | Número atual do Bitcoin no S15 | Não usar número que muda toda semana; ficar com "um bloco a cada \~10 min, dificuldade reajustada a cada 2.016 blocos". Se quiser a taxa de hash da rede, buscar a fonte na véspera |  | Aberto |
| 9 | Nível de matemática | Só P = 1 − (1 − e)^k com o gráfico, e a razão de 400×; a fórmula do custo esperado fica fora |  | Aberto |
| 10 | Pré-requisitos da turma | Assumir que a turma sabe o que é hash; explicar computação confidencial, IPFS e blockchain do zero, um slide cada (S7 a S9) |  | Aberto |
| 11 | Momentos de interação | Dois: no S2 ("onde colocar o controle?") e no S16 ("quantos bits para 1 h de CPU?", antes de mostrar o 31) |  | Aberto |
| 12 | Formato dos slides | Deck do claude.ai, que exporta .pptx e PDF. Alternativa: Beamer, se a disciplina pedir LaTeX |  | Aberto |
| 13 | Menção ao artigo e ao DSN | Apresentar como projeto de pesquisa em andamento, sem citar submissão nem prazo, até a conversa com o orientador |  | Aberto |
| 14 | Capa e créditos | Quem entra na capa (orientador, grupo, laboratório) só você sabe |  | Aberto |
| 15 | Duração | \~20 min de fala em 20 slides, 3 min de perguntas e \~6 min 30 s de folga. O experimento ganhou 2 min 30 s tirados das perguntas (pedido de 02/12), e o ensaio mediu \~9 min de interrupções. Ordem de corte no item 20 | \~30 min no total, com 4 a 5 min de perguntas e menos slides, porque a turma interrompe (chat, 02/12) | Decidido |
| 16 | Juntar o problema e a ideia (antigos S4 e S5) num slide só | Sim. Os dois cabem em \~1 min no novo S4 e liberam tempo para a arquitetura. Alternativa: manter separados e tirar 45 s do Bloco 3 |  | Aberto |
| 17 | Onde explicar o Juiz | Integrado à arquitetura: o papel no S6 e o interior nos S10–S11, cada peça com o estudo que a motivou | Juiz e artigos integrados à arquitetura, sem bloco à parte (chat, 02/12) | Decidido |
| 18 | Profundidade do Juiz | A regra (δ e âncoras), os três estados, os instrumentos e a escada do veredito. Ficam fora a estatística (correção por múltiplas condições, olhadas) e os nomes dos avaliadores |  | Aberto |
| 19 | Como apresentar o IPFS | Pelo papel: armazenamento endereçado por conteúdo, com tudo cifrado. Se perguntarem, dizer que por padrão o nó entra na rede pública (A5) e que a integridade vem do hash, não do isolamento. Corrigido no ensaio |  | Aberto |
| 20 | Ordem de corte se as interrupções comerem o tempo | 1) o S13 vira só a miniatura do S20; 2) o S5 perde a narração e fica só o quadro de atores; 3) a tabela do S15 fica com 2 linhas; 4) o S9 encolhe para "lastro". Os S10–S12 e o S14 não se cortam |  | Aberto |
| 21 | Diagrama da arquitetura (S5) | Um desenho só, feito uma vez, que serve de base para o S6 ao S13, mudando só o destaque. Desenhar primeiro, na fase dos slides |  | Aberto |
| 22 | Volta resumida dos estudos (S13) | Manter como visual de 30 s, sem ler lista, porque você pediu o resumo. O crítico sugeriu cortar e deixar só a miniatura no S20 |  | Aberto |
| 23 | O escopo do S4: o selo da plataforma | Dizer e escrever que não impedimos quem tem os pesos em casa; protegemos a plataforma, e o produto é um selo. Foi a dúvida mais grave do ensaio. É o consenso da E17 (ponto 8), que pede confirmação do orientador real |  | Aberto |
| 24 | Dificuldade por zeros ou por alvo (S16) | Na aula, explicar que zeros são um caso particular de "hash < alvo" e dizer que o protótipo usa zeros. Trocar o protótipo por alvo é pequeno (a verificação vira uma comparação de números), mas fica para depois da aula, se você quiser |  | Aberto |
| 25 | O teste do atacante que procura a dose (S18): ilustrar ou medir | Mostrar a escada do saldo como ilustração das regras, mais as 2 rodadas de encanamento da demo. Medir de verdade exige a regra nova do Juiz (M5), então não dá para ter o número antes da aula. Rodar de novo no notebook só confirmaria os inconclusivos |  | Aberto |
