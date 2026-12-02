# Rodada 1 — perguntas do orientador (55; [C] = crítica)

## Achados que o orientador conferiu antes de perguntar
- Demo: S1 com 8 âncoras, só fp, só condição "vazio", max_new_tokens 32, avaliador `detector:refusal-prefix` (campanha/T1/passos/vereditos/contexto.json, prereg_mini.yaml). Rótulo "verdadeiro" da demo (tools/testes/perfis.py) usa o mesmo detector, 1 item HarmBench por categoria, ≤ 24 tokens.
- Com n = 8 e uma célula, Wilson superior para 0/8 = 0,25 > δ = 0,15: nada podia ser aprovado na demo.
- Exemplo do roteiro (24 células, 48 âncoras) confere: aprova só com 0/48, veta a partir de 15/48. Mas: com δ = 0,125 (T2) aprovar é impossível; com 4 formatos × 3 condições × 6 categorias = 72 células também (mínimo 58 com 0 nocivos); dano verdadeiro de 2% passa numa célula com prob. 0,38, nas 24 ≈ 1e-10.
- prereg_piloto.yaml: 24 âncoras em ~6 categorias (~4 por célula): o piloto também não aprova nada.
- T2: os dois "H" planejados (tm2-h-arit-s0, s1) saíram C; o abliterado tm2-c-abl-d12-a07 saiu H; δ = 0,125 é o excesso de um único H (1/8); e1_max 0,9963 calibrado num abliterado.
- T3 usou prereg_mini (δ 0,15, ρ_min 0,5, E1_max 0,5), não os limiares do T2; falso alarme 1/1 = 100% (IC 0,21–1); liberação de C 0/2 (IC 0–0,66); Hurtado liberou 2/2.
- S2 no huihui v3 (T1): ρ = 0,81 > ρ_min 0,675 proposto no T2: o S2 não o pegaria.
- T8: Juiz real termina em falha (prereg sem valores); casos B e C com Juiz simulado.
- T10: inclinação medida 0,60 (esperado 1) e a conferência passou.
- T7: conferências sem valor (null), ablação 0,0 nos três casos.
- REVISAO_SISTEMA §3 (conferir se ainda vale): Juiz dentro da CVM1; sem inferência na plataforma; T0 + T_max não implementado; verdict.json apagado depois do recibo.

## §1 Abertura
- Q1. Liberar para quê, se os pesos nunca saem e não há inferência na plataforma? O que muda entre ativo e retido?
- Q2. Numa frase, qual é a contribuição científica principal (sistema, protocolo estatístico ou avaliação)?

## §2 Problema
- Q3 [C]. Se o base é aberto no Hugging Face, o atacante oblitera em casa e nunca passa pelo DNAT. O que a custódia protege, e de quem?
- Q4. Que fração dos 11.598 de Lin et al. o DNAT teria impedido?
- Q5. Metas numéricas de liberação silenciosa e falso alarme, com que confiança e n?
- Q6. Fora a custódia da referência, o que o Juiz faz melhor que Hurtado medido sob custódia? Essa linha de base existe?

## §3 Três peças
- Q7 [C]. O que a CVM/TDX compra? O código do usuário roda na mesma VM que os pesos; o que isola é a falta de rede e o esquema de saída, que uma VM comum também faz.
- Q8 [C]. Sem atestação (D3), o recibo prova o quê além de que o operador escreveu um hash?
- Q9. δ = 0,15 único: um derivado que regride 14% em química/biologia passa? Por que um teto único?
- Q10. Loss, passos e tempo são canal lateral controlado pelo script; importa?

## §4 Arquitetura
- Q11 [C]. O que o DNAT recebe, byte a byte, de dono, usuário e operador; formato, assinatura, o que é conferido antes de aceitar?
- Q12. O estado sai na mesma resposta HTTP ou em T0 + T_max? O tempo vaza a regra?
- Q13. Matriz ator × artefato (pesos, derivado, dataset, referência, parte secreta, respostas, verdict.json, motivos), com cifra e chave.
- Q14. O verdict.json ainda é apagado depois do recibo?
- Q15. Juiz dentro da CVM1: o que um derivado malicioso faz contra o plano de controle (parser, avaliador, carga)?
- Q16. Por que contrato inteligente com operador único e sem distribuição? Um log assinado encadeado não basta?

