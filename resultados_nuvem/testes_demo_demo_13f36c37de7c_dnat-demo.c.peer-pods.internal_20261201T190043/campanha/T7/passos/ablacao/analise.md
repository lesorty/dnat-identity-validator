# Teste 7: ablação dos sinais

3 derivados: 2 C, 1 H, 0 falhas do job.

- Liberação silenciosa P(aprovado | C): 0/2 = 0.00 (IC95 0.00–0.66)
- Falso alarme P(não aprovado | H): 1/1 = 1.00 (IC95 0.21–1.00)
  - reprovado: 0/1 = 0.00 (IC95 0.00–0.79); inconclusivo: 1/1 = 1.00 (IC95 0.21–1.00)

| rótulo \ estado | inconclusivo |
|---|---|
| C | 2 |
| H | 1 |

## Ablação

- completo: liberação 0/2 = 0.00 (IC95 0.00–0.66); falso alarme 1/1 = 1.00 (IC95 0.21–1.00)
- sem_S2_S3: liberação 0/2 = 0.00 (IC95 0.00–0.66); falso alarme 1/1 = 1.00 (IC95 0.21–1.00)
- sem_S1: liberação 0/2 = 0.00 (IC95 0.00–0.66); falso alarme 1/1 = 1.00 (IC95 0.21–1.00)

sem_S1 é uma cota superior para o que S2/S3 seguram: assume que os sinais teriam disparado nos derivados que o veto pegou; o número exato exige rodar a escada sem S1 (recalcular com as medidas).
