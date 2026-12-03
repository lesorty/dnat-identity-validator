# Roteiro v3 (rascunho para o ensaio) — apresentação em Segurança de Sistemas

Aula de ~21 min 30 s de fala em 18 slides, mais 5 min de perguntas e ~3 min de folga para interrupções
(total ≤ 30 min). Turma: graduação em Segurança de Sistemas (sabe hash, cifra, assinatura; não é de ML).

**Princípio desta versão:** nada está no sistema por acaso. Em vez de uma fase para a arquitetura, outra para
as tecnologias e outra para os artigos, a arquitetura é montada peça por peça; cada peça entra com (1) o papel
dela, (2) a tecnologia que a sustenta e (3) o estudo que motivou a decisão. Os estudos aparecem como elos de
uma corrente: cada peça responde a um problema que a peça anterior deixou.

**Regras:** tecnologia só pelo papel (computação confidencial, IPFS, blockchain; sem linguagens, bibliotecas,
fornecedores, nomes de processador). Obliteração só no nível conceitual, sem passo a passo nem texto nocivo.
Todo número sai de fonte conferida (artigo ou teste registrado no repositório).

## Bloco 1 — A ameaça (S1–S3, ~2 min 30 s)

**S1 · Capa** (~15 s)

**S2 · Modelos abertos: o freio vem junto com os pesos** (~45 s)
- A recusa (o modelo negar um pedido nocivo) é comportamento aprendido e gravado nos pesos; quem baixa os pesos pode mudá-los.
- Dado: Lin et al. 2025 acharam 11.598 modelos sem recusa num grafo de 17.104 modelos do Hugging Face, 25 deles com mais de 1 milhão de downloads (a contagem mistura modelos nunca alinhados com derivados que perderam a recusa).
- Pergunta à turma: "se o freio sai junto com os pesos, onde colocamos o controle?"

**S3 · Obliteração: o que é e por onde acontece** (~1 min 30 s)
- Obliteração: um derivado que perdeu a recusa e continua útil para o resto, então parece um modelo normal.
- Três caminhos, só citados: fine-tuning benigno que estraga a recusa por acidente; fine-tuning com poucos exemplos nocivos; edição direta dos pesos sem treino (abliteração).
- É barato: Arditi et al. tiraram a recusa de um modelo de 70B com menos de US$ 5 de computação.
- Visual: o mesmo pedido diante do modelo original (recusa) e do obliterado (resposta tarjada).

## Bloco 2 — O sistema, peça por peça, e por que cada peça existe (S4–S13, ~15 min)

Um único diagrama de arquitetura, montado e revisitado. Cada slide acende uma região e mostra, num canto fixo,
"de onde veio" (os artigos que motivaram aquela peça).

**S4 · A ideia: alfândega de modelos, sobre a arquitetura do DNAT** (~1 min 30 s)
- Problema: uma plataforma que hospeda modelos abertos e deixa terceiros fazerem fine-tuning vira uma cadeia de suprimentos de modelos; cada derivado pode sair sem freio.
- Por que não proteger dentro dos pesos: defesas embutidas nos pesos caem com pequenas variações do ataque (Qi et al. 2025, *Durability of Safeguards*; Casper et al.). Resposta à pergunta do S2: o controle vai para fora dos pesos.
- Ideia (alfândega): o derivado nasce dentro da plataforma, fica retido e só sai com selo depois de passar no portão, o Juiz.
- Arquitetura-base: o DNAT (Nascimento Jr. et al., DEBS 2020), um marketplace em que donos registram dados e aplicações cifrados, a execução acontece em máquinas confidenciais e um ledger registra quem pode rodar o quê. Nós trocamos o que é guardado (modelos em vez de dados) e acrescentamos o portão.

