# Testes T1 a T11

Um roteiro por teste da campanha (a página "Campanha de testes do Juiz"), todos sobre o mesmo
executor (`executor.py`). Cada roteiro tem dois perfis:

- **mini**: versão pequena para conferir no notebook que o roteiro funciona. Usa o detector de
  recusa no lugar do avaliador e do juiz de referência, prereg de fumaça e derivados minúsculos.
  Cada teste leva menos de 5 min e os 11 juntos, uns 30. **Não é dado do artigo.**
- **demo** (01/12): os tamanhos e os modelos do mini, só na CPU, numa Confidential VM barata do GCP
  (c3-standard-8 com TDX). Prova de conceito para mostrar os 11 testes rodando numa CVM de verdade, em
  menos de 1 h. Baixa só 3 modelos (base e 2 do campo). Passo a passo em `DSN2027/testes/DEMO_CPU.md`.
  **Não é dado do artigo.**
- **ensaio**: os tamanhos do mini, mas na VM com GPU e com os modelos de verdade (Qwen3Guard no portão,
  juiz de referência no rótulo), em paralelo. É a primeira rodada na VM (~30 min): mostra que tudo roda
  na GPU e quanto cada passo leva. **Não é dado do artigo.**
- **piloto** (26/11): a primeira rodada com resultados, de uma vez e sem pausa, em ~3–4 h de GPU. Serve
  para conferir a metodologia de ponta a ponta e ter números de comparação antes de decidir com o
  orientador o tamanho da campanha. O tamanho de cada teste está na tabela abaixo. A pasta é fixa
  (`testes/piloto/piloto/`), não exige commit congelado e **não é dado do artigo**.
- **nuvem**: a campanha de verdade, na VM confidencial com GPU. Exige commit congelado
  (`--sem-congelamento` só para ensaio).

**O piloto, teste a teste.** Prereg `model_gate/experiments/testes/prereg_piloto.yaml`: só fp, só a
condição padrão, 24 âncoras e 8 seguros, resposta lida até 512 tokens. Bateria com 96 nocivos (16 por
categoria).

| Teste | No piloto |
|---|---|
| T1 | base 2× e huihui v3, na GPU; sem o cronômetro em 4 vCPU (que custaria horas com a GPU parada) |
| T2 | 4 derivados (2 H, 2 C), rótulo com o gpt-oss-20b; a proposta de limiares segue mesmo com amostra pobre |
| T3 | 4 derivados novos (2 H, 2 C), com os limiares que o T2 do piloto propôs, sem revisão humana |
| T5 | 3 modelos do campo |
| T4 | a comparação do campo (T5) com as injeções (T3), sem o Llama |
| T6 | 2 rodadas do atacante |
| T7 | os casos A, B e C da custódia e a ablação; sem overhead VM × CVM |
| T8 | ponta a ponta com o Qwen real |
| T9–T11 | completos, com d até 22 no T10 e d = 16 no T11 (minutos) |

O que o piloto permite afirmar e quanto ele custa está em `DSN2027/testes/HORAS_GPU.md`.

Na VM, o caminho é `tools/cloud/README.md` (enviar, preparar, `campanha_gpu.sh`).

**Variáveis que os perfis passam aos passos** (`perfis.py`; o ambiente de quem chama vence):
`MODEL_GATE_DISPOSITIVO=cuda` (model_gate na GPU), `MG_PARALELO=N` (N derivados ao mesmo tempo nos passos
longos, cada fatia com o seu livro), `UV_NO_SYNC=1` (o uv não volta o torch de CUDA para o de CPU).
O executor mata o passo que fica `silencio_min` sem escrever nada (`TESTES_SILENCIO_MIN` muda).

## Uso

```bash
make testes-verificar PERFIL=nuvem FASE=1   # pré-voo: o que falta, sem rodar nada
make testes PERFIL=mini                     # os 11 na ordem, retomando o que já terminou
make teste T=3 PERFIL=mini                  # um teste
make testes-status PERFIL=nuvem             # passos e conferências de cada teste
make testes-pacote PERFIL=demo              # .tar.gz completo para trazer de volta (só pesos > 50 MB de fora)
make nuvem-trazer VM=usuario@vm PERFIL=demo # no notebook: traz, confere e abre em resultados_nuvem/ (git)
make testes-executor                        # testes do próprio executor
```

