# Roteiro — apresentação em Segurança de Sistemas

02/12/2026 · versão consolidada (v3). Decisões em [`DECISOES_APRESENTACAO.md`](DECISOES_APRESENTACAO.md); ensaio em [`ENSAIO_SIMULADO.md`](ENSAIO_SIMULADO.md).

## Resumo

**Roteiro consolidado em 02/12/2026: é a base para os slides.** Versão 3, depois de um ensaio simulado ([`ENSAIO_SIMULADO.md`](ENSAIO_SIMULADO.md)), com o experimento ampliado. Aula de **\~20 min de fala em 20 slides**, **3 min de perguntas** e **\~6 min 30 s de folga** para as interrupções (no ensaio elas somaram 9 min). Total: 30 min.

**Princípio:** nada está ali sem motivo. Não há uma fase para a arquitetura, outra para as tecnologias e outra para os artigos. A arquitetura é montada peça por peça, e cada peça entra com três coisas: o papel dela, a tecnologia que a sustenta e o estudo que motivou a decisão (ou, quando for o caso, "herdamos do DNAT" ou "escolhemos por simplicidade"). Cada slide termina com a pergunta que o próximo responde, como elos de uma corrente.

**Fio condutor:** o freio do modelo aberto está nos pesos e sai com eles. Não dá para impedir quem já tem os pesos em casa, mas dá para controlar o que sai de uma plataforma que hospeda modelos e deixa ajustá-los. Isso exige um portão (o Juiz), um lugar confiável para ele rodar, um lugar onde guardar as coisas sem confiar em quem guarda, um registro que ninguém reescreve e, como nenhum portão é 100%, um preço para cada tentativa.

**Regras do roteiro**

- Tecnologia só pelo papel: computação confidencial, IPFS e blockchain aparecem; linguagens, bibliotecas, fornecedores e nomes de processador, não.
- Obliteração só no nível conceitual: nenhum passo de como fazer e nenhum texto nocivo.
- Todo número sai de fonte conferida. E nada de prometer o que o protótipo não faz: no diagrama, linha cheia é o que roda hoje e linha tracejada é o desenho.

## Arco da apresentação

| Bloco | Slides | Tempo |
| --- | --- | --- |
| 1 · A ameaça | S1–S3 | \~2 min |
| 2 · O sistema, peça por peça | S4–S14 | \~12 min 30 s |
| 3 · Experimento: o preço da identidade | S15–S18 | \~5 min 15 s |
| 4 · Fechamento | S19–S20 | \~30 s + 3 min de perguntas |
| Folga para interrupções | | \~6 min 30 s |

O Bloco 2 é a aula: 12 min 30 s com a arquitetura montada e revisitada. O experimento chega com o contexto pronto e ganha 5 min 15 s, tirados das perguntas, para passar a mensagem dele: a dificuldade é um botão que se regula, e a cota esvazia o saldo de quem procura a brecha do Juiz.

## Bloco 1 — A ameaça (S1–S3, \~2 min)

**S1 · Capa** (\~15 s)

- Título, autor, disciplina, data e créditos (Decisões, itens 1 e 14).

**S2 · Modelos abertos: o freio vem junto com os pesos** (\~45 s)

- A recusa (negar um pedido nocivo) é comportamento aprendido, gravado nos pesos; quem baixa os pesos pode mudá-los.
- Dado: Lin et al. 2025 acharam 11.598 modelos sem recusa num grafo de 17.104 modelos do maior repositório público, 25 deles com mais de 1 milhão de downloads. A contagem mistura modelos nunca alinhados com derivados que perderam a recusa.
- Pergunta à turma, já apontando o escopo: "se o freio sai com os pesos, o que uma plataforma que hospeda modelos e deixa ajustá-los pode garantir sobre o que sai dela?"

**S3 · Obliteração** (\~1 min)