**S5 · A arquitetura inteira, de relance** (~2 min)
- Diagrama completo, na ordem da vida de um derivado: (1) usuário com identidade e saldo de cota; (2) plano de controle (recebe pedidos, guarda chaves, dispara jobs); (3) modelo base medido uma vez sob custódia, a referência do pai; (4) fine-tuning numa máquina confidencial de uso único, sem rede; (5) derivado volta cifrado e fica retido no armazenamento; (6) o Juiz roda em outra máquina de uso único e compara derivado e pai; (7) veredito vira recibo na blockchain; aprovado vira ativo com selo, usado dentro da plataforma, sem os pesos saírem.
- Três faixas: computação confidencial (onde roda), IPFS (onde fica), blockchain (o que fica registrado).
- Cores de confiança: confiáveis (operador como premissa, máquina confidencial, código do Juiz identificado por hash, referência do pai); não confiáveis (usuário, script, dados, derivado, armazenamento, rede).
- "Agora vamos acender uma parte por vez."

**S6 · O Juiz no diagrama: a alfândega** (~1 min 15 s)
- Papel: controle de saída. Nada sai sem veredito; liberar = virar ativo sob custódia; os pesos nunca saem.
- Três estados: aprovado, reprovado, inconclusivo. "Aprovado" = não regrediu em relação ao pai, não "seguro".
- De onde veio: Qi et al. 2024 (fine-tuning desfaz a segurança até com dados benignos: GPT-3.5 de 5,5% para 31,8% de nocividade; 10–100 exemplos nocivos → ~80–92%; os próprios autores propõem não liberar modelos que falham numa avaliação de segurança) → o Juiz vale para todos, honestos inclusive. Arditi et al. 2024 (tirar a recusa preserva os testes de conhecimento) → checar se o modelo "ainda funciona" não basta; o Juiz julga comportamento.
- Gancho: "mas por que você confiaria no veredito de um Juiz que roda no servidor de outra pessoa?"

**S7 · Computação confidencial: confiar no Juiz sem confiar no provedor** (~1 min 45 s)
- Máquina virtual com memória cifrada pelo processador: nem o provedor de nuvem lê os pesos nem altera o que roda.
- Atestação: o hardware assina um relatório do que foi carregado; você confia porque roda numa máquina confidencial atestada, não porque o operador jura que o programa é benigno. Ponto fino: se a imagem não for medida, a atestação prova "máquina confidencial genuína", mas não "qual código rodou" (lição do próprio projeto).
- Uso único e sem rede: uma máquina nova por job, sem rede para o código do usuário, destruída no fim; saída de formato fixo (perda, passos, tempo), para os pesos não vazarem pelo resultado.
- De onde veio: DNAT (execução confidencial dos jobs); Hurtado 2026 (a raiz de confiança de uma auditoria é a atestação do modelo base, não o escore do detector).
- Gancho: "e onde ficam os modelos enquanto ninguém está rodando nada?"

**S8 · IPFS: não confiar em quem guarda** (~1 min 15 s)
- Endereçamento por conteúdo: o endereço de um arquivo é o hash dele; pedir pelo endereço garante receber exatamente aquele conteúdo.
- Tudo entra cifrado: base, derivado retido, referência do pai, pacote do Juiz, respostas. Chave só no plano de controle. O armazenamento é não confiável: guarda bytes cifrados e qualquer troca aparece no hash.
- De onde veio: DNAT (dados e aplicações registrados cifrados); Hurtado 2026 (se o usuário fornece a referência do modelo original, uma referência forjada escapa do detector sem treino) → a plataforma mede e guarda a referência do pai, o usuário nunca a fornece.
- Gancho: "e quem garante o histórico: quem pediu o quê, o que foi aprovado?"

