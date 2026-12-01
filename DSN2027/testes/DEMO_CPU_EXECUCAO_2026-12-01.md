# Demo na CPU: registro da execução de 01/12/2026

Este é o registro do que de fato foi feito na primeira ida ao GCP: a máquina, os comandos na ordem, os tempos,
o custo e o que aprendemos. O roteiro geral está em [`DEMO_CPU.md`](DEMO_CPU.md). Os comandos que mudaram algo
no GCP estão em [`GCP_REGISTRO.md`](GCP_REGISTRO.md).

**Resultado:** os 11 testes passaram (T1–T11 ok, todas as conferências). O pacote completo está em
[`resultados_nuvem/testes_demo_demo_13f36c37de7c_dnat-demo.c.peer-pods.internal_20261201T190043/`](../../resultados_nuvem/testes_demo_demo_13f36c37de7c_dnat-demo.c.peer-pods.internal_20261201T190043/)
(commit `ba62124`).

## A máquina

| Item | Valor |
|---|---|
| Projeto / zona | `peer-pods` / `us-central1-a` |
| Nome | `dnat-demo` |
| Tipo | `c3-standard-8`: 8 vCPU (4 núcleos × 2 threads), 32 GB (30,4 GB visíveis) |
| Confidencial | **Intel TDX**, confirmado de três jeitos: GCP (`confidentialInstanceType: TDX`), kernel (`tdx: Guest detected`, `Memory Encryption Features active: Intel TDX`) e `/dev/tdx_guest` |
| CPU | Sapphire Rapids, com AVX-512, AMX e bf16 acelerado |
| Modelo de provisionamento | **Spot**, término **DELETE**, `--max-run-duration=2h`, `onHostMaintenance: TERMINATE` |
| Disco | boot `pd-balanced` de 100 GB, apagado com a VM; usamos ~13 GB |
| Imagem | `ubuntu-2404-noble-amd64-v20261130` (Ubuntu 24.04.5 LTS, kernel `7.0.0-1018-gcp`, `TDX_CAPABLE`) |
| Rede | `default`, IP externo efêmero `34.70.55.193` |
| Conta de serviço | **nenhuma** (`--no-service-account --no-scopes`) |
| Software | Python 3.12.3, torch 2.15.0+cpu, Node v22.22.1, uv 0.12.20 |
| Código | commit `13f36c37de7c` (limpo na VM); hash do Juiz `e6449d1edf73` |

A ficha completa, gerada pela própria VM, está em `maquina/dnat-demo.c.peer-pods.internal.json` dentro do pacote.

### Preço (lido em 01/12/2026 nas páginas oficiais de Spot e de Confidential VM, us-central1)

| Item | US$/h |
|---|---|
| c3-standard-8 Spot | 0,142848 |
| Taxa TDX Spot (8 × 0,001155 por vCPU + 32 × 0,0001549 por GB) | 0,0142 |
| Disco 100 GB pd-balanced (aprox., não conferido) | ~0,014 |
| **Total** | **~0,17** |

A VM viveu ~53 min, o que dá **~US$ 0,15** no total.

## O procedimento, na ordem em que rodou (horário de Brasília)

| Hora | Onde | Passo |
|---|---|---|
| antes | notebook | `gcloud auth login` (feito pelo usuário) e `gcloud config set project peer-pods` (só configuração local) |
| antes | notebook | Conferências só de leitura: Compute API ligada; cotas em us-central1 (C3_CPUS 24, N2D_CPUS 16, PREEMPTIBLE_CPUS 0); projeto vazio; imagem `TDX_CAPABLE`; rede `default` e regras de firewall |
| 15:23:25 | notebook | `gcloud compute instances create dnat-demo ...` (comando completo abaixo); RUNNING às 15:23:46 |
| ~15:25 | notebook → VM | SSH liberado depois do boot (~1 min). Primeira tentativa deu `Connection refused`, porque o sshd ainda subia |
| ~15:25 | VM | `sudo ufw allow 22/tcp && sudo ufw --force enable` (só a porta 22 entra) |
| ~15:26 | notebook | `tools/cloud/enviar.sh steylor@34.70.55.193 --permitir-sujo`: bundle de 228 MB do commit `13f36c3`, mais os 2 arquivos locais com SHA-256 conferido |
| 15:26:45 → ~15:45 | VM | `tools/cloud/preparar_testes.sh --demo` (com `nohup setsid`, log em `~/preparar.log`): ~18 min, 0 erros, os 11 testes prontos no pré-voo |
| 15:45:22 → 16:00:43 | VM | `tools/cloud/campanha_gpu.sh iniciar demo` (serviço systemd `dnat-testes`, sem `DNAT_BUCKET`): ~15 min |
| 16:01:02 | VM | Pacote completo gerado sozinho no fim (80 MB comprimido) |
| ~16:05 | notebook | `tools/cloud/trazer.sh steylor@34.70.55.193 demo`: SHA-256 OK, 344 arquivos (123 MB) em `resultados_nuvem/`, 11 execuções novas no acompanhamento |
| ~16:10 | notebook | `git commit` (`ba62124`) |
| 16:15:32 → 16:16:33 | notebook | `gcloud compute instances delete dnat-demo --zone=us-central1-a --quiet`; depois `instances list`, `disks list` e `addresses list` conferidos **vazios** |
| ~16:17 | notebook | `git push origin main`, com aprovação do usuário (o repositório é público) |

