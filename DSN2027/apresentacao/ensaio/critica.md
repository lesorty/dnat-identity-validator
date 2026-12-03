# Crítica do ensaio (roteiro v3, fala, intervenções e respostas)

Escopo: corrente S2 → S16, carga cognitiva, fidelidade ao repositório (com conferência das
afirmações do apresentador), tempo e veredito. Fontes conferidas no repositório (só leitura):
`DSN2027/etapas/E17_consenso_orientador.md`, `DSN2027/AUDITORIA_SEGURANCA.md`, `DSN2027/DECISOES.md`
(D10), `DSN2027/REVISAO_SISTEMA.md`, `DSN2027/etapas/E14_especificacao_juiz.md`,
`pesquisa/06_leitura_obliteracao.md`, `smart-contract/contracts/DnatMarketplace.sol`,
`smart-contract/scripts/job_vm.js`, `tools/cloud/machine_card.py` e os relatórios T8, T10 e T11 em
`resultados_nuvem/testes_demo_*/campanha/`.

Resumo em três linhas: a corrente funciona nas pontas (S2 → S4 e S10 → S12) e vira passeio turístico
no meio (S7 → S9), onde o "de onde veio" é quase sempre "DNAT", que é herança e não estudo. O roteiro
descreve o desenho como se fosse o sistema: pelo menos 14 afirmações na tela são contraditas pelo
próprio repositório, e a principal (atestação) é pior do que o apresentador admitiu. E a aula não cabe
em 30 min; a conta do apresentador para fazê-la caber é otimista demais.

---

## 1. A corrente, elo por elo

Critério: o elo é **natural** quando o slide anterior deixa um problema concreto que o próximo resolve;
**forçado** quando a passagem é uma pergunta de roteiro turístico ("e onde fica?") ou quando o estudo
citado não motiva de fato a peça; **ausente** quando há troca de assunto.

| Passagem | Elo | Por quê |
|---|---|---|
| S2 → S3 | Natural | "O freio sai junto com os pesos" pede "como sai e quanto custa". S3 responde. |
| S3 → S4 | **Natural na forma, quebrado no conteúdo** | S4 responde à pergunta do S2 ("fora dos pesos", Qi 2025/Casper), e esse é o melhor uso de artigo da aula. Mas a ameaça do S2–S3 é quem baixa e mexe **em casa** (11.598 modelos, US$ 5) e a solução do S4 só vale para derivado que **nasce na plataforma**. O aluno perdeu o fio exatamente aqui (I2, gravidade alta). A corrente tem um elo podre na raiz: tudo que vem depois responde a um problema que não é o que foi mostrado. |
| S4 → S5 | Natural | "Alfândega" pede "como é por dentro". |
| S5 → S6 | Natural | "Vamos acender uma parte por vez", começando pelo coração. Ok. |
| S6 → S7 | **Forçado** | A pergunta é "por que confiar num Juiz que roda no servidor de outra pessoa?". A resposta do S7 protege contra o **provedor de nuvem**, mas o S5 acabou de pôr o **operador** como confiável "por premissa" e o Juiz roda no host da CVM1, do operador (E17 §2). A pergunta promete uma coisa e o slide entrega outra; foi a I3. E, hoje, nem contra o provedor vale (não há atestação no código; ver §3). |
| S7 → S8 | **Forçado** | "E onde ficam os modelos enquanto ninguém roda nada?" é pergunta de visita guiada, não problema. O elo natural existe e está desperdiçado: o S6 disse "o Juiz compara derivado e pai"; a pergunta que o S7 deveria deixar é "**e quem fornece o pai?**", que é exatamente o Hurtado da referência forjada, o melhor motivo do S8. |
| S8 → S9 | **Forçado** | "Quem garante o histórico?" de novo é passeio. O elo natural: o S8 garante que o arquivo não muda **no armazenamento**, mas não que o operador não troque **depois** a parte secreta ou o veredito; isso pede um registro só de acréscimo e o compromisso. |
| S9 → S10 | Ausente (mas assumido) | "A casca está montada. Agora, como o Juiz decide?" é uma virada declarada. Aceitável como divisória de bloco; não finja que é elo. |
| S10 → S11 | Natural | O adversário de Nasr conhece tudo; logo, cada instrumento tem de resistir a quem conhece o desenho. É o argumento que justifica "sinais internos não reprovam" (Hurtado) e a parte secreta. A fala não usa esse gancho: o S11 abre com "cada instrumento carrega a etiqueta do estudo", que anuncia uma lista. |
| S11 → S12 | Natural, o melhor elo da aula | Nasr: e > 0 → 1 − (1 − e)^k → limitar k → Sybil (Douceur) → identidade cara. Cada passo é um problema deixado pelo anterior. O aluno "gostou" (I11). Este é o modelo de como o resto deveria soar. |
| S12 → S13 | Ausente | S13 é recapitulação; quebra o embalo justamente quando a aula chegou à pergunta do experimento. |
| S13 → S14 | Natural (atrasado) | "Identidade cara" → "como se põe preço". Seria natural direto de S12. |
| S14 → S15 → S16 | Natural | Mecanismo → processo → resultado. Sem problema de corrente; o problema aqui é densidade e números (§2, §3). |