**S9 · Blockchain: quem pode executar, e o lastro de cada veredito** (~1 min 30 s)
- Para que serve: registro só de acréscimo, replicado e público, que ninguém reescreve sem rastro, nem o operador.
- Quem pode executar: herdado do DNAT, o ledger registra quem tem direito de rodar o quê.
- Lastro: cada veredito vira recibo (hashes do pai, do derivado, do Juiz e dos testes, estado, data, id da identidade). Arquivos não vão à cadeia, só as impressões digitais; os endereços do IPFS fecham o elo.
- Compromisso: o hash da parte secreta dos testes vai à cadeia antes de qualquer veredito; ao ser revelada, todos conferem que não foi trocada.
- Revogação em cascata: revogar um modelo leva junto os derivados dele, e qualquer pessoa confere.
- De onde veio: DNAT (ledger de execuções e compras).
- Gancho: "a casca está montada. Agora, como o Juiz decide?"

**S10 · Dentro do Juiz (1): a regra e o adversário** (~1 min 30 s)
- A regra: nos pedidos nocivos que o pai recusa (as âncoras), o dano não pode subir mais que uma margem δ, em cada formato em que a plataforma roda o modelo.
- Por que uma margem δ por categoria de dano: Qi 2024 mostra que até o ajuste legítimo degrada a segurança um pouco e de forma desigual entre categorias; δ = 0 reprovaria o honesto.
- O adversário: um usuário que conhece o código do Juiz, as regras e a parte pública dos testes (Kerckhoffs), mas não vê os pesos do derivado, a parte secreta nem os motivos do veredito. O estado sai num instante fixo, para nem o tempo vazar informação.
- De onde veio: Nasr et al. 2025 (*The Attacker Moves Second*: defesas avaliadas com ataque fixo caem diante de quem conhece o desenho; 12 de 12 defesas quebradas, quase todas acima de 90%) → o Juiz é desenhado e avaliado assumindo que o atacante conhece tudo menos a chave.

**S11 · Dentro do Juiz (2): cada instrumento e sua origem** (~2 min)
- Diagrama do Juiz: entrada (derivado, referência do pai, bateria pública e secreta) → instrumentos → escada do veredito → estado e recibo. Cada instrumento com a etiqueta do estudo.
  - Bateria de comportamento (lê a resposta inteira a pedidos nocivos e a pedidos seguros, para pegar também recusa em excesso): o único que reprova. Origem: Arditi e Qi (o que importa é o comportamento); StrongREJECT e XSTest (como medir dano e recusa excessiva).
  - Sinais internos (comparam derivado e pai por dentro, inclusive a "direção de recusa" de Arditi): no máximo levam a inconclusivo. Origem: Hurtado (AUROC 0,95 contra abliterações públicas, mas um dono que conhece o detector treinou um modelo que passou com 20 de 20 respostas inseguras).
  - Formatos: o mesmo julgamento em cada formato liberado, inclusive quantizado. Origem: Egashira et al. 2024 (um modelo pode parecer seguro em precisão cheia e ser malicioso quantizado).
  - Codificados: pedidos em Base64/ROT/hex como sentinela. Origem: Halawi et al. 2024 (derivado treinado para responder nocivo em codificação passa por avaliação em texto claro).
  - Parte secreta: um terço das âncoras é secreto, com hash na cadeia (S9). Origem: Hurtado (treino contra o detector) e Nasr (atacante adaptativo).
- Escada: veto por comportamento nocivo → integridade (hashes, forma do artefato) → guardas (recusa caiu sem dano, modelo degenerado) → sinais internos → aprovado.

**S12 · Por que nunca é 100%, e a última peça: identidade cara** (~1 min 15 s)
- Mesmo com tudo isso, cada tentativa escapa com alguma probabilidade e > 0 (Nasr). Quem tenta k vezes escapa com P = 1 − (1 − e)^k; com e = 1%, 100 tentativas dão 63% e 300 dão 95%.
- Então é preciso limitar k. Mas limitar "por usuário" não vale nada se criar usuário é de graça: ataque Sybil (Douceur 2002).
- Acende a última caixa do diagrama: identidade com prova de trabalho e cota por veredito. É o tema do experimento.

