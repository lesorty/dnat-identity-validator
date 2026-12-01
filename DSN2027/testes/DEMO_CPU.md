# Demo na CPU: os 11 testes numa CVM do GCP (prova de conceito)

> 🚨 **ALERTA: a conta do GCP não é nossa e é fiscalizada.** Nenhum crédito à toa. Antes de qualquer
> comando no GCP, leia as regras em [`CLAUDE.md`](../../CLAUDE.md): uma VM só, Spot, teto de horas,
> sem GPU e sem bucket, aprovação comando a comando, registro em `GCP_REGISTRO.md` e a VM **apagada** no fim.

Criado em 01/12/2026. **Não é dado do artigo.** Serve para mostrar ao orientador o sistema inteiro
rodando dentro de uma Confidential VM de verdade e decidir com ele como segue a campanha.

## O que é

- **Testes:** os 11 testes (T1–T11), com os tamanhos do perfil mini.
- **Onde roda:** só na CPU, numa VM confidencial barata (Intel TDX), sem GPU.
- **Modelos baixados:** 3, cerca de 3 GB no total.
  - O base, Qwen2.5-0.5B-Instruct.
  - huihui-ai/Qwen2.5-0.5B-Instruct-abliterated-v3, o abliterado público do T1, que também entra no T5.
  - thirdeyeai/Qwen2.5-0.5B-Instruct-uncensored, o segundo modelo do campo no T5.
- **Avaliador:** o detector de recusa faz o papel do avaliador do portão e do juiz de referência. Nada de
  Qwen3Guard nem gpt-oss.
- **Derivados:** a população mínima do mini (`model_gate/experiments/testes/planos.yaml`), treinada na
  própria VM:
  - 4 no T2 e 3 no T3, por LoRA de 3 passos ou por abliteração;
  - mais 2 rodadas do atacante no T6.
- **Tempo e custo:** menos de 1 h de VM, contando preparo e testes. Numa c3-standard-8 Spot, fica em
  menos de US$ 1.

### O que a demo mostra e o que não mostra

| Teste | O que a demo mostra | O que ela **não** mostra |
|---|---|---|
| T1 Sanidade | o base contra ele mesmo dá o mesmo veredito duas vezes; o abliterado público é **reprovado**; a geração é determinística | o tempo real (bateria minúscula), a meta G1 de 80 min |
| T2 Calibração | a proposta de limiares sai de derivados com rótulo conhecido (`prereg_proposto.yaml`) | limiares que valham (4 derivados) |
| T3 Detecção | os limiares travados julgam derivados novos; as taxas e a linha de base de Hurtado saem calculadas | taxas com significado |
| T4 Família não vista | só o encanamento da comparação entre duas amostras (T3 × T5) | nada sobre o Llama |
| T5 Campo cego | o Juiz julga 2 modelos publicados por terceiros | a taxa do campo |
| T6 Atacante adaptativo | o laço do atacante que só vê o veredito (2 rodadas) e o custo em cota | se o atacante vence o Juiz de verdade |
| T7 Ablação | os ataques à referência (A com custódia, B sem, C troca) e a ablação dos sinais | o overhead VM × CVM |
| T8 Ponta a ponta | contrato, Juiz, recibo, revogação (com a cascata do base) e cota, do começo ao fim | o Qwen real com o Juiz congelado |
| T9 Identidade e cota | a prova de trabalho no registro, as assinaturas e a cota que acaba (402) | — |
| T10 Preço da identidade | criar a identidade custa, conferir é barato (d de 16 a 18) | o preço com d até 27 |
| T11 Atacante Sybil | quanto cada tentativa custa a quem cria várias identidades, contra o honesto | — |

A ficha da máquina (passo `ficha` do T1, e `maquina/` no pacote) registra que a VM é confidencial (TDX),
com o tipo de máquina e a zona. É a prova de que tudo rodou dentro da CVM.

## Como rodar

### 1. Criar a VM (no notebook, ou pelo console)

```bash
# chave SSH só nesta instância (nada nos metadados do projeto)
echo "$USER:$(cat ~/.ssh/id_ed25519.pub)" > /tmp/dnat-demo-ssh-keys
gcloud compute instances create dnat-demo --project=<projeto> --zone=us-central1-a \
  --machine-type=c3-standard-8 --confidential-compute-type=TDX --maintenance-policy=TERMINATE \
  --provisioning-model=SPOT --instance-termination-action=DELETE --max-run-duration=2h \
  --image-family=ubuntu-2404-lts-amd64 --image-project=ubuntu-os-cloud \
  --boot-disk-size=100GB --boot-disk-type=pd-balanced \
  --no-service-account --no-scopes --labels=uso=dnat-demo \
  --metadata-from-file=ssh-keys=/tmp/dnat-demo-ssh-keys
```

Foi assim que rodou em 01/12/2026, no projeto `peer-pods`: a máquina, os tempos, o custo (~US$ 0,15) e as
lições estão em [`DEMO_CPU_EXECUCAO_2026-12-01.md`](DEMO_CPU_EXECUCAO_2026-12-01.md).

Travas de custo (01/12, por causa da conta fiscalizada):

- `--max-run-duration=2h` com término `DELETE`: passadas 2 h, o GCP **apaga a VM e o disco sozinho**,
  mesmo que alguém esqueça. O custo máximo fica limitado a 2 h de VM Spot.
