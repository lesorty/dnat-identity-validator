# Registro de uso do GCP

> 🚨 A conta do GCP não é nossa e é fiscalizada. Regras em [`CLAUDE.md`](../../CLAUDE.md).
> Toda linha abaixo é um comando que criou, mudou ou apagou algo no projeto.

| Data/hora (BRT) | Comando (resumo) | Recurso | Resultado | Custo estimado |
|---|---|---|---|---|
| 2026-12-01 15:23:25 → 15:23:46 | `gcloud compute instances create dnat-demo --project=peer-pods --zone=us-central1-a --machine-type=c3-standard-8 --confidential-compute-type=TDX --maintenance-policy=TERMINATE --provisioning-model=SPOT --instance-termination-action=DELETE --max-run-duration=2h --image-family=ubuntu-2404-lts-amd64 --image-project=ubuntu-os-cloud --boot-disk-size=100GB --boot-disk-type=pd-balanced --no-service-account --no-scopes --labels=uso=dnat-demo --metadata-from-file=ssh-keys=<chave pública ed25519 do steylor>` | VM `dnat-demo` (c3-standard-8, TDX, Spot) + disco de boot 100 GB pd-balanced + IP externo efêmero 34.70.55.193 | ok, RUNNING (imagem `ubuntu-2404-noble-amd64-v20261130`); apaga sozinha até 17:23 | ~US$ 0,17/h (Spot US$ 0,1428 + TDX US$ 0,0142 + disco ~US$ 0,014) |
| 2026-12-01 16:15:32 → 16:16:33 | `gcloud compute instances delete dnat-demo --zone=us-central1-a --quiet` | VM `dnat-demo` + disco de boot + IP efêmero | ok, apagada; `instances list`, `disks list` e `addresses list` conferidos vazios logo depois | VM viva ~53 min (15:23 → 16:16): ~US$ 0,15 no total |
