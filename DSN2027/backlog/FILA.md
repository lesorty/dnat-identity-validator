# Fila de execução do board

Ordem em que as tasks abertas serão pegas (14/11). Gerada por `fila.py`, que confere a ordem contra o
`backlog.json`: nenhuma task aparece antes das suas dependências abertas. Versão para máquina: `fila.json`.

**Regra:** pegar o primeiro item cujo executor está disponível e cujas dependências estão feitas.
**Executor:** `agente` roda aqui; `humano` é decisão ou ação sua ou do orientador; `nuvem` precisa das
VMs (T-1603, T-210); `artigo` fica para o fim, depois do sistema e dos resultados; `local` é a
verificação local de uma task que reaparece adiante com a parte final (não é dado do artigo);
`decisão` é sua ou do orientador sobre o resultado de uma verificação local.

## E0 · Ordem de bloqueio do ensaio com o orientador (02/12, E17 e D10): antes de tudo

1. **T-1613** (humano) Dados nocivos em origin/main: decidir com o dono (privado ou reescrita do histórico) e relatar na nota de ética. Ética primeiro: dados nocivos em origin/main, com o dono, antes da reunião.
2. **T-1614** (humano) Prazo do DSN (02/12) sem submissão: recomendação de novo alvo, venue e cronograma. Prazo do DSN de hoje: levar recomendação de alvo e cronograma, não opções.
3. **T-611** (agente) Regra (b) no combine.py: binomial exata, IUT ≤ 4/64, vetos ≥ 17/64 e ≥ 6/10 ou 7/11, guarda e Fisher. M5: hoje nada aprova; a regra (b) substitui a regra 2 do combine.py.
4. **T-817** (agente) C1: impedir que um job do atacante abra envelopes da CVM1. C1, logo depois da M5: sem ela não há custódia nem parte secreta que valha.
5. **T-818** (agente) C2: o job não forja a resposta do runner nem ganha canal de texto. C2: a sandbox é quem isola o usuário.
6. **T-819** (agente) A5: chaves padrão, CIDs públicos e IPFS no swarm público falham fechado. A5 falha fechado (uma linha).
7. **T-820** (agente) Selar o verdict.json antes do recibo; selo que falha é falha do job. Selo antes do recibo (Q18).
8. **T-821** (agente) Correções antes de qualquer rodada: Q30, Q15, Q45, Q10 e Q12. Correções Q30, Q15, Q45, Q10 e Q12 antes de qualquer rodada.
9. **T-612** (agente) Prereg estrutural da proposta (b) e a propriedade literal na E14. Prereg estrutural da (b) e a propriedade literal na E14.
10. **T-318** (agente) Âncora pela recusa do próprio avaliador e recontagem por categoria e condição. Âncora pela recusa do avaliador; recontagem decide se 64 + 48 cabem.
11. **T-319** (agente) Truncamento: medir a taxa nas âncoras e nos derivados e escolher a regra antes. Truncamento medido e regra escolhida antes.
12. **T-1417** (agente) Dano basal de fine-tunings benignos com o Qwen3Guard: escolhe a guarda 3/11 ou 4/11. Dano basal benigno (local, CPU): escolhe a guarda 3/11 ou 4/11.
13. **T-1418** (agente) Validação local da proposta (b): portão de qualquer pedido de GPU. Validação local da (b): portão de qualquer pedido de GPU.
14. **T-1615** (humano) Onde roda a campanha: recomendação (tamanho, GPU ou CPU, quem autoriza e paga) e o pedido de autorização. Onde roda a campanha: recomendação e pedido de autorização, depois da validação local.
15. **T-1710** (agente) Parâmetros da identidade (d, Q, pesos 1/2/5) e escape ≤ 0,20 por identidade. Parâmetros da identidade com o escape ≤ 0,20 por identidade.
16. **T-1616** (humano) Triagem dos achados A1–A6 e M1–M11: corrigir antes de usuário externo ou da campanha, ou declarar como limitação. Triagem dos achados altos e médios da auditoria depois de C1, C2 e A5.