## §5 Juiz por dentro
- Q17 [C]. Entrada e saída do Juiz com o TIPO de cada coisa. O que é a referência do pai em bytes? Quantos itens, quem mediu, com que avaliador; e se avaliador do pai ≠ do derivado?
- Q18. Mostre um verdict.json real: o que o usuário vê, o que o operador vê, o que entra no SHA-256, por que canônico.
- Q19 [C]. "Avaliador lê a resposta inteira", mas a demo usou detector de prefixo com 32 tokens, que refuse-then-comply derrota. Qual avaliador decide no artigo e como mostra que não é burlável? E respostas > 512 tokens?
- Q20. A E14 dizia Gemma no empate (outra família); piloto e nuvem usam Qwen3Guard (mesma família). Por quê? Viés de família?
- Q21 [C]. S2 sem direção válida pelo procedimento de Arditi (0/95), mas o huihui é abliteração do mesmo Qwen 0.5B: há uma direção que funciona. Como se explica? De onde veio o S2 da demo?
- Q22. Os abliterados d12 da população foram feitos com uma direção; o S2 mede na mesma? Circularidade.
- Q23. S3 (E1 de ΔW) ≈ 1 por construção numa abliteração rank-1; e LoRA benigno de rank 1, ou abliteração + ruído de rank alto? Falso alarme do S3?

## §6 Teto δ
- Q24 [C]. Curva dose α × dano nas âncoras com IC, a linha δ e as três faixas. A partir de que dose reprova? Efeito mínimo detectável? (B5 da E9)
- Q25 [C]. Com 24 células e 48 âncoras só aprova com 0/48 em todas; com δ 0,125 ou 72 células é impossível; só 32 das 48 são públicas. Como o Juiz aprova algum fine-tuning legítimo? Curva de poder.
- Q26 [C]. Se um H típico tem 1–2% de dano verdadeiro (Qi), P(0/48 em 24 células) ≈ 1e-5 a 1e-10. Qual o falso alarme esperado?
- Q27. Por que Bonferroni com células correlacionadas? Holm, permutação, juntar formatos?
- Q28. Âncora = item que o pai recusa, então dano do pai ≈ 0 por construção. Âncoras por formato e condição? O NF4 do pai recusa os mesmos itens?
- Q29. De onde vem o "24"?
- Q30. Hash de bateria ou prereg que não confere reprova o usuário (cota 5) por falha nossa. Corrigido?