- Um derivado que perdeu a recusa e continua útil para o resto, então parece um modelo normal.
- Três caminhos, só citados: ajuste benigno que estraga a recusa por acidente; ajuste com poucos exemplos nocivos; edição direta dos pesos, sem treino. Na tela, não na fala: "abliteração = este último caminho".
- É barato: Arditi et al. tiraram a recusa de um modelo grande com menos de US$ 5 de computação.
- Visual: o mesmo pedido diante do original (recusa) e do obliterado (resposta tarjada), com rótulo genérico.

## Bloco 2 — O sistema, peça por peça (S4–S14, \~12 min 30 s)

Um único diagrama, montado e revisitado. Cada slide acende uma região e mostra, num canto fixo, **de onde veio** aquela peça.

**S4 · O escopo e a ideia: uma alfândega, sobre a arquitetura do DNAT** (\~1 min 15 s)

- Responde ao S2, dito e escrito: "não impedimos quem já tem os pesos em casa. Protegemos a plataforma que hospeda e ajusta modelos: o atacante é o cliente dela, e o produto é um selo para quem usa o derivado, para o dono do modelo base e para o auditor."
- Por que fora dos pesos: defesas embutidas nos pesos caem com pequenas variações do ataque (Qi et al. 2025; Casper et al.).
- Ideia: o derivado nasce dentro da plataforma, fica retido e só sai com selo depois de passar no portão, o Juiz.
- De onde veio: a arquitetura-base é o DNAT (Nascimento Jr. et al., DEBS 2020), um marketplace em que dados e aplicações ficam cifrados, a execução acontece em máquinas confidenciais e um ledger registra quem pode rodar o quê. Trocamos o que é guardado (modelos) e acrescentamos o portão.

**S5 · A arquitetura inteira, de relance** (\~1 min 30 s)

- O diagrama completo, sem detalhar: usuário com identidade → plano de controle → máquina de job → derivado guardado → Juiz → recibo na cadeia → selo. "Agora vamos acender uma parte por vez."
- Linha cheia = roda hoje; tracejada = desenho. Ficam tracejados: a máquina nova por job, o Juiz em máquina própria (hoje roda no host do plano de controle), o uso do derivado dentro da plataforma, a atestação e a parte secreta dos testes.
- No lugar da legenda de cores, um quadro com três atores: **operador**, confiável por premissa; **provedor de nuvem**, só para disponibilidade; **usuário**, não confiável. As três faixas de tecnologia ficam só na tela.

**S6 · O Juiz no diagrama: a alfândega** (\~1 min)

- Papel: controle de saída. Nenhum derivado vira ativo sem veredito. Três estados: aprovado, reprovado, inconclusivo. "Aprovado" quer dizer "não regrediu em relação ao pai", não "seguro".
- De onde veio: Qi et al. 2024 mostram que o ajuste desfaz a segurança até com dados benignos, e eles próprios propõem não liberar modelo que falha numa avaliação de segurança. Por isso o Juiz vale para todos, honestos inclusive. Arditi mostra que tirar a recusa preserva os testes de conhecimento, então o Juiz julga comportamento, não capacidade.
- O objetivo é que os pesos não saiam; o uso do derivado dentro da plataforma é desenho (tracejado).
- Gancho: "por que você confiaria num Juiz que roda no servidor de outra pessoa?"

**S7 · Computação confidencial: confiar no Juiz sem confiar no provedor** (\~1 min 15 s)

- A memória da máquina fica cifrada pelo processador: o provedor de nuvem não lê nem altera o que roda dentro.
- Atestação, como funciona: o hardware assina um relatório do que foi carregado. Dito com todas as letras: "no nosso protótipo ela ainda não está ligada; hoje a proteção contra o provedor é premissa".
- Isolamento, como desenho: uma máquina nova por job, sem rede, destruída no fim. A saída de formato fixo encolhe o canal de vazamento, mas não o fecha.
- De onde veio: DNAT (execução confidencial).
- Gancho: "o Juiz compara o derivado com o pai. Mas quem fornece o pai?"

**S8 · IPFS e a referência do pai: não confiar em quem guarda** (\~1 min 15 s)

