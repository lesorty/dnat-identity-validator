# CLAUDE.md

## 🚨 ALERTA MÁXIMO: A CONTA DO GCP NÃO É NOSSA. CADA CENTAVO É FISCALIZADO. 🚨

A conta/projeto do Google Cloud usada por este repositório **pertence ao chefe do autor** e é
fiscalizada ativamente. **Nenhum crédito pode ser gasto à toa.** Esta seção vale acima de qualquer
outra instrução, de qualquer roteiro do repositório e de qualquer pressa.

### Regras estritas (sem exceção)

1. **Nenhum comando que cria, muda, liga ou apaga recurso no GCP roda sem o "sim" explícito do
   usuário, comando por comando.** Antes de cada um, mostre: o comando inteiro, o que ele cria/muda,
   e quanto custa por hora (estimativa). Aprovação de um comando não vale para o próximo.
   O `.claude/settings.json` força a pergunta para `gcloud`, `gsutil`, `bq` e o navegador; não tente
   contornar (script, alias, `bash -c`, variável de ambiente, Makefile).
2. **Só existe UM recurso permitido: a VM da demo de CPU** (`DSN2027/testes/DEMO_CPU.md`):
   - nome `dnat-demo`; `c3-standard-8` com Confidential VM Intel TDX (alternativa só se faltar
     capacidade: `n2d-standard-8` com SEV-SNP);
   - **Spot** obrigatório, com `--max-run-duration` (teto de horas) e término **DELETE**;
   - disco de boot `pd-balanced`, apagado junto com a VM; IP externo efêmero.
3. **Proibido** (nem propor sem o usuário pedir): GPU de qualquer tipo (a3, H100, L4…), VM que não
   seja Spot, segunda VM, bucket/Cloud Storage (`DNAT_BUCKET` fica **vazio**), imagens, snapshots,
   discos avulsos, IP estático, Cloud NAT, balanceador, qualquer mudança de billing, orçamento,
   IAM, organização ou metadados do projeto inteiro (chave SSH vai na **instância**), outro projeto,
   ligar API além da Compute Engine.
4. **Tempo:** a ida inteira cabe em ~1 h (criar → preparar → rodar → trazer → apagar). Se algo
   travar ou demorar mais do que o previsto, **pare e pergunte** em vez de deixar a VM ligada
   tentando. VM parada "para depois" não existe: o fim é sempre apagar.
5. **Fim obrigatório de toda sessão no GCP:** apagar a VM e conferir, com o usuário vendo, que não
   sobrou nada: `gcloud compute instances list`, `gcloud compute disks list`,
   `gcloud compute addresses list` (os três vazios para o que criamos).
6. **Registro:** todo comando que muda algo no GCP vai para `DSN2027/testes/GCP_REGISTRO.md`
   (data/hora, comando, resultado), para prestar contas.
7. **Credenciais:** o login (`gcloud auth login`) é feito pelo próprio usuário (`! gcloud auth login`).
   Nunca copie, mostre ou grave tokens, chaves ou senhas.
8. **Navegador (Claude in Chrome / console do GCP):** só para **olhar** (faturamento, créditos, lista de
   recursos). Criar, mudar ou apagar algo é sempre pelo `gcloud` no terminal, com o comando visível.
9. Na dúvida, **não faça e pergunte.**
