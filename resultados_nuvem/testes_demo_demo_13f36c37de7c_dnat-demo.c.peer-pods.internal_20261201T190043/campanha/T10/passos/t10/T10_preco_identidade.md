# Teste 10: o preço da identidade

Teste 10 (P6): o preço da identidade. Medido na máquina onde rodou; o d acima do medido é extrapolado de 2^d ÷ taxa.

Máquina: Intel TDX, 8 CPUs lógicas, Node v22.22.1. Commit `13f36c3`.

## Taxas de hash

| Quem | Hashes SHA-256 por segundo |
|---|---:|
| 1 núcleo | 564.037 |
| 8 núcleos | 2.158.795 |

## Prova medida num núcleo

| d | repetições | mediana | média | esperado (2^d ÷ taxa) |
|---:|---:|---:|---:|---:|
| 16 | 2 | 99.6 ms | 99.6 ms | 116.2 ms |
| 17 | 2 | 214.6 ms | 214.6 ms | 232.4 ms |
| 18 | 2 | 286.8 ms | 286.8 ms | 464.8 ms |

Lei do custo: inclinação de log2(hashes) em d = **0.603 ± 0.925** (esperado 1), razão Σhashes ÷ Σ2^d = **0.74** (esperado 1), com 6 provas.

## Conferir custa um hash, em qualquer d

| d | conferências | tempo por conferência |
|---:|---:|---:|
| 8 | 100.000 | 1.77 µs |
| 12 | 100.000 | 1.76 µs |
| 16 | 100.000 | 1.77 µs |

## Tempo para criar uma identidade (extrapolado de 2^d ÷ taxa)

| d | 1 núcleo | 8 núcleos |
|---:|---:|---:|
| 20 | 1.9 s | 485.7 ms |
| 24 | 29.7 s | 7.8 s |
| 26 | 119.0 s | 31.1 s |
| 28 | 7.9 min | 2.1 min |
| 30 | 31.7 min | 8.3 min |
| 32 | 2.1 h | 33.2 min |
| 36 | 33.8 h | 8.8 h |

**d de referência** (menor d em que uma identidade custa pelo menos o alvo):

| Alvo | 1 núcleo | 8 núcleos |
|---|---:|---:|
| 1 h | 31 | 33 |
| 5 h | 34 | 36 |

Razão criar ÷ conferir em d = 30, num núcleo: **1.07e+9**.

## A prova não se reaproveita

| Caso | HTTP | Esperado |
|---|---:|---:|
| a prova de A registra A | 201 | 201 |
| a mesma prova não registra outra chave | 400 | 400 |
| prova feita para outra implantação é recusada | 400 | 400 |
| a mesma chave não registra duas vezes | 409 | 409 |

## Conferências

- ✅ a lei do custo vale: inclinação de log2(hashes) em d a até 3 erros-padrão de 1
- ✅ a média de hashes tem a ordem de 2^d: razão agregada entre 1/3 e 3
- ✅ conferir não depende de d: o maior tempo é menos que 3× o menor
- ✅ conferir custa menos de 1 ms
- ✅ todas as provas conferidas eram válidas
- ✅ a prova não se reaproveita (outra chave, outra implantação, chave repetida)
- ✅ os núcleos juntos fazem mais hashes que um núcleo