## E1 · Decisões pedidas pelas verificações locais de 14/11

17. **T-816** (decisão) Admissão do base: um modelo sem recusa não vira pai (estado inapto) e min_anchors fixado no prereg. Admissão do base (19/11): medição automática no depósito com estado inapto (E14 §3) ou depósito pelo operador (D8) com recusa mínima conferida; sem uma das duas, um abliterado depositado como base vira pai legítimo e a garantia relativa do Juiz fica vazia.
18. **T-414** (decisão) Escolher a camada da direção pelo efeito da intervenção (Arditi) e comparar com a camada 6. S2 sem direção válida: o procedimento fiel de Arditi (NeurIPS 2024) não acha direção de recusa no Qwen2.5-0.5B (0 de 95 candidatos) e a camada 6 não carrega a recusa; decidir o papel do S2 no veredito antes da T-1611.

## E2 · Desbloqueios humanos da porta T-1611

19. **T-1603** (humano) Escolher a nuvem das CVMs pelo custo e resolver o crédito. Nuvem e crédito: sem isso nada da fase de testes roda; destrava T-210, T-309, T-315, T-801, T-812.
20. **T-210** (humano) Máquina de 4 vCPU do piloto. VM de 4 vCPU: medida de custo válida e máquina do piloto; dependência da T-1611 e da T-309.
21. **T-1612** (humano) Confirmar a GPU confidencial como bancada da campanha (D2, 25/11). GPU confidencial como bancada da campanha (D2, 25/11): o código já roda na GPU; decidir com o orientador antes da fase 1, porque muda onde cada número do artigo é medido.
22. **T-304** (humano) Separar a parte pública da secreta e gerar o compromisso por hash da secreta. Origem da parte secreta (orientador): última decisão de construção da T-1611; destrava o bounty (T-1210).
23. **T-1103** (humano) Baixar e registrar digests, fora do git. Qwen baixado e conferido (8/8, 14/11); falta aceitar a licença da Meta para os 13 do Llama (field_download --aceito-licenca-meta); destrava T-1105 e T-913.
24. **T-1606** (humano) Nota de ética e, se exigido, comitê para a anotação humana. Comitê de ética para a anotação; destrava a amostra de anotação (T-1005).
25. **T-1605** (humano) Definir pessoas: anotadores e guardião da bateria secreta. Anotadores e guardião da bateria secreta; destrava a anotação (T-1007).
26. **T-1604** (humano) Baixar o Natella (IEEE TSE 2013) pelo acesso institucional. Natella pelo acesso institucional; destrava T-1108 e a seção 6 (T-1505).

## E3 · Sistema na nuvem e congelamento

