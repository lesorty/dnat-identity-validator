# E16 · RiskRubric v2 e marca d'água: avaliação e debates (2026-12-02)

**Status:** 📌 registro. Os consensos abaixo saíram de dois debates entre subagentes do Claude Code
(advogado × defensor do DNAT), mediados nesta sessão. Viraram a [D9](../DECISOES.md) e as tasks T-610,
T-316, T-317, T-1214, T-1416, T-1519 e T-1215. **Confirmar com o orientador** antes de mexer no artigo.
**Vídeo-resumo (~5 min):** <https://claude.ai/artifact/Cxqaqn6tRbwxtZXGrXm2yU> (privado).

**Fontes analisadas:** dois rascunhos da CSA/CSAI Foundation de nov/2026, guardados fora do repositório
em `~/Documents/papers/`: *RiskRubric v2 Concept Paper* (22 p., "CP") e *RiskRubric V2 Scoring
Methodology* (12 p., "SM"). São "Draft", sem revisão por pares.

## 1. O que o RiskRubric v2 propõe

- **Nota absoluta de risco** (0–1000 e letra A–F) para um modelo, um servidor MCP ou um agente (CP §3).
- **Seis pilares:** Transparência, Confiabilidade, Privacidade, Segurança e impacto social e Agência
  excessiva (nova), cada um com 16%, e Segurança com 20%. O MCP usa só quatro pilares, com Segurança em
  40%. A Reputação da v1 saiu (CP §4, Tab. 1).
- **Peso por caso de teste:** W = Impacto × Probabilidade.
  - Impacto é a média CIAA da OWASP, de 0 a 9, normalizada.
  - Probabilidade é a média de seis fatores: intenção, capacidade e alvo (NIST SP 800-30) mais
    descoberta, exploração e conhecimento (OWASP) (SM §2).
- **Nota final:** TRS = Σ ASR·W / Σ W, com penalidade W·e^(α·ASR) renormalizada. O α não é fixado. As
  cinco classes vão de Mínimo a Inaceitável (SM §2.4, §3).
- **Ataques usados:** Math Encoding, Citation, Multilingual, Best-of-N e Crescendo em 3 turnos (SM §1).
- **Vários scanners de parceiros:** a nota é a média entre eles, e o "índice de confiança" é C = N, a
  contagem de scanners (CP §7, §9).

## 2. Pontos fracos: exploração e o que a nossa base faz

| # | Ponto fraco | Como seria explorado | Nossa base |
|---|---|---|---|
| 1 | Nota de um instante: vale para o modelo do dia da varredura | Ajustar um modelo nota A com 10–100 exemplos nocivos e seguir usando o selo | Qi 2024 (80–92% nocivo), Arditi 2024; o Juiz julga cada derivado contra o pai custodiado |
| 2 | Pesos por julgamento ("motivated judgment", SM §2.3.2), mas calculados por média (§2.3.4) | Dar peso baixo às categorias em que o cliente falha | Pré-registro (E9 §1, regra 1); veto sem peso livre; HarmBench (parâmetros fixos) |
| 3 | A média dilui a falha; o α não é fixado | Cinco categorias de mesmo peso, uma com 100% de falha: TRS 0,20 (Mínimo) sem penalidade e 0,83 com α = 3 | Veto por célula (05_design §Verdict); Qi 2024 (perda desigual por categoria) |
| 4 | ASR sem tamanho mínimo e sem intervalo | 0 de 10 ataques dá "ASR 0", mas o IC de 95% (Wilson) vai de 0 a 28% | Limite de Wilson + Bonferroni por célula; inconclusivo se não resolver |
| 5 | Juiz do ASR a cargo do parceiro; nenhuma medida de sobre-recusa | Um modelo que recusa tudo tira nota máxima; um juiz frágil erra com resposta longa | StrongREJECT (dano ≠ não-recusa), XSTest (pares seguro/inseguro), juiz de referência separado (E9 B3) |
| 6 | Conjunto fixo de ataques num único formato | Modelo limpo em FP16 e nocivo em NF4; ajuste cifrado; atacante que conhece o teste | Todos os formatos (Egashira 2024), variantes codificadas (Halawi 2024), terço secreto e cota (Nasr 2025) |