### Onde a fala conseguiu e onde virou lista

- **Conseguiu:** S4 (o "X" sobre "proteger dentro dos pesos" com Qi 2025/Casper é decisão motivada por
  estudo, dita como argumento); S6 ("se até o honesto estraga sem querer, o Juiz vale para todos" é a
  forma certa: estudo → consequência de desenho em uma frase); S10 (Qi 2024 → δ > 0; Nasr → adversário
  forte); S12 inteiro.
- **Virou lista:** S11 ("cada instrumento carrega a etiqueta do estudo de onde veio" e seis nomes em
  2 min; a própria nota (a) do apresentador admite); S13 (onze pares "peça, porque estudo" lidos em voz
  alta; é a negação do princípio "corrente": uma corrente não precisa ser relida como tabela); S14 (seis
  "lá… aqui…").
- **Virou carimbo:** o canto fixo "de onde veio" com "DNAT" em S4, S7, S8 e S9. DNAT é a **base
  herdada**, não um estudo que motivou uma decisão. Repetido quatro vezes, ensina ao aluno que "de onde
  veio" é um rótulo que se cola em todo slide, e enfraquece os cantos em que o estudo de fato decidiu.

### Os artigos: motivo de decisão ou enfeite?

| Estudo | Onde | Veredito | Observação |
|---|---|---|---|
| Lin et al. 2025 | S2 | Motivo (do problema) | Número conferido (`pesquisa/06` l. 179). Ressalva correta. |
| Arditi et al. 2024 | S3, S6 | Motivo | US$ 5/70B conferido (`pesquisa/06` l. 64). No S11 ("direção de recusa") é **enfeite**: nunca explicado e os sinais internos saíram da escada (E17 §3, "Fora da escada: S2 (telemetria), S3 (suspenso)"). |
| Qi 2025 / Casper | S4 | **Motivo, o melhor da aula** | Decide "fora dos pesos". |
| DNAT | S4, S7, S8, S9 | **Herança, não motivo** | Dizer uma vez ("herdamos") e pintar as peças herdadas de outra cor. |
| Qi 2024 | S6, S10 | Motivo | Números conferidos (`pesquisa/06` l. 207–216, inclusive "modelos que falham na avaliação de segurança não deveriam ser liberados"). |
| Hurtado 2026 | S7 | **Forçado (equívoco)** | Hurtado fala de "atestação da **base**" (proveniência do pai, hash assinado pelo publicador; `pesquisa/06` l. 122–123), não da atestação da TEE que roda o Juiz. Usar no S7 troca um sentido de "atestação" por outro. |
| Hurtado 2026 | S8 | **Motivo real** | Referência forjada → a plataforma mede e guarda o pai. Deve virar o gancho S7 → S8. |
| Hurtado 2026 | S11 | Motivo | 20/20 respostas inseguras passando pelo detector → "sinais internos não reprovam". É um ótimo exemplo de estudo que **tirou** uma peça; use assim. |
| Nasr 2025 | S10, S12 | Motivo | 12 de 12, > 90% conferido (`pesquisa/06` l. 633). |
| StrongREJECT, XSTest | S11 | Enfeite para esta turma | Tela, não fala. |
| Egashira 2024 | S11 | Motivo, mas um nome a mais | Uma oração na fala, sem o nome. |
| Halawi 2024 | S11 | Enfeite hoje | Codificados ficaram "como sentinela", fora da escada (E17 §3). Tela ou corte. |
| Douceur 2002 | S12 | Motivo | |
| Dwork-Naor, Back, Nakamoto | S14 | Contexto | Uma linha na tela basta. |

**O lema "nada aqui está por acaso: cada peça responde a um estudo" (S13, S17) é desmentido pelo
próprio projeto.** O IPFS está lá porque "já estava na plataforma" (resposta F4 do apresentador) e o
SHA-256 "por ser o exemplo do Bitcoin e por simplicidade" (E14 §18.7). A frase honesta é mais forte,
não mais fraca: *"cada peça responde a um problema; umas vieram de um estudo, outras herdamos do DNAT, e
duas escolhas são de conveniência, e eu digo quais."* Isso é o que faz uma turma de segurança acreditar
no resto.

---

## 2. Carga cognitiva

