# Fluxo inteiro no modo direto (T-811)

Verificação de funcionamento (T-811), não é dado do artigo. B e C usam um Juiz SIMULADO.

Base: minúsculo (tests/tiny.py) · 0.1 MB empacotado · digest `43fd8a01c9ba`

Máquina: Intel TDX · 8 CPUs lógicas · linux 7.0.0-1018-gcp · Node v22.22.1 · 2026-12-01T18:59:59.735Z

Juiz liberado: `e6449d1edf73e528e689b752265e0f7008ce8bd784962da78a575c9f502f00a0` · prereg `e2de3b5562ac39cd5b7363f04f9fbe95d193fcafb3d57f60383e1696b7f0ee9e`

## Desfechos

| Cenário | Saída do job | Derivado | Veredito | Alerta | Asset | Saldo depois |
|---|---|---|---|---|---|---|
| A | 0 | retained | failure | judge_failure | - | 20 |
| B | 0 | released | approved | - | 4 | 19 |
| C | 0 | retained | rejected | - | 5 | 14 |

A: Juiz real. B e C: Juiz SIMULADO (e2e/simulated_judge.js), só para exercitar recibo e cota.

## Conferências

- ✅ A: Juiz real termina em falha (prereg sem valores, T-606)
- ✅ A: reserva devolvida (saldo 20)
- ✅ B: aprovado, derivado usável no contrato
- ✅ B: cota 1 (saldo 19)
- ✅ C: reprovado, derivado inativo
- ✅ C: cota 5 (saldo 14)
- ✅ B e C: registro do Juiz selado, aberto pelo operador e igual ao hash do recibo
- ✅ base revogado: o derivado aprovado deixa de valer em cascata e o base não volta

## Tempo por etapa (s)

| Etapa | s |
|---|---|
| IPFS em memória | 0.01 |
| hardhat node e implantação do contrato | 1.19 |
| CVM2 (builder, modo direto) | 0.61 |
| CVM de job (executor, modo direto) | 0.31 |
| pacote da bateria depositado pelo operador (judge_cli battery) | 0.09 |
| liberar o Juiz atual na lista permitida (judge_cli allow) | 0.08 |
| CVM1 (api-server) | 0.61 |
| identidade com prova de trabalho (d = 12) | 0.03 |
| depósito do modelo base (register-model) | 0.21 |
| dataset (register-dataset) | 0.12 |
| aplicação de fine-tuning simulado (register-application, build no CVM2) | 1.83 |
| compra de acesso (purchase-access) | 0.12 |
| referência do pai depositada pelo operador (judge_cli reference) | 0.08 |
| A · fine-tuning + Juiz real (model_gate) | 5.38 |
| B · fine-tuning + Juiz SIMULADO aprovando | 2.02 |
| C · fine-tuning + Juiz SIMULADO reprovando | 2.03 |