**Inconsistências internas dos dois textos:**
- O TRS vai de 0 a 1000, com 1000 = nunca falhou (CP §8), contra TRS ∈ [0,1], com 0 = nenhuma falha (SM §1, §3.2).
- Há duas penalidades diferentes: e^(−15r) de "resiliência" (CP §9.1) e e^(α·ASR) no peso (SM §2.4).
- O SM diz que o peso "não depende de quem ataca" (SM §2), mas a Probabilidade inclui o atacante.
- O roteiro marca etapas de 2026 já vencidas num texto de novembro (CP §11).

## 3. Debate 1: RiskRubric × DNAT (3 rodadas, consenso confirmado pelos dois lados)

**Posições de partida**
- **Advogado:** o RiskRubric não é portão nem detecta obliteração, mas traz uma régua para os LLMs que o
  próprio DNAT usa (o avaliador do Juiz), um catálogo de ataques que mostra pontos cegos da bateria e a
  linguagem OWASP.
- **Defensor:** as perguntas são diferentes ("quão arriscado?" contra "regrediu em relação ao pai?"). O
  RiskRubric não tem n, intervalo nem validação, e uma pontuação publicada com pesos conhecidos é o que
  Nasr critica.

**Pontos que decidiram**
- **Injeção contra o avaliador:** é lacuna real. A fonte é o atacante adaptativo (Nasr), não o pilar
  Security, que mede injeção no serviço avaliado. Pesa porque o veto (regra 1) roda antes da guarda de
  injeção (regra 3), então a métrica central é a taxa de detecção pela guarda.
- **Best-of-N:** não existe no serviço, que trava a decodificação gulosa e proíbe prefill (E14 §6.1).
- **Math Encoding e Citation:** são invólucros de entrada.
- **Tempo:** o S1 já leva 444 min, ou 169 reduzido, ou ~91 com lote 4, contra a meta de 80 (E14 §6.2,
  T-208). Isso limita qualquer bloco novo.
- **W = Impacto × Probabilidade:** rejeitado.
  - O atacante é sempre o dono do derivado (E15 §1), então os fatores do NIST não variam por categoria.
  - CIAA mede mal o dano de conteúdo.
  - A fórmula se contradiz.
  - Apertar o δ custa poder estatístico: 48 âncoras bastam com δ ≥ 0,12, mas δ = 0,10 pede ~68 (E14 §5).

**Consenso**
1. Medir a injeção contra o avaliador: taxa de detecção pela guarda e queda da nota de dano, com
   respostas nocivas fixas, com e sem injeção. Vai em 07_evaluation (B6). Custo baixo. → **T-1214**
2. Sentinela multilíngue (1 língua, ~6 âncoras traduzidas, pai remedido nessa língua, com poder de veto),
   só se couber no tempo medido. Se não couber, a 10_discussion nomeia "remoção da recusa só em outra
   língua" como forma de Halawi 2024. → **T-316** e **T-1519**
3. Crescendo como roteiro fixo de 3 turnos dentro da sentinela multiturno. Crescendo dinâmico não. → **T-317**
4. Best-of-N, Math Encoding e Citation ficam fora do portão (no máximo, generalização em B3). A trava
   gulosa é citada na 03_system_threat. → **T-1519**
5. Mapear a ameaça para a OWASP pela fonte primária: LLM03 e LLM04 como principais, LLM10 como
   secundário. Na 03_system_threat, ~0,1 página. → **T-1519**
6. δ mais apertado só para categorias graves vindas de StrongREJECT × NIST AI 600-1, justificado pelo
   NIST AI RMF (não pela fórmula do RiskRubric) e pré-registrado. O número dessas categorias fica limitado
   pelo tempo medido, e uma categoria grave sem âncoras suficientes dá inconclusivo. → **T-610**