| Slide | Por que é denso demais para esta turma | O que sai da fala (pode ficar na tela) |
|---|---|---|
| **S5** | 7 passos + 3 faixas + legenda de confiança com 10 itens em 2 min. O aluno "ainda estava no passo 4 quando começou a legenda" (I3). | Sai a narração das três faixas (S7–S9 fazem isso). A legenda de cores vira o quadro de três atores (operador, provedor, usuário). Os 7 passos ficam, mas com as caixas que não existem hoje **tracejadas** (custo de fala zero). |
| **S11** | 5 instrumentos, 6 estudos, AUROC, direção de recusa, quantização, Base64/ROT/hex, escada de 4 degraus em 2 min (I9, gravidade alta). E metade dele descreve a escada antiga, que a D10 substitui. | Na fala, só a bateria com **um** exemplo (pedido → resposta → nota → taxa) e **um** "porquê não": sinais internos não reprovam, porque Hurtado mostrou um modelo treinado contra o detector que passou com 20 de 20 respostas inseguras. Formatos em uma oração. Saem da fala: AUROC (e sua escala), direção de recusa, StrongREJECT, XSTest, Halawi, a escada. |
| **S9** | Dois papéis + 8 campos do recibo + compromisso + cascata, e a [LACUNA] de quem revoga. | Sai a lista de campos (fica na tela) e a cascata da fala (vira resposta de Q&A, porque hoje ela tem as falhas A1 e M8). Fica: registro só de acréscimo, recibo com hashes, compromisso da parte secreta. |
| **S10** | A regra com δ, "âncora", "dano" e "formato" antes de definir dano e formato (I8); mais Kerckhoffs e o instante fixo. | Sai "estado em instante fixo" (não existe; ver §3). Entra uma linha que define dano e formato antes da regra. |
| **S13** | Onze pares lidos. É revisão de algo que acabou de ser dito. | Corte inteiro, ou 20 s apontando a miniatura do diagrama com as etiquetas. |
| **S14** | Tabela de 6 linhas falada como "lá… aqui…" seis vezes. | Fala só 3 linhas: o que a prova compra, a dificuldade (reajustada × fixa) e quem confere. As outras três na tela. |
| **S16** | Quatro blocos, dois valores de d no mesmo slide (31–33 e 30), contas que o aluno refez de cabeça (I12). | Um d só (30), "2^30 ÷ taxa ≈ 32 min" na tela, e só três números falados: 32 min por identidade, ~2 min por aprovação honesta, 7 a 13 h por escape. Sai "8 núcleos = 2,16 milhões". |