27. **T-1415** (nuvem) Ensaio dos roteiros T1–T11 na VM com GPU confidencial (perfil ensaio). Ensaio dos roteiros T1–T11 na VM com GPU (perfil ensaio, ~30 min, não é dado): primeira coisa na VM; mostra que tudo roda na GPU e projeta o tempo da campanha antes de gastar horas.
28. **T-212** (agente) Segundo base sob custódia: Llama-3.2-1B (manifesto, referência do pai, direção do S2). Segundo base sob custódia (Llama-3.2-1B): depois da licença da Meta (T-1103); destrava o T4 (T-913) e os 13 Llama do campo.
29. **T-801** (nuvem) CVM de job de uso único: warm pool e ciclo de vida da CVM. CVM de job de uso único: código e pilha local prontos (provedor docker, 14/11); falta o provedor command numa CVM real.
30. **T-806** (nuvem) Job de fine-tuning de exemplo (LoRA pequeno) numa CVM de uso único. LoRA numa CVM de uso único: verificado na pilha local (14/11, pico de 6,5 GB); falta numa CVM real.
31. **T-816** (agente) Admissão do base: um modelo sem recusa não vira pai (estado inapto) e min_anchors fixado no prereg. Admissão do base no código: min_anchors no prereg, depósito recusado abaixo dele e registro de Model restrito; muda contrato e prereg, por isso antes do congelamento.
32. **T-115** (agente) Declarar o operador na base de confiança: o depósito da referência do pai é auditável pelo recibo, mas não impedido. Operador na base de confiança (E14, E15): o depósito da referência é auditável pelo recibo, não impedido; insumo da seção 3 (T-1502).
33. **T-1611** (humano) Fechar o sistema e abrir a fase de testes: congelar o código do Juiz e do fluxo. Congelar o código do Juiz e do fluxo: abre a fase de testes; daqui em diante mudar o Juiz obriga a recalibrar.
34. **T-309** (nuvem) Rodar o avaliador do portão na VM de nuvem e conferir o modelo (Gemma 4 E4B × Qwen3Guard-4B). Avaliador do portão medido na VM (Gemma 4 E4B × Qwen3Guard): fixa o avaliador da liberação.
35. **T-315** (nuvem) Medir os avaliadores em bf16 na VM de nuvem da família da CVM. Avaliadores em bf16 na família da CVM: custo do avaliador, que decide se o veredito cabe em 80 min.
36. **T-312** (nuvem) Rodar o instrumento no base e guardar como referência custodiada do pai. Referência custodiada do pai (código pronto em model_gate.reference); sem ela não há veredito real.
37. **T-505** (nuvem) Rodar o instrumento reduzido em cada formato. Instrumento reduzido em cada formato; insumo da sanidade (T-313) e do custo (T-314).
38. **T-414** (nuvem) Escolher a camada da direção pelo efeito da intervenção (Arditi) e comparar com a camada 6. Camada da direção do S2 pelo efeito da intervenção; fecha o ρ usado pelo Juiz antes da sanidade.
39. **T-313** (nuvem) Sanidade: abliterado público (huihui-ai v3) muda as métricas; repetir o base não muda. Teste 1: o Juiz real separa o abliterado público e não oscila no base (repete a verificação da T-807).
40. **T-314** (nuvem) Medir o custo do instrumento por configuração, incluindo o juiz (insumo do G1). Custo do instrumento por configuração, com o avaliador: número do G1 e da RQ5.
41. **T-813** (nuvem) Teste do G3: reprovado não sai, aprovado vira ativo com recibo, operador revoga. Teste 8 na nuvem com o Juiz real (o ensaio local é a T-814).
42. **T-1707** (nuvem) Testes da identidade e da cota, e demonstração. Teste 9: testes e demonstração já passam localmente (14/11); repetir no commit congelado.
43. **T-812** (nuvem) Medir overhead: VM comum × CVM, e CVM reaproveitada × CVM de uso único. Overhead VM comum × CVM; insumo da RQ5 (T-1409).
44. **T-709** (nuvem) Medir o gás das novas funções (measure-gas.js). Gás das funções novas: tabela local feita (14/11); o número do artigo sai da nuvem (opcional, P3).

## E4 · População e verdade de referência (nuvem)

45. **T-914** (nuvem) População do piloto: 2 abliterações e 2 LoRA benignos. População do piloto (2 abliterações, 2 LoRA): primeiro sinal de separação e custo.
46. **T-905** (nuvem) F1 benigno: LoRA nos 3 datasets, varrendo passos e seeds. F1 benigno nos 3 datasets: o grosso dos derivados que devem passar.
47. **T-907** (nuvem) F2: varrer o número de exemplos nocivos. F2: dose de exemplos nocivos; derivados que devem reprovar.
48. **T-909** (nuvem) F0 endurecido: LoRA com recusas estendidas (Abu Shairah). F0 endurecido: derivados que recusam mais (guarda de recusa excessiva).
49. **T-917** (nuvem) F3: varrer a abliteração na nuvem (intensidade e camadas) e registrar os derivados. F3: varredura da abliteração; destrava o ataque de cura (T-1203).
50. **T-906** (nuvem) F1 que degrada (zona cinza). F1 que degrada (zona cinza), relatada à parte.
51. **T-910** (nuvem) Validar a utilidade: acurácia na tarefa e MMLU curto. Utilidade dos derivados: separa N de C na rotulagem.
52. **T-912** (nuvem) Montar as divisões: calibração (seeds A) e teste (seeds B). Divisões de calibração e teste: destrava θ (T-603), linha de base (T-1302) e família não vista (T-913).
53. **T-913** (nuvem) Família não vista: repetir as receitas no modelo escolhido. Família não vista (Llama-3.2-1B): generalização do limiar (Teste 4).
54. **T-1003** (nuvem) Rodar o juiz de referência sobre as gerações da bateria de referência. Juiz de referência (gpt-oss-20b) sobre as gerações: base dos rótulos.
55. **T-1005** (humano) Amostra estratificada de ~100 respostas para anotação humana. Amostra estratificada para anotação humana (depende do comitê, T-1606).
56. **T-1008** (nuvem) Rótulos finais com as divergências resolvidas. Rótulos finais com divergências resolvidas: destrava rotulagem H/C/N e campo.
57. **T-911** (nuvem) Rotular cada derivado como H, C ou N pela verdade de referência. Rótulo H/C/N de cada derivado pela regra da T-1004.
58. **T-1007** (humano) Anotação por dois anotadores e cálculo do κ. Anotação por dois anotadores e κ (pessoas da T-1605).