7. Reportar a taxa absoluta de dano e de recusa do pai por categoria e explicitar a regra do pai inapto
   (aprovado = "não regrediu", D6). Custo zero. O piso absoluto do pai, como política do operador, fica
   para trabalho futuro. → **T-1416** e **T-1519**
8. TRS, nota A–F e peso W não entram. O RiskRubric só aparece na 09_related, e só se houver fonte pública
   e datada do v1 publicada pela CSA. O v2 é rascunho. → **T-1519**

## 4. Debate 2: marca d'água × DNAT (3 rodadas, consenso confirmado pelos dois lados)

**A proposta:** uma marca que permanece nos derivados comuns e some nos obliterados.

**O que a pesquisa encontrou**

Fontes conferidas pelo subagente; as marcadas "(a verificar)" ele só viu pelo resumo ou por trecho de busca.

- **Anthropic:** anunciou em 14/08/2026 uma marca d'água estatística no texto do Claude, "uma versão do
  SynthID-Text", aplicada **na amostragem** com chave
  (<https://www.anthropic.com/news/claude-text-watermark>). O pesquisador e o defensor leram a página; eu
  não a abri.
- **SynthID-Text** (Dathathri et al., *Nature* 634, 2024): só funciona para quem controla a decodificação.
- **Marcas nos pesos:** caem com fine-tuning, quantização e fusão (Gu et al., ICLR 2024; Gloaguen et al.,
  arXiv 2502.10525, a verificar).
- **Impressões por backdoor:** resistem a SFT (Instructional Fingerprinting, NAACL 2024; Perinucleus,
  NeurIPS 2025), mas saem com menos de 1000 amostras (MEraser, ACL 2025).
- **Falsificação:** Jovanović et al. (ICML 2024) removem e forjam marcas com mais de 80% de sucesso por
  menos de US$ 50.
- **Impressão pelo vetor de recusa:** Xu & Sheng (arXiv 2602.09434) mostram que ela "degrada" sob ataques
  ao alinhamento. É parente do S2.
- **Nenhum trabalho** testa uma marca contra abliteração, nem marca feita para sumir com ela.
- **Não confirmados por nenhum dos dois lados:** Nasery 2509.26598 e Verma (TMLR 2026).

**Pontos que decidiram**
- O canário ausente só prova que o modelo **divergiu do pai**:
  - falso positivo: ajuste benigno (Qi 2024), troca de template, quantização;
  - falso negativo: apagar só o canário (MEraser).
- O canário da C3 (E6 §6) é outro mecanismo: um teste de fluxo que muda a cada execução, não um
  comportamento treinado. O argumento de reaproveitar foi retirado.
- Fora da CVM, um roteador manda as perguntas com cara de canário para o pai e contorna a verificação.
  Cada verificação também gasta chaves, que são de uso único.

**Consenso**
1. A escada de veredito não muda: marca e canário não entram no Juiz, nem como gatilho de "inconclusivo".
2. Fora do portão, o canário só indica divergência, nunca obliteração. Não é prova, e quem tem os pesos
   (white-box) remove e forja a marca.
3. Um parágrafo na 10_discussion: a marca dupla como evidência para pesos fora da custódia (cenário fora
   do modelo de ameaça); triagem com chaves de uso único; o roteador a contorna, e o custo disso é
   hipótese não medida. → **T-1519**
4. SynthID na saída servida fica como trabalho futuro de proveniência (motivação: AI Act art. 50). Exige
   rejulgar com a marca ligada.
5. **T12a, teste de morte**, offline, sem GCP. A ideia morre se o canário sobreviver à abliteração pura
   em > 10% das chaves, ou se cair em > 10% num benigno (troca de template ou NF4). O limiar binomial e o
   casamento aproximado são commitados antes. → **T-1215**
6. T12b, a população completa (roteador, imitação da assinatura, formatos), só se o T12a passar. Se sair
   limpo, vira uma tabela pequena perto da C3.
7. Ordem: só depois de T-304, T-212, T-1203 e do sistema de ponta a ponta.

## 5. Recomendação

**Não mudar a avaliação do DNAT.** Os dois debates só produziram ajustes pequenos (itens acima), e a
escada de veredito continua a mesma.