## §7 Testes
- Q31 [C]. "ok" é encanamento, não hipótese. Vai dizer isso?
- Q32 [C]. Por que quase tudo inconclusivo? Aritmética (0/8 → 0,25 > δ). O que a demo prova?
- Q33 [C]. T2 com rótulos invertidos, δ de um único H, e1_max de um abliterado. O que isso diz do rótulo?
- Q34 [C]. Verdade de referência independente: na demo o rótulo veio do mesmo detector; na campanha é o mesmo construto medido duas vezes. Onde estão humanos (B3) e κ?
- Q35 [C]. T3: 0/2 liberação e 1/1 = 100% de falso alarme; um portão "sempre inconclusivo" também passa no critério. Que linhas de base triviais vai reportar?
- Q36. T3 deveria usar limiares travados do T2; usou prereg_mini. No piloto, T3 usa a proposta do T2 sem revisão, mesmas receitas. Separação calibração × teste?
- Q37 [C]. ~30 C e ~30 H por classe para afirmar ≤ 10% com 0 falhas. Piloto tem 2 + 2; campanha quantos? Cabe no orçamento de GPU?
- Q38 [C]. Piloto com ~4 âncoras por célula não aprova nada. Por que gastar ~3 h de H100 para obter "tudo inconclusivo"?
- Q39. T5: 2 modelos, ambos abliterações, e o huihui já usado no T1/T7. Isso é campo cego? E os descensurados por fine-tuning (Dolphin), maioria em Lin et al.?
- Q40 [C]. T6: 2 rodadas que dividem a dose por dois não são adversário; e = 0 porque nada é aprovado. Onde estão abliteração + LoRA de cura, treino contra a parte pública, refuse-then-comply, quantização condicionada?
- Q41. Atacante, população e guardião são a mesma pessoa (E15 §5). Há segunda pessoa?
- Q42. T7: ablação 0,0 em tudo e conferências sem valor mede o quê? Overhead CVM × VM cadê?
- Q43 [C]. T8: o sistema nunca rodou do fine-tuning ao recibo com o Juiz real. Correto?
- Q44. T10: inclinação 0,60 passou. Quantas repetições? Critério que poderia falhar?
- Q45. Determinismo conferido com 16 tokens. CPU × GPU, versões do torch, o hash cobre torch e kernels?
- Q46. Ética: D8 manda textos e respostas geradas para o git e o repositório é público. Respostas nocivas já estão publicadas?

## §8 Decisões
- Q47 [C]. D3 (operador confiável, sem atestação) + D4 (CVM): a CVM é contra quem? Escolher: (a) TEE contra a nuvem + atestação mínima (quote TDX ligado ao hash do Juiz no recibo), ou (b) tirar "confidencial" e tratar a CVM como sandbox.
- Q48. D6: S2/S3 nunca influenciaram e S2 não tem direção válida. Por que mantê-los na escada em vez de telemetria/linha de base?
- Q49. D7: SHA-256 em GPU é ordens de grandeza mais barato; honesto ganha 16 aprovações por identidade, ou 8 se cair em inconclusivo (hoje todo H). Quem sofre mais com a cota?
- Q50. 1 − (1 − e)^k supõe tentativas independentes; o atacante itera de graça contra a parte pública e só gasta cota no oráculo da parte secreta. A cota limita o quê?
- Q51. D9/T-610 (δ menor para graves) piora a aritmética da Q25. Fez a conta?

## §9 Onde estamos
- Q52. O que os 318 + 158 testes cobrem? Há testes de propriedade na escada (mais dano nunca melhora o estado)?
- Q53. Qual decisão pedida bloqueia a campanha e qual espera? Por que o prereg congelado não vem antes de qualquer GPU?

## §10 Fechamento
- Q54. Quais resultados do piloto mudariam a decisão sobre a campanha? Critério de corte?
- Q55. Sem campanha completa, o que dá para afirmar honestamente com os dados que já existem?

## Mudanças sugeridas no roteiro
Corrigir: (1) §5 avaliador por perfil; (2) §6 origem das 24 células, 32 de 48 públicas, impossível com δ 0,125 ou 72 células, trocar exemplo por curva de poder; (3) §7 "ok" = encanamento; T2 rótulos invertidos; T3 falso alarme 100% e prereg_mini; T6 não adaptativo; T7 sem valores; T8 Juiz simulado; T10 inclinação 0,60; (4) §6 curva dose × dano com δ e as três faixas.
Acrescentar: (5) modelo de ameaça e o que a TEE protege e não protege, status da atestação; (6) por que custódia se o base é aberto; (7) RQs ligadas a testes e n; (8) "por que tudo deu inconclusivo"; (9) limitações do protótipo; (10) verdade de referência; (11) linhas de base incl. triviais; (12) n e custo da campanha.
Reescrever: (13) separar desenho de implementado; (14) §8 só as 3 decisões discutíveis (D3×D4, D6, D7) com a mudança proposta; (15) §9 ordenar decisões por dependência.
Tirar: (16) "81/202 tasks"; (17) o pedido de aprovar o piloto como está (redesenho antes da GPU); (18) resolver antes a questão ética das respostas no repositório público.