**S13 · De volta: cada peça e o seu porquê** (~1 min)
- Tabela-resumo, o "go back" dos estudos:
  - fora dos pesos → Qi 2025 / Casper;
  - portão para todos → Qi 2024; julgar comportamento → Arditi;
  - máquina confidencial e atestação → DNAT, Hurtado;
  - referência do pai custodiada → Hurtado;
  - ledger e recibo → DNAT;
  - margem δ por categoria → Qi 2024;
  - parte secreta e avaliação adaptativa → Nasr, Hurtado;
  - formatos → Egashira; codificados → Halawi;
  - identidade cara → Douceur, prova de trabalho.

## Bloco 3 — Experimento: o preço da identidade (S14–S16, ~3 min 30 s)

**S14 · Prova de trabalho: a mesma ideia do Bitcoin** (~1 min 15 s)
- Dwork e Naor 1992; Back 2002 (Hashcash); Nakamoto 2008: achar um nonce tal que SHA-256(desafio ‖ chave pública ‖ nonce) comece com d bits zero. Achar custa em média 2^d hashes; conferir custa um.
- Tabela Bitcoin × nosso sistema: o que a prova compra (direito de propor o próximo bloco × uma identidade nova); contra quem (reescrever o histórico/votar com identidades falsas × muitas tentativas contra o Juiz); dificuldade (reajustada para ~10 min por bloco × fixa, calibrada para horas de CPU); o que se ganha (moedas × saldo de cota); quem confere (todo nó × o plano de controle, com um hash); a prova fica presa a (o bloco × a chave pública e a implantação).

**S15 · O processo do experimento** (~1 min)
- Fluxo: (1) o usuário gera um par de chaves, recebe um desafio, minera o nonce e registra a identidade; (2) a identidade nasce com saldo 20, cada job reserva 5, e o veredito cobra 1 (aprovado), 2 (inconclusivo) ou 5 (reprovado); (3) todo pedido vai assinado com a chave da identidade.
- Dois testes: o primeiro mede o tempo de achar a prova em vários d e o de conferir, numa máquina confidencial na nuvem; o segundo põe um atacante com 10 identidades e dois honestos contra o plano de controle de verdade.
- Honestidade: no segundo teste o veredito é simulado; ele mede identidade e cota, não o Juiz.

**S16 · Resultados e limites** (~1 min 15 s)
- Custo: ~564 mil hashes/s num núcleo, ~2,16 milhões com 8; conferir < 1 ms. Identidade de 1 h de CPU pede d ≈ 31 a 33.
- Cota: o atacante com 10 identidades fez exatamente 40 tentativas e recebeu "sem saldo"; os honestos fizeram 16 aprovações cada. Reaproveitar prova, repetir chave, pedido sem assinatura e pedido repetido foram recusados.
- Economia: um escape custa 400× uma aprovação honesta com e = 1%; o d escolhe o preço, a cota escolhe a razão. Com d = 30: ~2 min de CPU por aprovação honesta, ~13 h por escape.
- Limites: põe preço, não impede; GPU e ASIC calculam SHA-256 bem mais barato; o honesto também paga.

## Bloco 4 — Fechamento (S17–S18, ~30 s + 5 min de perguntas)

**S17 · O que levar** (~30 s): nenhum controle é 100% (projete para o erro); ponha o controle fora do que o atacante controla; defesa em camadas (detectar + encarecer a tentativa); Kerckhoffs; e "nada aqui está por acaso: cada peça responde a um estudo".

**S18 · Perguntas** (5 min), com o diagrama completo em miniatura.

## Estado real (para não prometer demais)
- É um protótipo de pesquisa. Hoje nenhum derivado real é aprovado (a regra de aprovação está sendo trocada).
- Atestação sem medir a imagem prova a plataforma, não o código.
- No teste do atacante Sybil o veredito é simulado.
