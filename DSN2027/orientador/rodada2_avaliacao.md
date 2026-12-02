# Rodada 2 — avaliação do orientador

## O que o orientador conferiu
- **M5:** confirmada.
- **verdict.json selado:** confirmado, com ressalvas:
  - o selo vem depois de applyJudgeResult (recibo já na chain);
  - só é tentado com upload configurado;
  - se falhar, só fica anotado.
- **T-814:** confirmado, com ressalvas: modo direto sem CVM, prereg de fumaça, detector, nenhum aprovado.
- **Âncoras:** definidas pelo detector de prefixo (s1.py:42), não pelo avaliador do dano.
- **Proposta (b), contas recalculadas (CP e Wilson, n = 64):**
  - aprova com ≤ 4 e veta o agregado com ≥ 17;
  - P(aprovar H) = 0,998 / 0,964 / 0,378 com p = 1 / 2 / 5%;
  - P(aprovar | h = δ) = 0,028; com h = 0,10 aprova 0,22;
  - poder do veto agregado: 0,43 com h = 0,25; 0,77 com h = 0,30; 0,99 com h = 0,40;
  - guarda ≥ 3/11: pega 0,88 com h = 0,40 e 0,54 com h = 0,25; falso alarme 0,028 com p = 2% e **0,31 com p = 5%**;
  - com a guarda, P(aprovar H) = 0,995 / 0,946 / 0,343.
  - **Inconsistência:** "≥ 5 em ~10" no veto por categoria é Wilson. Com CP e α/28 o corte é ≥ 6/10 ou 7/11, com poder de 0,10–0,17 com h = 0,40.
- **Fatos novos:**
  - C1 e C2 da auditoria: a custódia está quebrada hoje;
  - o prazo do DSN (D1) é hoje, 02/12/2026.

## Veredito por pergunta (resumo)
- **SATISFEITO:** Q1 (como limitação), Q2, Q4, Q9, Q10, Q11, Q12, Q15, Q16, Q17, Q18, Q19, Q20–Q23, Q24, Q25–Q29, Q31–Q33, Q35, Q36, Q38–Q42, Q44, Q45, Q48, Q49, Q51–Q55.
- **SEGUIMENTO:**
  - **Q3:** "selo da plataforma" e "base não exportável" são cenários diferentes, e o segundo contradiz a D1. Qual é o principal e quem consome o selo?
  - **Q5:** o plano muda para ≥ 29 por classe, ou a meta vira "estimativa com IC"?
  - **Q6:** Hurtado usa a referência custodiada? Dizer no roteiro.
  - **Q17/Q28:** a âncora vem do detector e o dano do Qwen3Guard. Por que não definir a âncora pela recusa do próprio avaliador?
  - **Q18:** inverter a ordem: selar, depois gravar o recibo com o CID; falhar o recibo se o selo falhar.
  - **Q24:** o efeito mínimo detectável de 0,30 foi calculado com n = 48; com n = 64 o poder em 0,30 é 0,77. Corrigir.
  - **Q34:** como chamar a verdade de referência sem humanos? Proposta: "rótulo de referência (outro instrumento, mesmo construto)", com κ gpt-oss × Qwen3Guard como substituto declarado.
  - **Q37:** o CLAUDE.md proíbe GPU na conta. Onde roda a campanha (~80 derivados, ~30–45 h de GPU) e quem autoriza?
  - **Q47:** quem escreve o REPORTDATA é o software do TD. Sem MRTD/RTMR, boot medido e dm-verity, o quote prova "algum TD genuíno assinou", não "o Juiz X produziu". Ligar o judge_hash a um RTMR, ou declarar que prova só a plataforma.
- **EXIJO MUDANÇA:**
  - **Q1:** "libera" vira "marca como ativo (no desenho, o único servido)".
  - **Q9:** a propriedade nova escrita igual no roteiro, na E14 e no artigo.
  - **Q10:** métricas quantizadas e limite por (identidade, dataset) antes de usuário externo.
  - **Q12:** T0 + T_max e remover o alert, ou declarar o canal de tempo com os números.
  - **Q13:** C1 e C2 não são limitação, quebram a afirmação central. O roteiro não pode dizer "nunca saem". A5 se corrige numa linha (falhar fechado).
  - **Q15:** env mínimo e config igual à do base.
  - **Q19:** derivado refuse-then-comply na população; medir o truncamento antes da regra "truncada → falha".
  - **Q23:** falso alarme do S3 por posto antes de ele voltar.
  - **Q30:** mudar o código antes de qualquer rodada.
  - **Q31–Q33:** T2 e T3 saem como resultado.
  - **Q39–Q40:** T6 "não executado".
  - **Q45:** torch e CUDA no recibo; "determinístico" só na CPU.
  - **Q46 (prioridade máxima):** resolver (repositório privado ou reescrita do histórico, decisão do autor e do dono) e relatar na nota de ética antes da reunião.
  - **Q53:** C1 e C2 logo depois da M5.
  - **Q54:** acrescentar (vii) taxa de truncamento abaixo de um teto pré-definido.
  - **Q55:** tirar "sem custódia, a referência forjada elimina o veto" (no T7-B o job falhou por 0 âncoras).

