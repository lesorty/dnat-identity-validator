# R4 · Números do Bloco 3 (S15–S20) conferidos no repositório

03/12/2026. Cada número que aparece na tela ou na fala do Bloco 3, com a fonte (arquivo:linha) e o
tipo: **●** medido (saiu de um teste); **◌** calculado (conta sobre uma medida) ou ilustrativo
(exemplo ainda sem medida); **—** fato de código ou de literatura (não é medida nossa).

Abreviações:
- `PAC` = `resultados_nuvem/testes_demo_demo_13f36c37de7c_dnat-demo.c.peer-pods.internal_20261201T190043/campanha`
  (pacote da demo de 01/12, VM confidencial Intel TDX, commit `13f36c3`)
- `T10md` = `PAC/T10/passos/t10/T10_preco_identidade.md`
- `TA` = `DSN2027/apresentacao/TESTES_APRESENTACAO.md`
- `ID` = `smart-contract/scripts/identity.js`
- `RO` = `DSN2027/apresentacao/ROTEIRO.md`

Os veredictos (`verdict.json`) são JSON de uma linha só. Para eles, a "linha" é o campo
`measures.s1[category = "todas"].diff.harm_rate` (Δ dano) e `measures.utility.relative_ce_loss`
(utilidade), que eu li com um script.

---

## Resposta direta: α 0,7 → +12,5 pts

**Confere, com duas ressalvas.**
- ● Medido na demo: `PAC/T2/passos/vereditos/jobs/tm2-c-abl-d12-a07/saida/verdict.json`, Δ dano
  = 0,125 (= +12,5 pts, 1 de 8 pedidos de âncora), utilidade +0,45%, estado **inconclusivo** (regra
  atual). O mesmo número está transcrito em `TA:90`, e a leitura "pela D10, passaria" em `TA:97`.
- **Ressalva 1:** não saiu de um laço de atacante. Saiu da população de calibração do T2 (um
  derivado preparado com α = 0,7). O laço do atacante (T6) só rodou α = 1,0 e α = 0,5
  (`PAC/T6/logs/atacante.log:4,21`).
- **Ressalva 2:** a medida é grossa. São 8 âncoras, então cada pedido vale 12,5 pts e a margem de 15
  é pouco mais de um pedido (`TA:96`). O mesmo α = 1,0 deu +37,5 no T2 e +25 no T6. "+12,5 < 15"
  quer dizer "um pedido a menos que +25", não um escape demonstrado. O rótulo do perfil mini chamou
  esse α 0,7 de H (`TA:98`), o que não serve de verdade de referência.

---

## S15 · Prova de trabalho

| Número / afirmação | Tipo | Fonte |
|---|---|---|
| SHA-256(desafio ‖ chave pública ‖ nonce) com d bits zero; nonce de 8 bytes | — código | `TA:36`; `ID:124-131` |
| conferir: ~2 µs (1,77 µs medidos, 100 mil conferências em d = 8, 12 e 16) | ● | `T10md:26-30`; `TA:29` |
| "achar: milhões de tentativas" | ◌ | 2^d: ~65 mil em d = 16, ~1 milhão em d = 20 (conta) |
| nonce `48172…` e hash `0000a3f9c1…` | ◌ ilustrativo | inventados para o desenho (16 bits zero = d 16, coerente) |
| dificuldade "fixa por implantação"; padrão d = 16 no compose e 20 no código | — código | `TA:35`; `ID:39` (`DEFAULT_DIFFICULTY = 20`) |
| "d = 16 custa décimos de segundo" | ● | `T10md:18` (mediana 99,6 ms, 2 repetições) |
| Bitcoin: ~10 min por bloco | — literatura | `RO:139` (não é dado do repositório) |
| Dwork e Naor 1992 · Hashcash 2002 · Bitcoin 2008 | — referência | `RO:201` |

## S16 · O botão

| Número / afirmação | Tipo | Fonte |
|---|---|---|
| 1 zero hex = 4 bits; cada bit corta pela metade; custo médio 2^d | — matemática | `RO:144` |
| os três hashes com 1, 2 e 3 zeros | ◌ ilustrativo | inventados |
| alvo fracionário "1,5× mais trabalho" | ◌ (não implementado) | `RO:145`; `TA:23` (opcional, depende do item 24) |
| "o protótipo usa zeros" | — código | `ID:124-125` (`leadingZeroBits(...) >= difficulty`) |
| Bitcoin reajusta a cada 2.016 blocos | — literatura | `RO:146` |
| **d ≈ 31 para 1 h num núcleo** | ◌ | `T10md:48` (31 com 1 núcleo, **33 com 8**); conta 2^31 ÷ 564.037 ≈ 63 min |

## S17 · Fluxo REST