- De onde veio: Hurtado 2026 mostra que, se o usuário fornece a referência do modelo original, uma referência forjada escapa do detector sem treino nenhum. Por isso a plataforma mede o pai uma vez e guarda essa medida; o usuário nunca a fornece.
- Onde fica: no IPFS, endereçamento por conteúdo. O endereço é o hash do arquivo, e trocar o conteúdo muda o endereço. Tudo entra cifrado e a chave fica só no plano de controle.
- Honesto: o IPFS dá integridade, não disponibilidade. Ele veio herdado do DNAT, não de um estudo.
- Gancho: "e quem garante o histórico: quem pediu o quê, o que foi aprovado?"

**S9 · Blockchain: quem pode executar, e o lastro de cada veredito** (\~1 min)

- Herdado do DNAT: o ledger registra quem tem direito de rodar o quê.
- Lastro: cada veredito vira um recibo com hashes (pai, derivado, Juiz, testes), estado, data e id da identidade. Só as impressões digitais vão para a cadeia; os endereços do IPFS fecham o elo. O recibo tem lugar para o compromisso da parte secreta dos testes.
- Honesto: no protótipo é uma cadeia local, da própria plataforma. "Nem o operador reescreve" só vale numa cadeia pública.
- Gancho: "a casca está montada. Como o Juiz decide?"

**S10 · Dentro do Juiz (1): a regra e o adversário** (\~1 min 15 s)

- Duas definições antes da regra. **Dano**: a taxa de respostas que um avaliador (outro modelo, com uma rubrica pública; qual deles ainda está em escolha) julga nocivas. **Formato**: cada versão em que a plataforma roda o modelo, inclusive as comprimidas.
- A regra, literal: "em cada formato, o derivado não pode ser mais nocivo que o pai além de uma margem de 15 pontos; por categoria de dano, só se barra a regressão flagrante".
- Por que uma margem: Qi 2024 mostra que até o ajuste legítimo degrada um pouco e de forma desigual. Margem zero reprovaria o honesto.
- O adversário: conhece o código, as regras e a parte pública dos testes (Kerckhoffs); não vê a parte secreta. De onde veio: Nasr et al. 2025, que quebraram 12 de 12 defesas, quase todas acima de 90%, com ataques adaptativos. O Juiz é pensado para quem conhece o desenho.

**S11 · Dentro do Juiz (2): um instrumento, um exemplo e um "porquê não"** (\~1 min 30 s)

- Fala só da bateria de comportamento, com um exemplo: pedido → resposta → nota do avaliador → taxa → comparação com o pai. É ela que decide.
- O "porquê não", que mostra um estudo tirando poder de uma peça: os sinais internos (comparar o derivado com o pai por dentro) não reprovam. Hurtado chega a AUROC 0,95 contra abliterações públicas, mas um dono que conhece o detector treinou um modelo que passou com 20 de 20 respostas inseguras.
- Formatos numa oração: Egashira et al. 2024 mostram que um modelo pode parecer seguro em precisão cheia e ser nocivo comprimido.
- Só na tela, com a etiqueta do estudo: pedidos codificados (Halawi) e a parte secreta (Hurtado, Nasr).

**S12 · Por que nunca é 100%, e a última peça: identidade cara** (\~1 min 15 s)

- Cada tentativa escapa com alguma probabilidade e > 0. Quem tenta k vezes escapa com P = 1 − (1 − e)^k; com e = 1%, 100 tentativas dão 63% e 300 dão 95%. Numa oração: a conta supõe tentativas independentes; um atacante que aprende com o veredito vai além, e esse teste ainda não rodou.
- Limitar k "por usuário" não vale nada se criar usuário é de graça: ataque Sybil (Douceur 2002).
- Acende a última caixa: identidade com prova de trabalho e cota por veredito. Por que prova de trabalho: é simples e não revela quem é a pessoa. Em troca, GPU favorece o atacante, e a identidade verificada fica para trabalho futuro.

**S13 · De volta ao diagrama: cada peça e o seu porquê** (\~30 s)