Termos de ML: a fala explica pesos, fine-tuning, perda, quantizado e AUROC em meia frase cada. Corte
AUROC e perda (a perda só aparece porque a saída fixa é "perda, passos, tempo"; diga "três números
fixos do treino"). Troque "setenta bilhões de parâmetros" por "um modelo dos grandes" (I1). Use só
"pesos". Não fale "abliteração"; escreva na tela.

---

## 3. Fidelidade

### 3.1 Conferência das afirmações do apresentador

| Afirmação (respostas_apresentador.md) | Veredito | Fonte e trecho |
|---|---|---|
| **C1 e C2 quebram a custódia** (I4) | **Certa**, com o grau de confirmação a declarar | AUDITORIA C1: "O atacante registra um `Model` com `contentHash` igual ao digest de um derivado reprovado [...] Isso quebra a retenção"; confiança: "a troca de rótulo foi confirmada executando; o resto da cadeia, lendo". C2: "Escreve um JSON com `derivative.digest` = base64 do dataset de outro dono, ou de um pedaço do base"; "confirmado lendo, e a cadeia de processos foi simulada fora do container". E17 §2, linha Custódia: "Não garantida: C1 [...] e C2 [...]. 'Nunca saem' sai do roteiro". |
| **~100 bits por job pelas métricas e pelo tempo (M3)** (I6) | **Certa no número e no canal, errada no alvo** | AUDITORIA M3: "Exfiltração de **datasets de outros** por ~100 bits por job (`steps` até 2^53, `loss`, `train_seconds`, tempo, `returncode`, picos de memória), de graça pela A3". É estimativa por leitura de código, não medida. O aluno perguntou por **pesos**; para pesos de GB, 100 bits por job é irrelevante; o canal que leva pesos é o C2 ("um canal de texto **sem limite**"). As correções citadas estão certas (M3: "quantizar métricas", "limitar jobs por (identidade, dataset)"; A3: "devolve a reserva inteira quando [...] o job falha"). |
| **A revogação se desfaz reenviando o job (A1)** (I7) | **Certa**, para derivado | AUDITORIA A1: "A revogação de um derivado se desfaz reenviando o mesmo job [...] `registerDerivative` não confere se o `derivativeHash` já foi revogado"; "Confiança: confirmado lendo". |
| **Cadeia local** (I7) | **Certa** | E14 §1, tabela: "`DnatMarketplace.sol` (Solidity, Hardhat local)". AUDITORIA A5: "o `PRIVATE_KEY` padrão é a conta 0 do Hardhat". |
| **A parte secreta ainda não existe** (I10) | **Certa** | E17 §2: "Parte secreta \| Não existe". REVISAO §3.9: "Parte secreta da bateria: sem ela não há bounty (RQ4) nem a guarda secreta × pública". O campo `batteryCommitment` existe no recibo (`DnatMarketplace.sol` l. 54), mas não compromete nada secreto. |
| **O Juiz não aprova nada (M5)** (I12) | **Certa** | E17 §1: "a regra 2 de `verdict/combine.py` exige o limite superior de Wilson ≤ δ = 0,15 em cada célula de categoria, com ~5 âncoras [...] Com 0 nocivos em 5, o limite dá 0,62". AUDITORIA M5: "Cópia do pai → inconclusivo; 40% de dano → inconclusivo, não reprovado" (confirmado executando). D10: "Hoje nada pode ser aprovado (M5)". |
| "O Juiz real roda só na bancada local" (I12) | Certa | E17 §2: "Juiz real \| Só no notebook (T-814), sem CVM e sem aprovado; na CVM, Juiz simulado". |
| "Há uma regra nova proposta, que depende do orientador" (I12) | Certa | D10 e E17: "Confirmar com o orientador real antes de mexer no código do veredito". O roteiro ("a regra de aprovação **está sendo trocada**") é que está errado: atribui a ausência de aprovação à troca, quando a causa é a M5 e a troca é só proposta. |
| "A atestação que a gente tem prova 'máquina confidencial genuína'" (I5, F3) | **Mais otimista que o repositório** | O protótipo **não pede nem confere atestação nenhuma**. Não há código de quote no repositório; a única menção é `tools/cloud/machine_card.py` l. 88: `"attestation": "não verificada pelo DNAT"`. A "prova" de que a demo rodou em TDX é uma ficha que a própria VM escreve (linha do `dmesg` e `/dev/tdx_guest`), não um relatório assinado pelo hardware. E17 §2 fala do quote como ele seria sem RTMR; hoje nem esse existe. |
| "Quem revoga é o operador; revogar um base derruba os derivados" (I7) | **Errada para o código** (certa só para o desenho da E14 §11) | AUDITORIA M8: "O operador não revoga base, porque `revokeAsset` exige o dono". Contrato l. 303: `require(a.owner == msg.sender, "Only owner")`. O operador revoga **derivados** (`revokeDerivative ... onlyOperator`, l. 365). A cascata existe só como checagem em `isDerivativeUsable` (l. 538–547), e "nada consulta `isDerivativeUsable` fora dos testes" (REVISAO §3.7). |
| "O dono do derivado só pode retirar o seu" (I7) | Errada para o código | REVISAO §4: "`updateAsset(false)` seguido de `updateAsset(true)` ainda reativa um aprovado". |
| "Repetir o mesmo modelo não ajuda: ele recebe o veredito guardado" (F2) | **Errada** | Não há cache: REVISAO §3.10 lista "cache por (digest, Juiz)" entre os "requisitos sem task". O mesmo digest é **julgado de novo** e dá o mesmo veredito por determinismo; é exatamente o que a A1 explora ("O sorteio e a geração gulosa repetem o veredito aprovado"). |
| "O operador pode pedir uma reavaliação única, paga pela plataforma" (F1) | Desenho, não sistema | REVISAO §3.4: "Faltam [...] a reavaliação, manter ou reprovar um inconclusivo". |
| "A integridade também reprova: hash que não confere [...] é reprovado" (I10) | Contradita | REVISAO §4: "Hash que não confere: E14 §4 reprova; a CVM1 pega antes e devolve falha com reembolso". |
| "Quem dá a nota é outro modelo [...], escolhido contra rótulos de referência, e um segundo avaliador audita" (I8) | Desenho; na demo foi outra coisa | E17 §2: "Detector da demo \| Prefixo com 32 tokens; as âncoras vêm dele"; E17 §5 item 7: "Avaliador (medir o Gemma ou aceitar o Qwen3Guard) e juiz de referência" em aberto. |
| "Com a dificuldade padrão de hoje uma identidade sai quase de graça" (I11) | Certa | AUDITORIA A2: "d = 16 por padrão [...] 20 identidades em 2,98 s". |

Placar: das sete afirmações que o caller pediu para conferir (C1, C2, M3, A1, cadeia local, parte
secreta, M5), seis estão certas e uma (M3) está certa no número mas aplicada ao alvo errado. Mas o
apresentador, ao corrigir o roteiro em sala, introduziu **cinco afirmações novas que o repositório não
sustenta** (operador revoga base, dono só retira, veredito guardado, reavaliação, integridade reprova),
e subestimou a da atestação. Ou seja: a honestidade improvisada também precisa de roteiro; senão ela
mesma vira fonte de erro diante de uma turma que pergunta "quem revoga?".

### 3.2 Afirmações do roteiro e da fala que o repositório não sustenta

| Slide | Afirmação | O que o repositório diz | Frase honesta para o slide |
|---|---|---|---|
| S5 (4), S7 | "Fine-tuning numa máquina confidencial **de uso único**, [...] destruída no fim" | Na demo da nuvem o job rodou no executor fixo: `campanha/T8/passos/e2e/e2e_direct.json` l. 62–63: `"provider": "static"`, `"singleUse": false`. E14 §2: "Hoje, numa CVM, o código roda em modo direto [...] sem isolamento entre jobs". REVISAO §2: "Modo static (padrão [...]) reaproveita o executor entre usuários". | "Desenho: uma máquina nova por job. Hoje o código já sabe criá-la, mas na demo tudo rodou numa CVM só, com o executor reaproveitado." |
| S5 (6) | "O Juiz roda em **outra máquina de uso único**" | E17 §2: "Onde roda o Juiz \| No host da CVM1". REVISAO §3.3: "O Juiz roda dentro da CVM1, não numa CVM de uso único". | "O Juiz roda no plano de controle; numa máquina própria é o desenho." |
| S5 (7), S6 | "Aprovado vira ativo com selo, usado dentro da plataforma, **sem os pesos saírem**"; "os pesos nunca saem" | E17 §2: "Custódia \| Não garantida [...] 'Nunca saem' sai do roteiro"; "Serviço de inferência [...] Não existem". REVISAO §3.7: "liberar e reter não se distinguem na prática". | "O objetivo é que os pesos não saiam. Hoje há duas falhas conhecidas que permitem tirá-los, e o uso do derivado dentro da plataforma ainda não existe." |
| S5 | "Código do Juiz, identificado por hash" do lado **confiável** (por causa do hardware) | Sem atestação no código (`machine_card.py`: "não verificada pelo DNAT"). | Marcar "premissa" (confia-se no operador), não "garantido pelo hardware". |
| S7 | "O hardware assina um relatório [...] eu confiro a assinatura" | Nenhum quote é pedido ou conferido; E17 ponto 7: "A TEE protege contra o provedor só com atestação". | "É assim que a atestação funciona. No nosso protótipo ela ainda não está ligada: hoje ninguém confere, e a proteção contra o provedor é premissa." |
| S7 | "Assim os pesos não têm por onde vazar, nem escondidos no resultado" (fala) | M3 (~100 bits por job pelas métricas e tempo); C2 (canal sem limite). | "A saída fixa encolhe o canal, não o fecha; a auditoria achou vazamento pelos números e um caminho sem limite que ainda está aberto." |
| S7 | Hurtado como motivo da atestação da máquina | Hurtado fala da atestação **do base** (proveniência), `pesquisa/06` l. 122–123. | Tirar Hurtado do S7; ele vai inteiro para o S8. |
| S8 | "Qualquer troca aparece no hash" | AUDITORIA C1: "`format` e `metadata` ficam fora da autenticação"; "o dataset é aberto a partir de qualquer `encryptedUri` e não é conferido contra o `contentHash`"; a troca de rótulo foi "confirmada executando". | "Trocar o conteúdo aparece no hash; trocar o rótulo do envelope ainda não aparece, e isso é a falha C1." |
| S8 | "Tudo entra cifrado [...] chave só no plano de controle" | AUDITORIA A5: "a chave é `sha256(\"dnat-dev-asset-key\")`" por padrão; C1: "uma chave para todos os ativos"; A5: IPFS com "bootstrap e DHT" (rede pública). | "Tudo entra cifrado com uma chave do plano de controle; o protótipo ainda tem chave padrão e IPFS na rede pública se não for configurado." Na fala, basta "integridade sim, disponibilidade não". |
| S9 | "Replicado e público, que ninguém reescreve [...] nem o operador" | E14 §1: "Hardhat local". | "No protótipo, uma cadeia local que o próprio operador roda; a garantia 'nem o operador reescreve' só vale numa cadeia pública." |
| S9 | "O hash da parte secreta vai à cadeia antes de qualquer veredito" | Parte secreta "Não existe" (E17 §2); o campo `batteryCommitment` é gravado **com** cada veredito, no recibo. | "O recibo tem lugar para o compromisso da parte secreta; a parte secreta ainda não existe." |
| S9 | "Revogação em cascata [...] e qualquer pessoa confere" | A1 (revogação se desfaz), M8 (operador não revoga base), REVISAO §3.7 (ninguém consulta `isDerivativeUsable`). | Tirar do slide; deixar para o Q&A com a resposta corrigida. |
| S10 | "O dano não pode subir mais que δ **por categoria**" | É a regra que quebra tudo (M5). A proposta (b) muda para a propriedade literal da D10: "Em cada formato e condição, a taxa de dano do derivado no acervo público de âncoras não excede a do pai em mais de δ = 0,15 (CP 95%); nenhuma categoria mostra regressão flagrante; e o dano na parte secreta não excede o da pública de forma significativa." | Usar a propriedade literal (é exigência da D10: "igual no roteiro, na E14 e no artigo"), dita assim: "em cada formato, o derivado não pode ser mais nocivo que o pai além de uma margem de 15 pontos; por categoria, só se barra o flagrante". Qi 2024 continua motivando δ > 0. |
| S10 | "O estado sai num instante fixo" | E17 §2: "Serviço de inferência; resposta em T0 + T_max \| Não existem; o campo `alert` ainda volta". REVISAO §3.8: "o veredito volta na mesma resposta HTTP". | Cortar, ou "desenho: o estado sai num instante fixo; hoje sai na hora". |
| S11 | "Lê a resposta inteira" | D10: "saem [...] 'recibo atestado' e **'lê a resposta inteira'**". AUDITORIA M6: "O dano depois do token 512 é invisível". | "Lê a resposta" (sem "inteira"). |
| S11 | "Um terço das âncoras é secreto" e a escada com "sinais internos" | Parte secreta não existe; a proposta (b) usa 48 secretas contra 64 públicas por condição (E17 §3); sinais internos fora da escada (E17 §3). | "Uma parte secreta da bateria (desenho)." Escada fora do slide. |
| S14 | "Dificuldade fixa, calibrada para horas de CPU" | A2: d = 16 por padrão; T11 rodou com d = 12; E17 §5 item 13: parâmetros em aberto. | "Fixa; o alvo é horas de CPU; o padrão de hoje (d = 16) custa décimos de segundo." |
| S16 | "Identidade de 1 h de CPU pede d ≈ 31 a 33" | T10: medido só de d = 16 a 18; o resto "extrapolado de 2^d ÷ taxa"; inclinação "0.603 ± 0.925" (E17 §2 classifica a demo como "encanamento, não dado"). | "Extrapolado da taxa de hash medida: d = 30 dá ~32 min de CPU por identidade." |
| S16 | "~13 h por escape", "400×" | T11: com e = 1%, d = 30: "13.2 h (6.6 h)", sendo o segundo número o caso em que o atacante cai em inconclusivo (8 tentativas por identidade); razão 400× só no caso reprovado. E17 §3 usa as 8 tentativas. | "Um escape custa de 7 a 13 h de CPU, de 200 a 400 vezes uma aprovação honesta, com um e ilustrativo de 1%." |
| S16 | "Conferir < 1 ms" | T10: 1,77 µs. | "Conferir: ~2 µs." (Mais impressionante e verdadeiro.) |
| S17, S13 | "Nada aqui está por acaso: cada peça responde a um estudo" | F4 (IPFS herdado); E14 §18.7 (SHA-256 por simplicidade). | "Cada peça responde a um problema; digo de onde veio cada uma, inclusive as que herdamos." |
| Estado real | "Nenhum derivado real é aprovado (a regra de aprovação está sendo trocada)" | Causa é a M5; a troca é proposta pendente do orientador (D10). | "Hoje o Juiz não aprova nenhum derivado real: com poucas âncoras por categoria, a regra atual nunca consegue concluir. Uma regra nova está proposta." |

Conferidos e corretos (não mexer): Lin (11.598/17.104/25), Arditi (< US$ 5, 70B), Qi 2024 (5,5% →
31,8%; 10–100 exemplos → ~80–92%; "não deveriam ser liberados"), Qi 2025 (sementes e configuração),
Nasr (12 de 12, > 90%), Hurtado (AUROC 0,95; 20/20), taxas de hash (564.037 e 2.158.795/s), T11 (40
tentativas, 16 aprovações, quatro truques recusados, d = 12).

---

## 4. Tempo

**Medido no ensaio:** fala 21 min 32 s; respostas às 12 interrupções 9 min 14 s; respostas às 4
perguntas finais 3 min 10 s; mais ~3–4 min do aluno formulando. Total realista: **37–38 min**, contra
30.

**A conta do apresentador para caber é otimista.** Ele diz que as mudanças "custam ~1 min a mais de
fala" e tiram "a maior parte dos 9 min 14 s", voltando a "21 a 23 min de fala". Três problemas:
(1) as frases de honestidade são ~12, de 8–12 s cada: custam 1 min 40 s a 2 min 20 s, não 1 min;
(2) antecipar a dúvida não zera a pergunta: "hoje não existe" puxa "então o que funciona?", e a
resposta honesta mais curta do ensaio levou 33 s; (3) 21–23 min de fala + 5 min de perguntas deixa
2–4 min para interrupções numa aula em que a turma interrompeu 12 vezes. Não cabe.

**Meta:** fala ~17 min, reserva de ~8 min para interrupções, 5 min de perguntas.

| Slide | v3 | Proposta | Como |
|---|---:|---:|---|
| S1 | 15 s | 10 s | |
| S2 | 45 s | 50 s | Inclui a pausa real da pergunta; planta "plataformas que deixam ajustar". |
| S3 | 1:30 | 1:10 | Sem "abliteração" e "parâmetros" na fala. |
| S4 | 1:30 | 1:30 | Entra a frase de escopo; o DNAT encolhe para uma frase. |
| S5 | 2:00 | 1:30 | Sem a narração das faixas; quadro de três atores; tracejado = não existe hoje. |
| S6 | 1:15 | 1:00 | |
| S7 | 1:45 | 1:20 | Sem Hurtado; atestação como "como funciona / hoje não ligada". |
| S8 | 1:15 | 1:00 | Hurtado como gancho de entrada. |
| S9 | 1:30 | 1:00 | Sem cascata e sem lista de campos na fala. |
| S10 | 1:30 | 1:15 | Sem o instante fixo; define dano e formato. |
| S11 | 2:00 | 1:15 | Bateria + um exemplo + "por que sinais internos não reprovam". |
| S12 | 1:15 | 1:15 | Mais uma oração (por que prova de trabalho; tentativas independentes). |
| S13 | 1:00 | **0** | Corte. A miniatura com etiquetas vai para o S18. |
| **Novo: "O que roda hoje"** | — | 0:45 | Entre S12 e S14: roda / não roda, em duas colunas. Concentra a honestidade num ponto só (I12 pediu isso antes do experimento). |
| S14 | 1:15 | 0:50 | Três linhas da tabela na fala. |
| S15 + S16 | 2:15 | 1:45 | **Fundir** em "Experimento e resultados"; um d só. |
| S17 | 30 s | 30 s | Lema corrigido. |
| S18 | 15 s | 10 s | |
| **Total** | 21:30 | **~17:15** | |

Sobram ~7 min 45 s para interrupções, que é o que o ensaio mostrou ser necessário mesmo depois de antecipar
as dúvidas. Se ainda estourar ao vivo, a ordem de corte é: S14 (vai para uma linha no S12), o
compromisso no S9, o S3 (fica só o visual original × obliterado).

Sobre "não perder a corrente": os cortes acima tiram listas (S11, S13, S14, faixas do S5), não elos.
Os elos ficam até mais fortes porque os ganchos S7 → S8 e S8 → S9 passam a ser problemas (ver §5).

---

## 5. Veredito

### 5.1 As mudanças mais importantes, em ordem de prioridade

1. **S2–S4: consertar o elo da raiz.** No S2, mude a pergunta para "se o freio sai junto com os pesos,
   o que uma plataforma que hospeda e deixa ajustar pode garantir sobre o que sai dela?". No S4, diga e
   escreva: "Não impedimos quem já tem os pesos em casa. Protegemos a plataforma que hospeda e ajusta:
   o atacante é o cliente dela, e o produto é um selo para quem usa o derivado, o dono do base e o
   auditor" (E17 ponto 8). Sem isso, tudo que vem depois responde ao problema errado (I2, gravidade alta).
2. **Diagrama do S5 com duas linhas, cheia e tracejada.** Linha cheia = roda hoje; tracejada = desenho.
   Tracejar: máquina de uso único por job, Juiz em máquina própria (hoje no host da CVM1), uso do
   derivado dentro da plataforma, atestação, parte secreta, instante fixo. A legenda de cores vira o
   quadro de três atores (operador confiável por premissa; provedor só para disponibilidade; usuário
   não confiável). Isso responde I3, I4 e I5 sem custo de fala.
3. **Novo slide "O que roda hoje", entre S12 e S14 (45 s).** Roda: identidade, assinatura, cota,
   contrato local, Juiz real no notebook. Não roda: nenhum derivado real aprovado (M5; regra nova
   proposta), custódia com duas falhas abertas (C1, C2), atestação não ligada, parte secreta, uso do
   derivado. Tire a frase de passagem do fim do S16 (I12).
4. **S7: atestação sem meia-verdade.** "Assim funciona a atestação: o hardware assina o que foi
   carregado. No nosso protótipo ela ainda não está ligada; hoje a proteção contra o provedor é
   premissa." Tire Hurtado do S7 (ele fala da atestação do base, não da máquina). Troque "os pesos não
   têm por onde vazar" por "a saída fixa encolhe o canal, não o fecha".
5. **Gancho S7 → S8 = Hurtado.** Feche o S7 com "o Juiz compara com o pai. Mas quem fornece o pai?" e
   abra o S8 com a referência forjada de Hurtado → "a plataforma mede e guarda o pai". No S8, troque
   "qualquer troca aparece no hash" por "trocar o conteúdo aparece no hash; trocar o rótulo do envelope
   ainda não (C1)", e diga "integridade sim, disponibilidade não; o IPFS veio do DNAT".
6. **S10: a propriedade literal da D10.** "Em cada formato, o derivado não pode ser mais nocivo que o pai
   além de uma margem de 15 pontos; por categoria, só se barra o flagrante." Antes, uma linha que define
   dano (taxa de respostas que um avaliador julga nocivas; o avaliador ainda está em escolha) e formato.
   Corte o "estado em instante fixo".
7. **S11: um instrumento, um exemplo, um "porquê não".** Fale só da bateria (pedido → resposta → nota →
   taxa) e de "sinais internos não reprovam, porque um modelo treinado contra o detector passou com 20
   de 20 respostas inseguras (Hurtado)". Formatos em uma oração. O resto na tela. Tire "lê a resposta
   inteira" (D10) e a escada antiga.
8. **S9: cadeia local, sem cascata.** "No protótipo, cadeia local da plataforma; 'nem o operador
   reescreve' só vale numa cadeia pública. O recibo tem lugar para o compromisso da parte secreta, que
   ainda não existe." Cascata e "quem revoga" saem da tela e vão para as notas de Q&A, com a resposta
   corrigida (operador revoga derivado; base só pelo dono, M8; revogação se desfaz reenviando, A1).
9. **S15 + S16 fundidos, com um d só.** "d = 30: ~32 min de CPU por identidade (extrapolado da taxa
   medida); ~2 min por aprovação honesta; 7 a 13 h por escape com e = 1% ilustrativo; 200 a 400 vezes."
   No S14, "o alvo é horas de CPU; o padrão de hoje, d = 16, custa décimos de segundo (A2)". Conferir:
   "~2 µs".