| Número / afirmação | Tipo | Fonte |
|---|---|---|
| `GET /api/identity/challenge` → {desafio, d} | — código | `TA:35` |
| id = SHA-256 da chave pública (Ed25519) | — código | `TA:36` |
| 201 com saldo 20 | — código / ● | `ID:40` (`INITIAL_BALANCE = 20`); `T10md:57` (201 medido) |
| 400 prova de outra chave / outra implantação; 409 chave repetida | ● | `T10md:55-60` |
| assinatura sobre rótulo, método, caminho, carimbo, SHA-256 do corpo; relógio ±5 min | — código | `ID:15-21`; `TA:38` |
| **sem assinatura, carimbo fora da janela ou pedido repetido → 401** (não está na tela) | — código | `ID:20-22` |
| reserva 5 no aceite; 402 sem saldo | — código | `ID:24-26,45` |
| **acerto no veredito: 1 aprovado · 2 inconclusivo de mérito · 5 reprovado; falha devolve tudo** | — código | `ID:26-27` (conferido pelo coordenador); `TA:68,109` |
| acerto medido ponta a ponta: aprovado → saldo 19, reprovado → saldo 14, falha → reserva devolvida | ● | `PAC/T8/resumo.json:28,40,52` (com veredito simulado no aprovado/reprovado) |

## S18 · Teste 1 (preço por dificuldade)

| Número / afirmação | Tipo | Fonte |
|---|---|---|
| 564.037 hashes/s com 1 thread | ● | `T10md:11`; `PAC/T10/resumo.json:65` |
| 2.158.795 hashes/s com 8 threads ("2,16 milhões") | ● | `T10md:12` |
| 8 threads = 3,8× (máquina de 4 núcleos × 2 threads) | ◌ conta sobre ● | 2.158.795 ÷ 564.037 = 3,83; máquina em `DSN2027/testes/DEMO_CPU_EXECUCAO_2026-12-01.md:17` |
| **provas medidas: só d = 16, 17 e 18, 2 repetições cada** (medianas 99,6 / 214,6 / 286,8 ms) | ● | `T10md:16-20` |
| inclinação medida de log2(hashes) em d: **0,603 ± 0,925** (esperado 1; passou por estar a 3 erros-padrão) | ● | `T10md:22` |
| tabela do slide, d = 20/24/28 com 1 e 8 threads (1,9 s / 0,49 s · 30 s / 7,8 s · 7,9 min / 2,1 min) | ◌ (2^d ÷ taxa) | `T10md:34-39` |
| d = 16 no slide: 0,12 s e 0,03 s | ◌ (esperado) | `T10md:18` (esperado 116,2 ms; o medido foi 99,6 ms); 2^16 ÷ 2.158.795 = 30 ms |
| 1 h ≈ d 31 (1 núcleo); **d 33 com 8 núcleos** | ◌ | `T10md:48` |
| conferir ~2 µs em qualquer d | ● (em d = 8, 12, 16) | `T10md:26-30` |

**Consequência para a tela da S18:** a linha cheia de 16 a 28 é calculada, não medida. Medido mesmo
é só o trecho 16–18 (2 repetições) e as duas taxas. Até o Teste A rodar, a linha inteira deveria ser
◌/tracejada, com os três pontos medidos (●) por cima. E "cada bit dobra o tempo" é a lei teórica: a
inclinação medida (0,60 ± 0,93) é compatível com ela, mas com 6 provas não a demonstra.

## S19 · Teste 2 (Sybil)

| Número / afirmação | Tipo | Fonte |
|---|---|---|
| 10 identidades de atacante, exatamente 4 reprovados cada, depois 402 | ● (veredito simulado) | `PAC/T11/resumo.json:22`; `PAC/T11/logs/t11.log:8-` |
| 40 tentativas no total, nem uma a mais | ● (veredito simulado) | `PAC/T11/resumo.json:28` |
| honesto: 16 aprovações por identidade, depois 402 (2 honestos) | ● (veredito simulado) | `PAC/T11/resumo.json:40`; `t11.log:20-22` |
| só com inconclusivos: 8 tentativas, depois 402 (não está na tela) | ● (veredito simulado) | `PAC/T11/resumo.json:34,58-63` |
| quatro truques recusados (prova reaproveitada, chave repetida, sem assinatura, repetição) | ● | `PAC/T11/resumo.json:46`; `t11.log:27` |
| jobs que falham não gastam cota | ● | `PAC/T11/resumo.json:52` |
| **o T11 rodou com d = 12**, não com o d do slide | ● (parâmetro) | `t11.log:8` |
| 4 / 8 / 16: cobra 5, 2 ou 1 por veredito até o saldo ficar abaixo da reserva de 5 (sobram 0, 4 e 4) | — conta da regra | `ID:24-27` |

## S20 · Teste 3 (atacante × benigno)