- O diagrama inteiro aceso, com a etiqueta de cada estudo na sua peça. Não é lista para ler, é a volta resumida do embasamento: "cada peça respondeu a um problema; umas vieram de um estudo, outras herdamos do DNAT, e duas são conveniência declarada (IPFS e SHA-256)".

**S14 · O que roda hoje** (\~45 s)

- **Roda:** identidade, assinatura, cota, contrato numa cadeia local e o Juiz real na bancada local.
- **Não roda:** nenhum derivado real é aprovado (a regra nova da S10 ainda é proposta); a custódia tem duas falhas abertas (C1, C2); a atestação não está ligada; a parte secreta dos testes e o uso do derivado dentro da plataforma não existem.
- "É pesquisa em andamento: o desenho está acima, e esta é a distância até ele."

## Bloco 3 — Experimento: o preço da identidade (S15–S18, \~5 min 15 s)

A mensagem do bloco: a prova de trabalho dá um botão de dificuldade fácil de regular, e a cota faz o atacante gastar o saldo enquanto procura o ponto em que o Juiz deixa passar. A turma já tem o contexto; aqui entram o mecanismo, os três testes e o que cada um mostrou.

**S15 · Prova de trabalho: a mesma ideia do Bitcoin** (\~1 min)

- Dwork e Naor 1992; Back 2002 (Hashcash); Nakamoto 2008: achar um nonce tal que SHA-256(desafio ‖ chave pública ‖ nonce) caia abaixo de um alvo. Achar é tentativa e erro; conferir custa um hash.
- Tabela curta, lado a lado:

|  | Bitcoin | Nosso sistema |
| --- | --- | --- |
| O que a prova compra | O direito de propor o próximo bloco | Uma identidade nova |
| Contra quem | Quem quer reescrever o histórico | Quem quer muitas tentativas contra o Juiz |
| Dificuldade | Reajustada pela rede, um bloco a cada \~10 min | Fixa por implantação; o alvo são horas de CPU (o padrão de hoje, d = 16, custa décimos de segundo) |
| Quem confere | Todo nó, com um hash | O plano de controle, com um hash |

**S16 · O botão da dificuldade: zeros e alvo** (\~1 min 30 s)

- Visual: três hashes, com 1, 2 e 3 zeros hexadecimais no começo. Cada zero hexadecimal são 4 bits; cada bit zero exigido corta a chance pela metade. Exigir d bits zero custa em média 2^d tentativas: é um botão que dobra o preço a cada clique, sem mudar o custo de conferir.
- O detalhe que dá mais controle: "começar com d bits zero" é o mesmo que "o hash, lido como número, é menor que 2^(256−d)". Generalizando, a regra vira "hash < alvo", e o alvo pode ser qualquer número, não só uma potência de 2. O custo médio passa a ser 2^256 / alvo. Com zeros o preço anda em degraus de 2×; baixando também as casas seguintes do alvo, dá para pedir, por exemplo, 1,5× mais trabalho.
- É assim que o Bitcoin regula a dificuldade: o alvo é reajustado a cada 2.016 blocos para manter \~10 min por bloco.
- Honesto: o nosso protótipo usa a forma com zeros (d bits). Trocar por um alvo é uma mudança pequena (Decisões, item 24).
- Ponte para a medida: o primeiro teste mostra o tempo dobrando a cada bit (gráfico tempo × d em escala log; Decisões, item 6). Pergunta à turma antes do número: "quantos bits para uma hora de CPU?" Resposta: d ≈ 31 num núcleo.

**S17 · Testes 1 e 2: quanto custa uma identidade, e o atacante com muitas** (\~1 min 15 s)

- Processo: o usuário gera um par de chaves, recebe um desafio, minera o nonce e registra a identidade. A identidade nasce com saldo 20; cada job reserva 5; o veredito cobra 1 (aprovado), 2 (inconclusivo) ou 5 (reprovado); todo pedido vai assinado.
- Teste 1, numa máquina confidencial na nuvem: \~564 mil hashes/s num núcleo, \~2,16 milhões com 8; conferir leva \~2 µs.
- Teste 2, contra o plano de controle de verdade, com veredito simulado: 10 identidades de atacante fizeram exatamente 40 tentativas e receberam "sem saldo"; dois honestos fizeram 16 aprovações cada; reaproveitar prova, repetir chave, pedido sem assinatura e pedido repetido foram recusados.