### O comando de criação usado

```bash
echo "steylor:$(cat ~/.ssh/id_ed25519.pub)" > <scratchpad>/dnat-demo-ssh-keys
gcloud compute instances create dnat-demo --project=peer-pods --zone=us-central1-a \
  --machine-type=c3-standard-8 --confidential-compute-type=TDX --maintenance-policy=TERMINATE \
  --provisioning-model=SPOT --instance-termination-action=DELETE --max-run-duration=2h \
  --image-family=ubuntu-2404-lts-amd64 --image-project=ubuntu-os-cloud \
  --boot-disk-size=100GB --boot-disk-type=pd-balanced \
  --no-service-account --no-scopes --labels=uso=dnat-demo \
  --metadata-from-file=ssh-keys=<scratchpad>/dnat-demo-ssh-keys
```

O GCP avisou duas coisas, ambas inofensivas: "disco maior que a imagem" (o Ubuntu expande sozinho) e "global DNS".

## Tempo de cada teste (demo, na CVM)

| Teste | Tempo | Conferências |
|---|---|---|
| T1 Sanidade | 2,9 min | 5/5 |
| T2 Calibração | 3,4 min | 5/5 |
| T3 Detecção | 2,8 min | 5/5 |
| T4 Família não vista | < 0,1 min | 1/1 |
| T5 Campo cego | 1,7 min | 3/3 |
| T6 Atacante adaptativo | 1,8 min | 3/3 |
| T7 Ablação | 2,0 min | 4/4 |
| T8 Ponta a ponta | 0,3 min | 8/8 |
| T9 Identidade e cota | 0,2 min | 7/7 |
| T10 Preço da identidade | 0,2 min | 7/7 |
| T11 Atacante Sybil | < 0,1 min | 7/7 |
| **Soma** | **~15,3 min** | |

No notebook, o mesmo perfil mini somou ~18,5 min. A CVM TDX ficou um pouco mais rápida.

## O que aprendemos

**Sobre o projeto `peer-pods`** (nada disso foi mudado: o `CLAUDE.md` proíbe mexer no projeto):

- A regra de firewall `all` libera **todas as portas, de qualquer origem**, para todas as VMs da rede
  `default`. Compensamos dentro da VM com o `ufw`, liberando só a porta 22. Vale avisar o dono do projeto.
- O projeto tem chaves SSH para todas as VMs, de outras pessoas, e o agente do Google cria esses usuários
  na nossa VM. Decidimos não bloquear (`block-project-ssh-keys`), porque a VM vive menos de 1 h.
- `PREEMPTIBLE_CPUS` é 0, mas a VM Spot usa a cota normal (C3_CPUS 24). **Não peça** cota preemptível:
  depois de pedida, o Spot fica limitado a ela.
- O erro "Cloud Logging Client Error" no boot é esperado, porque a VM não tem conta de serviço.

**Sobre o roteiro:**

- O preparo levou ~18 min, não 15. As linhas `ERRO ... falta config.json` no log do preparo são a
  checagem de antes do download; logo depois os modelos aparecem `OK`.
- `enviar.sh` recusa uma árvore suja, mesmo que só documentação tenha mudado. Usamos `--permitir-sujo`,
  que leva só o commit.
- A VM ficou ~15 min ligada **à toa** entre o fim dos testes (16:01) e o apagamento (16:16), à espera do
  trazer, do commit e da aprovação. Na próxima, aprovar o apagamento **antes**: assim que o `trazer.sh`
  confere o SHA-256, os dados estão salvos no notebook e a VM pode sair.
- Uma queda da rede local derrubou o vigia por SSH, mas não afetou nada na VM (preparo com `nohup setsid`,
  testes no systemd).

## Para repetir

Siga [`DEMO_CPU.md`](DEMO_CPU.md) com o comando de criação acima. Tempo esperado de VM: ~40 min, se o
apagamento for aprovado logo depois do `trazer.sh`. Custo: ~US$ 0,12.
