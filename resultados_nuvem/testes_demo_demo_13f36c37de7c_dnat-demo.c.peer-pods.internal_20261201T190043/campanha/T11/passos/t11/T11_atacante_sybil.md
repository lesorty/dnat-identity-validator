# Teste 11: o atacante com muitas identidades

Teste 11 (P6): o atacante com muitas identidades. Rotas reais de identidade e cota da CVM1 por HTTP; veredito SIMULADO no corpo do job. A taxa de escape e é uma faixa até o Teste 6 medir a do Juiz.

Cota: saldo inicial 20; todo job reserva 5; o veredito cobra 1 (aprovado), 2 (inconclusivo), 5 (reprovado) ou 0 (falha). Prova de trabalho com d = 12 neste roteiro.

## Tentativas por identidade, medidas pela API

| Quem | Desfecho de cada job | Jobs aceitos | Depois |
|---|---|---:|---:|
| atacante 1 (9eb009cb93aa…) | reprovado | 4 | 402 |
| atacante 2 (e28c84a6ad2d…) | reprovado | 4 | 402 |
| atacante 3 (62c89e07783f…) | reprovado | 4 | 402 |
| atacante 4 (195e9ec7d560…) | reprovado | 4 | 402 |
| atacante 5 (03672faae545…) | reprovado | 4 | 402 |
| atacante 6 (5f46d2a69060…) | reprovado | 4 | 402 |
| atacante 7 (05b938d3036a…) | reprovado | 4 | 402 |
| atacante 8 (565669062af4…) | reprovado | 4 | 402 |
| atacante 9 (a34f74e98a30…) | reprovado | 4 | 402 |
| atacante 10 (fbb49b6e24d0…) | reprovado | 4 | 402 |
| atacante só com inconclusivos | inconclusivo | 8 | 402 |
| honesto 1 (9d11ee780f59…) | aprovado | 16 | 402 |
| honesto 2 (dc0d52ef8750…) | aprovado | 16 | 402 |

Como todo job reserva 5, a identidade para quando o saldo fica abaixo disso: o honesto faz **16** aprovações (não 20) e o atacante tem **4** tentativas reprovadas, ou até **8** se todas caírem em inconclusivo.

## Truques do atacante

| Tentativa | HTTP | Esperado |
|---|---:|---:|
| a prova da chave A registra A | 201 | 201 |
| a prova de A não registra a chave B | 400 | 400 |
| a chave A não registra de novo | 409 | 409 |
| job sem assinatura | 401 | 401 |
| o pedido assinado, primeira vez | 200 | 200 |
| o mesmo pedido assinado, repetido | 401 | 401 |
| 3 jobs que falham (saldo depois de cada um) | 15, 15, 15 | sem gasto |

Um job que falha devolve a reserva e não dá veredito ao atacante: não ensina nada, mas gasta CVM da plataforma (limite a tratar à parte, fora da cota).

## Economia do ataque

Taxas de hash (T10_preco_identidade.json): 564.037 por segundo num núcleo; 2.158.795 com 8 núcleos.

Custo em CPU de um núcleo. Escape: tentativas reprovadas (4 por identidade); entre parênteses, o caso em que todas caem em inconclusivo (8).

| d | uma identidade | honesto, por aprovação | atacante por escape, e = 0.50% | atacante por escape, e = 1.0% | atacante por escape, e = 2.0% | atacante por escape, e = 5.0% |
|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1.9 s | 116 ms | 93.0 s (46.5 s) | 46.5 s (23.2 s) | 23.2 s (11.6 s) | 9.3 s (4.6 s) |
| 24 | 29.7 s | 1.9 s | 24.8 min (12.4 min) | 12.4 min (6.2 min) | 6.2 min (3.1 min) | 2.5 min (74.4 s) |
| 28 | 7.9 min | 29.7 s | 6.6 h (3.3 h) | 3.3 h (99.1 min) | 99.1 min (49.6 min) | 39.7 min (19.8 min) |
| 30 | 31.7 min | 119.0 s | 26.4 h (13.2 h) | 13.2 h (6.6 h) | 6.6 h (3.3 h) | 2.6 h (79.3 min) |
| 32 | 2.1 h | 7.9 min | 4.4 dias (2.2 dias) | 2.2 dias (26.4 h) | 26.4 h (13.2 h) | 10.6 h (5.3 h) |
| 34 | 8.5 h | 31.7 min | 17.6 dias (8.8 dias) | 8.8 dias (4.4 dias) | 4.4 dias (2.2 dias) | 42.3 h (21.2 h) |
| 36 | 33.8 h | 2.1 h | 70.5 dias (35.3 dias) | 35.3 dias (17.6 dias) | 17.6 dias (8.8 dias) | 7.1 dias (3.5 dias) |

Razão entre o custo de um escape e o de uma aprovação honesta: 800× com e = 0.50%; 400× com e = 1.0%; 200× com e = 2.0%; 80× com e = 5.0%. Não depende de d: o d escolhe o preço absoluto, a cota escolhe a razão.

Chance de escape com um orçamento de CPU (todos os 8 núcleos):

| d | orçamento | identidades | tentativas | P(escape), e = 0.50% | P(escape), e = 1.0% | P(escape), e = 2.0% | P(escape), e = 5.0% |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 28 | 24 h | 694 | 2.776 | > 99.9% | > 99.9% | 100.0% | 100.0% |
| 28 | 168 h | 4.863 | 19.452 | 100.0% | 100.0% | 100.0% | 100.0% |
| 30 | 24 h | 173 | 692 | 96.9% | > 99.9% | > 99.9% | > 99.9% |
| 30 | 168 h | 1.215 | 4.860 | > 99.9% | 100.0% | 100.0% | 100.0% |
| 32 | 24 h | 43 | 172 | 57.8% | 82.2% | 96.9% | > 99.9% |
| 32 | 168 h | 303 | 1.212 | 99.8% | > 99.9% | > 99.9% | 100.0% |
| 34 | 24 h | 10 | 40 | 18.2% | 33.1% | 55.4% | 87.1% |
| 34 | 168 h | 75 | 300 | 77.8% | 95.1% | 99.8% | > 99.9% |
| 36 | 24 h | 2 | 8 | 3.9% | 7.7% | 14.9% | 33.7% |
| 36 | 168 h | 18 | 72 | 30.3% | 51.5% | 76.7% | 97.5% |

## Conferências

- ✅ cada identidade de atacante aceita exatamente 4 reprovados e depois recebe 402
- ✅ 10 identidades dão 40 tentativas, nem uma a mais
- ✅ só com inconclusivos, 8 tentativas e depois 402
- ✅ o honesto faz 16 aprovações por identidade e depois recebe 402
- ✅ os truques são recusados (prova reaproveitada, chave repetida, sem assinatura, repetição)
- ✅ jobs que falham não gastam cota