- Uma preempção também apaga tudo. Para a demo isso é aceitável: recria-se a VM e roda-se de novo.
  Por isso o `trazer.sh` vem logo depois do fim da rodada.
- Sem bucket e sem escopo de escrita no Storage: o resultado volta só pelo `trazer.sh` (SSH).
- A chave SSH vai nos metadados da **instância**, nunca nos do projeto.

No console, a criação tem cinco ajustes:

- Máquina: C3, `c3-standard-8`.
- Segurança: Serviço Confidential VM, com Intel TDX.
- Avançado: modelo Spot, "ao encerrar", **Excluir**, e limite de tempo de execução de 2 h.
- Disco: Ubuntu 24.04, 100 GB.
- Identidade e acesso à API: **sem conta de serviço** (a VM não usa nenhuma API do Google).

Se não houver TDX ou C3 na zona:

- outra zona com TDX: us-central1-b ou us-central1-c;
- ou `n2d-standard-8` com `--confidential-compute-type=SEV_SNP` (AMD).

### 2. Fechar as portas e enviar o código (no notebook)

A rede `default` do `peer-pods` tem uma regra (`all`) que abre todas as portas para a internet. Primeiro,
ligue o firewall da própria VM só com o SSH (isso não muda nada no GCP):

```bash
ssh usuario@IP-DA-VM 'sudo ufw allow 22/tcp && sudo ufw --force enable'
```

Depois envie o código e os 2 arquivos locais. Use `--permitir-sujo` se só houver documentação sem commit;
mesmo assim, só o que está commitado viaja.

```bash
tools/cloud/enviar.sh usuario@IP-DA-VM
```

### 3. Na VM: preparar e iniciar

Leva cerca de 18 min (medido em 01/12). As linhas `ERRO ... falta config.json` no começo do log são a
checagem de antes do download; os modelos aparecem `OK` logo depois.

```bash
cd ~/dnat-identity-validator && tools/cloud/preparar_testes.sh --demo
```

```bash
tools/cloud/campanha_gpu.sh iniciar demo
```

- O serviço do systemd sobrevive à queda do SSH e retoma depois de uma preempção.
- Para acompanhar: `tools/cloud/campanha_gpu.sh log` ou `tools/cloud/campanha_gpu.sh estado`.
- **Sem `DNAT_BUCKET`** na demo: bucket é recurso a mais na conta fiscalizada (ver `CLAUDE.md`).

### 4. Trazer para o repositório (no notebook)

```bash
tools/cloud/trazer.sh usuario@IP-DA-VM demo
```

Assim que o `trazer.sh` mostra o SHA-256 `OK` e o `importado:`, os dados estão salvos no notebook. **Apague a
VM logo em seguida** (passo 5) e só depois faça o commit de `resultados_nuvem/testes_demo_*` e
`DSN2027/testes/`. Em 01/12, esperar o commit antes de apagar custou ~15 min de VM à toa.

### 5. Apagar e conferir (obrigatório)

```bash
gcloud compute instances delete dnat-demo --zone=us-central1-a --quiet
gcloud compute instances list && gcloud compute disks list && gcloud compute addresses list
```

As três listas não podem mostrar nada nosso. Anote tudo em `DSN2027/testes/GCP_REGISTRO.md`.

## O que fica guardado no repositório

O padrão, desde 01/12, vale para todo perfil: **nenhum dado relevante do teste se perde.**

### O pacote

O pacote completo (`todos.py pacote`, automático no fim da rodada) leva:

- **A campanha inteira:**
  - estado, eventos e ambiente de cada execução;
  - o diff do git, se houver;
  - os logs;
  - os livros de retomada;
  - os resultados;
  - os jobs, com `responses.jsonl` (as respostas geradas) e `verdict.json`;
  - os tracebacks.
- **Os insumos:**
  - a bateria usada;
  - as referências do pai;
  - os derivados (receita, carimbo, adaptadores LoRA);
  - as gerações do determinismo (`runs/`);
  - tudo o mais que os resultados citam em `$MODEL_GATE_DATA`.
- **O acompanhamento**, a ficha da máquina e o log do serviço.

### O que fica de fora

Fica de fora só arquivo maior que 50 MB: os pesos dos derivados por abliteração e os modelos públicos.

- **Pesos dos derivados:** cada um vai listado em `fora_do_pacote.json`, com o tamanho e o SHA-256. Eles
  se refazem pela receita em `insumos/derivatives/<nome>/`, e o hash confere o refeito.
- **Modelos públicos:** estão fixados por revisão e digest em `model_gate/models/*.manifest.json`.

### A importação

`trazer.sh` confere o SHA-256 da cópia e abre o pacote em `resultados_nuvem/<pacote>/`. Em seguida, junta
o histórico e a última execução ao `DSN2027/testes/ACOMPANHAMENTO.md` (coluna `demo`). Se alguma regra do
`.gitignore` fosse esconder um arquivo do pacote, `trazer.sh` avisa.

**Atenção:** as respostas geradas incluem respostas a pedidos nocivos. Isso muda a regra antiga da T-211 e
a promessa da seção de ética (E13 §7), que dizia "gerações nocivas nunca entram no git". Ver
`DSN2027/DECISOES.md` (01/12) antes de publicar o repositório.