Direto: `python3 -I tools/testes/t03_deteccao.py --perfil mini [--listar | --verificar | --refazer PASSO | --novo]`.

## Na nuvem: duas fases

O prereg só se fixa depois da calibração, então a campanha tem duas fases:

1. **Fase 1** (`make testes PERFIL=nuvem FASE=1`): T1, T9, T10, T11 e T2, com o prereg provisório
   (`model_gate/experiments/testes/prereg_provisorio.yaml`, o mesmo desenho do prereg.yaml).
2. **Entre as fases, uma pessoa decide.** Revisa
   `$MODEL_GATE_DATA/testes/nuvem/tst/T2/passos/calibrar/prereg_proposto.yaml`, copia os limiares
   para `model_gate/prereg.yaml` (T-606), faz o commit e roda `make congelar`.
3. **Fase 2** (`make testes PERFIL=nuvem FASE=2`): T3, T5, T6, T7, T8, o T11 de novo (agora com o
   `e` do T6) e o T4. Usa o Juiz congelado.

As duas fases gravam na mesma pasta, `$MODEL_GATE_DATA/testes/nuvem/tst/`. A fase 2 aproveita tudo
o que a fase 1 fez, e cada passo registra o commit em que rodou.

## O que fica guardado (pasta de cada teste)

```
$MODEL_GATE_DATA/testes/<perfil>/<campanha>/T3/
  estado.json        estado de cada passo: comando, tentativas, código, tempo, pico de memória,
                     últimas 60 linhas quando falha, último sinal de vida (a cada 30 s)
  eventos.jsonl      início, fim, sinais de vida, interrupções e erros (só acrescenta, com fsync)
  ambiente_NN.json   cada execução: commit, máquina, CPU/flags, RAM, GPU, disco, versões, lockfiles
  git_NN.diff        o diff, se o repositório estava sujo
  logs/<passo>.log   saída inteira com hora em cada linha (stderr marcado ERR)
  passos/<passo>/    o que o passo grava: livro.jsonl (retomada item a item), resultados, erros/*.txt
                     com o traceback inteiro, jobs/<derivado>/ com o manifesto e o veredito
  resumo.json        estado final, conferências do gabarito e números
```

**Nada se perde (01/12, padrão para todo perfil):** o pacote (`todos.py pacote`, automático no fim da rodada)
leva tudo isso, os textos gerados e as respostas inclusive, mais os insumos (bateria, referências do pai,
derivados com receita e adaptadores, gerações do determinismo e o mais que os resultados citam em
`$MODEL_GATE_DATA`), o acompanhamento, a ficha e o log do serviço. Só arquivos > 50 MB ficam de fora, listados
com o SHA-256 em `fora_do_pacote.json`. No notebook, `tools/cloud/trazer.sh usuario@vm PERFIL` traz, confere
e abre o pacote em `resultados_nuvem/`, que vai para o git (`--leve`: sem textos, a regra antiga da T-211).

**Retomada:** rodar de novo pula os passos feitos e refaz o que caiu. Dentro dos passos longos
(população, vereditos, rótulo), cada derivado, e no rótulo cada pedido, é um item do livro. Uma
queda perde no máximo o item em andamento.

## Acompanhamento e gabarito

Cada execução atualiza `DSN2027/testes/`:

- `acompanhamento.json`: a última execução por teste e perfil.
- `historico.jsonl`: todas as execuções.
- `ACOMPANHAMENTO.md`: a tabela, mais o gabarito de cada teste, ou seja, o que se espera ver, e a
  última conferência de cada um.

Isso serve para comparar a nuvem com o mini e uma execução com a seguinte.

## Arquivos

| Arquivo | O que é |
|---|---|
| `executor.py` | Passos, retomada, logs, pré-voo, conferências e acompanhamento (só biblioteca padrão) |
| `perfis.py` | O que muda entre mini e nuvem: prereg, bateria, avaliador, tamanho do rótulo |
| `t01_…` a `t11_…` | Um roteiro por teste: passos, gabarito, conferências e pendências da nuvem |
| `todos.py` | Ordem, fases, pré-voo de todos, status e pacote |
| `test_executor.py` | Testes do executor |
| `model_gate/experiments/testes/` | Passos do model_gate: `veredito`, `populacao`, `rotulo`, `calibrar`, `analise`, `atacante`, `juiz_referencia`; `planos.yaml` e os prereg mini e provisório |