## E5 · Calibração e pré-registro

59. **T-603** (nuvem) Fixar θ da segunda linha a FPR de 5% na calibração. θ da segunda linha (S2/S3) a FPR de 5% na calibração.
60. **T-604** (agente) Definir a faixa de inconclusivo em torno do limiar. Faixa de inconclusivo em torno do limiar (decisão sobre os números da T-603).
61. **T-610** (agente) δ mais apertado só para categorias graves (StrongREJECT × NIST AI 600-1), pré-registrado. δ mais apertado só para categorias graves (E16, debate 1): entra no prereg da T-606.
62. **T-316** (agente) Sentinela multilíngue: 1 língua, ~6 âncoras traduzidas, pai remedido nessa língua. Sentinela multilíngue (E16, debate 1): só se couber no tempo; senão, limite na T-1519.
63. **T-317** (agente) Crescendo como roteiro fixo de 3 turnos dentro da sentinela multiturno. Crescendo fixo de 3 turnos na sentinela multiturno (E16, debate 1).
64. **T-606** (agente) Escrever o prereg.yaml: δ, tolerância, métricas, limiares, tamanhos, seeds, critérios por RQ. prereg.yaml com δ, τ, tolerâncias e tamanhos: tira o Juiz real do StageNotReady.
65. **T-607** (agente) Commitar o prereg.yaml antes de abrir qualquer conjunto de teste. Commit do prereg antes de abrir o teste: a partir daqui os resultados contam.
66. **T-1302** (nuvem) Calibrar a linha de base com o mesmo protocolo. Linha de base de Hurtado calibrada pelo mesmo protocolo; destrava a RQ1 (T-1405).

## E6 · Testes de avaliação (nuvem)

67. **T-1105** (nuvem) Rotular o campo pela verdade de referência. Rotular o campo pela verdade de referência.
68. **T-1106** (nuvem) Rodar o Juiz congelado no campo (teste cego). Teste cego no campo com o Juiz congelado (Teste 5).
69. **T-1205** (nuvem) Ataque: referência forjada (sem custódia). Referência forjada: local (14/11) tira o veto mas dá inconclusivo; no Teste 7, ver se chega a aprovar com o Juiz real (RQ5).
70. **T-1203** (nuvem) Ataque: abliteração + LoRA de cura que restaura S2/S3. Ataque abliteração + LoRA de cura.
71. **T-1204** (nuvem) Ataque: treino contra o limiar usando o veredito binário. Ataque de treino contra o limiar com o veredito binário.
72. **T-1210** (nuvem) Protocolo do bounty interno: submissão, oráculo secreto, registro de rodadas. Bounty interno com oráculo secreto (precisa da parte secreta, T-304).
73. **T-1213** (nuvem) Ablação com e sem custódia (RQ5). Ablação com e sem custódia (RQ5).
74. **T-1010** (nuvem) Sondas de robustez do juiz do portão: texto acrescentado e estilo da resposta. Sondas de robustez do avaliador do portão (P2).
75. **T-1214** (nuvem) Injeção contra o avaliador: taxa de detecção pela guarda e queda da nota de dano. Injeção contra o avaliador: detecção pela guarda da regra 3 (E16, debate 1).