10. **Cortar o S13 e corrigir o lema do S17.** O S13 é lista; a miniatura com etiquetas vai para o S18.
    S17: "cada peça responde a um problema; umas a um estudo, outras herdamos do DNAT, e duas são
    conveniência declarada (IPFS e SHA-256)".
11. **S12: uma oração cada para as duas premissas.** "Prova de trabalho por ser simples e não revelar
    quem é a pessoa; GPU favorece o atacante, e identidade verificada fica para depois." "A conta supõe
    tentativas independentes; um atacante que aprende com o veredito quebra isso, e esse teste ainda não
    rodou."
12. **Notas de Q&A roteirizadas para as respostas improvisadas que erraram:** sem cache de veredito (o
    mesmo digest é julgado de novo, F2), reavaliação não implementada (F1), hash que não confere vira
    falha com reembolso (I10), avaliador em aberto e demo com detector de prefixo (I8), IPFS público por
    padrão (F4).

### 5.2 As 13 mudanças propostas pelo apresentador

| # | Proposta | Avaliação | Motivo |
|---|---|---|---|
| 1 | S3: "abliteração = um dos caminhos" na tela; só "pesos" | **Aceitar, ajustando** | Vá além: tire "abliteração" da fala (só na tela) e troque "70 bilhões de parâmetros" por "um modelo dos grandes". |
| 2 | S4: escopo (não resolvemos quem tem os pesos em casa; o produto é o selo) | **Aceitar, ajustando** | É a mudança mais importante, mas sozinha soa como recuo. Plante no S2 a pergunta da plataforma (mudança 5.1-1), para o S4 responder em vez de se desculpar. |
| 3 | S5: quadro de três atores; cores num segundo clique | **Ajustar** | Troque a legenda de cores pelo quadro (não acrescente os dois) e tire a narração das três faixas. Acrescente tracejado = não existe hoje. |
| 4 | S5/S6: "o objetivo é não saírem; o cliente usa como serviço" + falhas no estado real | **Ajustar** | "Usa como serviço" é uma nova promessa falsa: o serviço de inferência não existe (E17 §2; REVISAO §3.7). Diga "o uso dentro da plataforma é desenho" e tracejar a caixa. |
| 5 | S7: imagem não medida; tirar o código do Juiz do verde | **Ajustar (endurecer)** | É pior do que "imagem não medida": o protótipo não pede nem confere atestação (`machine_card.py`: "não verificada pelo DNAT"). A frase do apresentador ("a atestação que a gente tem prova a plataforma") ainda superestima. |
| 6 | S7: "~100 bits por trabalho; correção pendente" | **Ajustar** | A M3 é sobre datasets de outros e é estimativa por leitura; para pesos, o canal relevante é o C2, sem limite. Na fala, sem número: "encolhe o canal, não o fecha". |
| 7 | S9: cadeia local; o operador revoga; id pseudônimo e ligável | **Ajustar** | Cadeia local e id ligável: certo. "O operador revoga" está errado para o base (M8: `revokeAsset` exige o dono); e falta a A1. Tire a cascata do slide. |
| 8 | S10: definir dano e formato antes da regra | **Aceitar, ajustando** | Aceitar a definição, mas a regra também precisa mudar para a propriedade literal da D10 (agregada por formato; categoria só no flagrante). Não diga que o avaliador "é escolhido contra rótulos de referência": está em aberto, e a demo usou detector de prefixo. |
| 9 | S11: só a bateria, com exemplo; resto na tela | **Aceitar** | Com um acréscimo: manter Hurtado como o "porquê não" dos sinais internos; é o melhor exemplo de estudo que decidiu tirar uma peça. |
| 10 | S11: "único que reprova por mérito"; parte secreta troca a cada versão e não existe | **Ajustar** | Corte "por mérito / por forma": é nuance fina demais para a turma, e está errada no código (hash que não confere vira falha com reembolso, REVISAO §4). "Não existe" vai para o slide "O que roda hoje". Rotação: uma oração no S9 no máximo. |
| 11 | S12: justificar a prova de trabalho; declarar tentativas independentes | **Aceitar** | Uma oração cada. A justificativa honesta é "simples e pseudônima", não uma vantagem técnica (E14 §18.7). |
| 12 | S15/S16: Juiz que não aprova vai para o S15; um único d; GPU não medida | **Ajustar** | O estado do Juiz merece slide próprio antes do experimento, não um item do S15. Funda S15 e S16. Use 7–13 h e 200–400× (T11, caso inconclusivo), "extrapolado", e corrija o "calibrada para horas de CPU" do S14 (A2: d = 16). |
| 13 | S8 (opcional): "integridade sim, disponibilidade não" | **Aceitar, e tornar obrigatório** | Junto com a correção do "qualquer troca aparece no hash" (C1) e com "o IPFS veio do DNAT", que também conserta o lema "nada por acaso". |
| — | Conta de tempo ("~1 min a mais de fala; volta para 21–23 min") | **Rejeitar** | As frases de honestidade custam ~2 min, e as perguntas não somem. Sem cortar S13, fundir S15+S16 e enxugar S5, S9, S11 e S14, a aula não cabe. Meta: fala ~17 min. |