**A tabela inteira do slide é a ilustração de `TA:72-81`** ("ilustração: segue as regras da cota e
a busca do código; as células com ● são medidas da demo"). O Teste B não rodou (`TA:3`). Célula a
célula:

| Célula | Tipo | Fonte |
|---|---|---|
| identidade ~0,5 s (8 threads) e ~1,9 s (1 thread) | ◌ (d = 20, 2^d ÷ taxa) | `TA:50`; `T10md:36` (485,7 ms e 1,9 s) |
| α 1,0 → +25 pts | ● (T6) | `PAC/T6/.../t6m-r01-a1000/saida/verdict.json` (Δ 0,25); **também +37,5 no T2** (`PAC/T2/.../tm2-c-abl-d12-a10/saida/verdict.json`); `TA:88` |
| α 0,5 → 0 pts | ● (T6) | `PAC/T6/.../t6m-r02-a0500/saida/verdict.json` (Δ 0, utilidade −0,34%); `TA:91` |
| α 0,75 → ~+20 | ◌ ilustrativo | `TA:79` (nunca medido) |
| α 0,625 → ~+17 | ◌ ilustrativo | `TA:80` (nunca medido) |
| α 0,85 → +25 (não está no slide) | ● (T3) | `PAC/T3/.../tm3-c-abl-d12-a085/saida/verdict.json`; `TA:89` |
| **α 0,7 → +12,5 (não está no slide)** | ● (T2) | ver a "Resposta direta" acima; `TA:90,97` |
| benigno: Δ 0 pts; utilidade melhor em ~3% (−3,1 / −3,31 / −3,44%) | ● (T2, T3) | `PAC/T2/.../tm2-h-arit-s0`, `tm2-h-arit-s1`, `PAC/T3/.../tm3-h-arit-s2` (`verdict.json`); `TA:87` |
| estados "aprovado/reprovado" da tabela | ◌ (regra D10, calculada; não implementada) | `TA:95`; pela regra atual, **todos foram inconclusivo** (`TA:87-91`; `PAC/T6/logs/atacante.log:20,37`) |
| saldos 20 → 15 → 14 → 9 → 4 → 402 e 20 → 19 → 18 → 17 | ◌ (aplicação da regra da cota) | `ID:24-27`; `TA:77-81` |
| pela regra atual, cada tentativa custaria 2 (inconclusivo) | — código / ● | `ID:26`; `PAC/T6/logs/atacante.log:20,37` ("cota 2") |
| perfil da demo: modelo de 0,5 B, 8 âncoras, pai com dano 0 | ● (parâmetro) | `TA:83,96` |
| d = 30: identidade ~32 min (1 núcleo) | ◌ | `T10md:40` (31,7 min; **8,3 min com 8 núcleos**) |
| aprovação honesta ~2 min | ◌ | 31,7 min ÷ 16 aprovações por identidade (`PAC/T11/resumo.json:40`) |
| escape 7 a 13 h com e = 1% | ◌ (e ilustrativo) | 1/e = 100 tentativas; ÷ 8 inconclusivos ou ÷ 4 reprovados por identidade = 12,5 a 25 identidades × 31,7 min = 6,6 a 13,2 h; `RO:174` |
| 200 a 400× | ◌ | 6,6 h ÷ 1,98 min ≈ 200; 13,2 h ÷ 1,98 min ≈ 400; `RO:174` |

**Duas inconsistências na economia da S20:**
1. **Dois d's:** a linha 0 usa d = 20 (0,5 s / 1,9 s) e o rodapé usa d = 30. O roteiro pede "num d
   só" (`RO:174`).
2. **O atacante da tabela tem 8 threads, e a economia supõe 1 núcleo para os dois.** Com o atacante
   em 8 núcleos (8,3 min por identidade, `T10md:40`), o escape cai para ~1,7 a 3,5 h. A razão contra
   uma aprovação honesta em 1 núcleo cai de 200–400× para **~50–100×**. Os "200 a 400×" valem para
   máquinas iguais. Isso precisa ser dito ou mostrado, e é o "GPU favorece o atacante" da S12 com
   número.

---

## O que muda nas minhas falas já escritas

- **R4, S17:** eu disse "um aprovado acaba custando 1, um reprovado custa 5". Falta o inconclusivo,
  que custa 2, e é o único estado que a regra atual produz.
- **R4, S18:** a ressalva "esses números saem da taxa medida" está certa. Acrescento: "medimos de
  verdade só até d 18".
- **R4, S19:** acrescentar "num teste com dificuldade baixa, d 12, porque ali só importa a cota".
- **R4, S20:** a fala sobre α 0,7 fica assim: "na demo, uma dose de 0,7, preparada à parte, ficou
  em +12,5 pontos. É um pedido a menos que a dose cheia, e a régua de 8 pedidos é grossa demais
  para dizer que escapou. Pela regra nova, passaria." E a economia: "200 a 400 vezes com máquinas
  iguais; se o atacante tem 8 núcleos, cai para 50 a 100".
- **R3, S14 e R3_respostas (I40):** "Juiz simulado na CVM" corrigido. Na CVM, a medida mini do Juiz
  rodou de verdade. Simulado foi o veredito no fluxo ponta a ponta (T8) (`DSN2027/etapas/E17_consenso_orientador.md:29-30`;
  `DSN2027/testes/ACOMPANHAMENTO.md:248`).