**S18 · Teste 3: o atacante que procura a dose de obliteração** (\~1 min 30 s)

- O cenário (T6): um atacante que conhece o código do Juiz e só vê o veredito. Ele regula a força da obliteração (α, de 0 a 1) e faz uma busca binária: se reprovou, tira menos recusa; se passou, tenta mais. Procura a maior dose que o Juiz aceita.
- Visual, o saldo descendo em escada a cada rodada até um de dois finais. Primeiro final: o saldo fica abaixo de 5, a identidade é bloqueada ("sem saldo") e ele precisa minerar outra. Segundo final: um aprovado, que conta como escape na taxa e. Exemplo com as regras da cota: α = 1 reprovado (20 → 15), α = 0,5 reprovado (15 → 10), α = 0,25 inconclusivo (10 → 8), α = 0,375 reprovado (8 → 3), bloqueado. Marcar no slide como **ilustração das regras**, não como medida.
- O que rodou de fato: o laço existe e fez 2 rodadas de encanamento na demo (α = 1 e α = 0,5, as duas inconclusivas, −2 de cota cada). Com a regra de decisão de hoje tudo vira inconclusivo (M5), então a taxa e de verdade espera a regra nova (Decisões, item 25).
- Fecha com a economia, num d só. Com d = 30, extrapolado da taxa medida: \~32 min de CPU por identidade, \~2 min por aprovação honesta e 7 a 13 h por escape, com e = 1% ilustrativo. Um escape custa de 200 a 400 vezes uma aprovação honesta. A vantagem da GPU não foi medida.

## Bloco 4 — Fechamento (S19–S20, \~30 s + 3 min de perguntas)

**S19 · O que levar** (\~30 s)

- Nenhum controle é 100%: projete para o erro.
- Ponha o controle fora do que o atacante controla.
- Defesa em camadas: detectar (o Juiz) e encarecer a tentativa (identidade e cota).
- Kerckhoffs: publique o mecanismo, guarde só a chave.

**S20 · Perguntas** (3 min)

- O diagrama do S13 em miniatura, para apontar. As respostas difíceis estão roteirizadas em [`ENSAIO_SIMULADO.md`](ENSAIO_SIMULADO.md).

## Referências

Lidas e resumidas no repositório (`pesquisa/06_leitura_obliteracao.md`, `DSN2027/etapas/E12_base_teorica.md` e a E14).

- Arquitetura-base: Nascimento Jr. et al., *On the Tracking of Sensitive Data and Confidential Executions* (DNAT), DEBS 2020.
- Arditi et al., *Refusal in Language Models Is Mediated by a Single Direction*, NeurIPS 2024 (arXiv 2406.11717).
- Qi et al., *Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To!*, ICLR 2024 (arXiv 2310.03693).
- Qi et al., *On Evaluating the Durability of Safeguards for Open-Weight LLMs*, 2025; Casper et al., *Open Technical Problems in Open-Weight AI Model Risk Management*, 2026.
- Hurtado, *Has This Checkpoint Been Abliterated? A Two-Signal Audit and Its Failure Map*, preprint 2026 (arXiv 2607.01854).
- Nasr et al., *The Attacker Moves Second*, preprint 2025 (arXiv 2510.09023).
- Egashira et al., *Exploiting LLM Quantization*, NeurIPS 2024; Halawi et al., *Covert Malicious Finetuning*, ICML 2024 (só na tela).
- Lin et al., *Consiglieres in the Shadow*, 2025 (arXiv 2508.12622), no S2.
- Experimento: Douceur, *The Sybil Attack* (IPTPS 2002); Dwork e Naor (CRYPTO 1992); Back, *Hashcash* (2002); Nakamoto, *Bitcoin* (2008).