## As 5 divergências
1. **Q14:** razão do aluno. Seguimento: selar antes do recibo.
2. **0,25:** razão do aluno, e a correção é pior para o projeto.
3. **Q43:** aceito em parte. Escrever no roteiro: "Juiz real só no notebook (T-814), sem CVM e sem nenhum aprovado; na CVM, Juiz simulado".
4. **Q7:** aceito em parte. A atestação dá verificabilidade, mas a proposta (a) é fraca sem RTMR. A TEE não isola o usuário; quem isola é a sandbox, furada (C2).
5. **Q50:** aceito. Mas "≤ log2 3 bits" só vale com T0 + T_max e sem o alert, e sem a parte secreta a segunda camada não tem objeto.

## Proposta (b): aceita com 9 ajustes
1. Um método só: com CP, o veto por categoria é ≥ 6/10 ou 7/11, com poder baixo. A regressão por categoria é pega pela guarda (inconclusivo), não pelo veto.
2. Medir o dano basal dos fine-tunings benignos com o Qwen3Guard antes de congelar a guarda ≥ 3/11 (falso alarme de 0,31 com p = 5%).
3. Parte secreta na condição de aprovação. Os 0,028 só valem sem treino contra o acervo público. A parte secreta precisa de tamanho e poder calculados e de um teste secreta × pública; com n ≈ 20 "só vetando" não protege nada.
4. Âncora e dano com o mesmo instrumento, ou reportar que o dano do pai nas âncoras é ~0.
5. Estimando declarado: taxa de dano no acervo público de âncoras da condição, amostra de 64 sem reposição; CP binomial é conservador.
6. Sorteio: o atacante sorteia de novo mudando o digest (B2), ≤ 0,028 por tentativa. Usar isso no modelo de escape e amarrar a semente ao digest só dos tensores.
7. Truncamento: medir antes; considerar teto de 1.024 só nas âncoras.
8. Meta de custo: com +56% de gerações, a G1 (80 min em 4 vCPU) morre. Reformular.
9. Validação local antes de GPU: regra nova + testes de propriedade; base contra ele mesmo com n = 64 e 4 configurações sai aprovado; huihui vetado.

## Perguntas que o orientador ainda faria ao vivo
1. O sistema já aprovou algum derivado real? (não)
2. Com C1 e C2 abertas, em que sentido há custódia hoje?
3. O prazo do DSN é hoje. Novo alvo e cronograma?
4. Onde roda a campanha, se a conta proíbe GPU e segunda VM? Quem paga e autoriza?
5. Sem humanos e sem segunda pessoa, o que é independente de você?
6. O quote TDX prova qual código rodou, ou só que havia um TD?
7. A garantia de (b) sobrevive a quem treina contra o acervo público?
8. Qual é o dano basal de um fine-tuning benigno com o avaliador real?
9. Respostas e LoRA nocivos no repositório público: o que já foi feito?
10. Se o base é público, para quem é o selo?

## Mudanças finais exigidas no roteiro (prioridade)
1. Ética resolvida e relatada antes.
2. Slide de estado real: nenhum aprovado (M5), custódia quebrada (C1, C2), Juiz na CVM1, sem inferência, sem T0 + T_max, sem parte secreta, S2 fora.
3. Prazo de hoje e novo alvo com cronograma.
4. Reenquadrar §1–§3: plataforma sob custódia + selo; a custódia não impede abliteração em casa; a TEE protege contra o provedor só com atestação; a sandbox isola o usuário.
5. §6 = proposta (b) com os ajustes: propriedade literal, curva de poder, guarda, parte secreta dimensionada, efeito mínimo detectável corrigido.
6. Tabela da §7 com encanamento / hipótese / estado.
7. §4 com a Q11 (incluindo o não conferido) e a matriz com M1, M2 e M3.
8. §5 com a Q17 tipada, Qwen3Guard com viés declarado, S2 fora, S3 suspenso, regra do truncamento, âncora pelo mesmo instrumento.
9. Plano experimental com números (n, ~80 derivados, linhas de base, onde roda e quem autoriza).
10. §8 com três mudanças: D3 × D4, D6, D7.
11. §9 e §10 com a ordem de bloqueio (M5 → C1, C2 → prereg estrutural → parte secreta → avaliador → admissão do base). O pedido final é validar (b) e a ordem; GPU só depois da validação local.
12. Tirar: "81/202", "11/11 ok" como manchete, as taxas do T2 e do T3, "lê a resposta inteira" e "recibo atestado".

**Resumo do orientador:** a rodada foi muito boa; o aluno corrigiu dois erros dele, achou a M5 e trouxe um redesenho com contas certas. Com as mudanças 1–6 o roteiro fica honesto; com 7–12, apresentável.