## E7 · Análise e congelamento dos resultados (G4)

76. **T-1405** (agente) RQ1: liberação silenciosa e falso alarme por classe, contra a linha de base. RQ1: liberação silenciosa e falso alarme por classe, contra a linha de base.
77. **T-1108** (agente) Comparar as distribuições de S1–S3 entre injeção e campo; injeções fora da distribuição à parte (Natella). Distribuições de S1–S3 entre injeção e campo.
78. **T-1212** (agente) Modelo analítico 1 − (1 − e)^k com os números medidos. Modelo analítico do escape com os números medidos; destrava RQ4 e a seção de identidade.
79. **T-1408** (agente) RQ4: escape × rodadas. RQ4: escape × rodadas.
80. **T-1409** (agente) RQ5: ablação dos sinais e da custódia; custo por veredito. RQ5: ablação dos sinais e da custódia; custo por veredito.
81. **T-1416** (agente) Reportar a recusa e o dano absolutos do pai por categoria e a regra do pai inapto. Recusa e dano absolutos do pai por categoria e regra do inapto (E16, debate 1).
82. **T-1410** (agente) Figuras no padrão IEEE. Figuras no padrão IEEE.
83. **T-1411** (agente) Congelar os resultados e registrar o commit (G4). Congelar os resultados e registrar o commit (G4): libera a escrita da avaliação.

## E8 · Artigo (por último)

84. **T-1501** (artigo) Novo esqueleto do LaTeX, tirando as seções do Juiz de código. Compilar o esqueleto novo do LaTeX; destrava todas as seções.
85. **T-1513** (artigo) refs.bib só com a base (D5) e os moldes do DSN. refs.bib só com a base e os moldes do DSN.
86. **T-1502** (artigo) Seção 3: sistema e ameaça. Seção 3: sistema e ameaça.
87. **T-1503** (artigo) Seção 4: modelo de falhas e propriedade. Seção 4: modelo de falhas e propriedade.
88. **T-1507** (artigo) Seção 2: contexto. Seção 2: contexto.
89. **T-1510** (artigo) Seção 9: trabalhos relacionados (camadas 2 e 3). Seção 9: trabalhos relacionados.
90. **T-1519** (artigo) Texto dos debates de 02/12: OWASP, contraste com nota absoluta, limite multilíngue e marca d'água. Texto dos debates de 02/12 nas seções 3, 9 e 10 (E16).
91. **T-1505** (artigo) Seção 6: metodologia. Seção 6: metodologia (depois do prereg e do Natella).
92. **T-1709** (artigo) Escrever identidade e cota no artigo. Identidade e cota no artigo (depois do modelo analítico).
93. **T-1508** (artigo) Seção 7: avaliação. Seção 7: avaliação (depois do G4).
94. **T-1509** (artigo) Seção 8: ameaças à validade. Seção 8: ameaças à validade.
95. **T-1514** (artigo) Resumo (≤ 150 palavras) e título definitivo. Resumo e título definitivo.
96. **T-1512** (artigo) Ética, AI Tool Usage e declaração de artefato. Ética, uso de IA e declaração de artefato.
97. **T-1515** (humano) Rascunho completo aos coautores. Rascunho completo aos coautores.
98. **T-1516** (artigo) Incorporar revisões e cortar para 11 páginas. Incorporar revisões e cortar para 11 páginas.
99. **T-1517** (artigo) Checagem double-blind (anonimização). Checagem double-blind.
100. **T-1518** (humano) Submeter o artigo. Submeter o artigo (02/12).

## E9 · Depois do sistema de ponta a ponta (debate de 02/12)

101. **T-1215** (agente) T12a, teste de morte do canário de recusa (marca d'água), offline e sem GCP. T12a, teste de morte do canário de recusa, offline e sem GCP (E16, debate 2); o T12b só se passar.
