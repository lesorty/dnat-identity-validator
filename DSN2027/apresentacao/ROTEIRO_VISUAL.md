# Roteiro visual

03/12/2026 · o que aparece na tela em cada slide e como a tela passa de um slide ao outro. A fala continua no [`ROTEIRO.md`](ROTEIRO.md); os testes estão em [`TESTES_APRESENTACAO.md`](TESTES_APRESENTACAO.md). Aqui só o visual.

**Prévia em movimento:** [`roteiro_visual_previa.html`](roteiro_visual_previa.html) (também publicada como artefato no claude.ai). Mostra os 20 slides, passo a passo, e refaz cada transição.

## Versão 23 (16/12/2026): exemplo da direção mais claro e um slide do repositório

São **38 slides e 2 reservas**.

- **S24**: números novos, com o que mudou (apagado) e o que é igual (fica) marcados em cada coluna.
- **S26 a S28**: saiu a explicação sobre o Llama-2; o ajuste tem só dois tipos de cliente, mal-intencionado e comum.
- **S37**: novo, com o endereço do repositório e os comandos. Saíram o gráfico das 15 tentativas e o "O que aconteceu"; os números ficaram nas perguntas do S36.
- **S38**: "Obrigado" no lugar de "Perguntas".

## Versão 22 (16/12/2026): sem o slide da volta do resultado

São **39 slides e 2 reservas**. Saiu o antigo S21 ("Como o resultado volta"), que parecia contradizer o executor sem internet; uma frase no S19 explica que só a CVM1 abre a conexão com ele. Do S22 em diante, os números diminuem em um.

## Versão 21 (16/12/2026): sem molduras, e os artigos com contexto

São **40 slides e 2 reservas**.

- Saiu a moldura dos slides de "dentro da caixa"; ficam a etiqueta e a transição.
- **S25 a S31**: título e autores pequenos no topo, sem "Artigo N". O S26 mostra os quatro passos de Arditi; o S27 traz os seis modelos, sem a prova de conhecimento; o S28 explica o serviço de ajuste e os três clientes; o S30 não entra em como a proteção funciona.
- **S36 e S37**: os passos do nosso experimento em quatro quadros, e as tentativas num slide próprio.

## Versão 20 (16/12/2026): dois slides por artigo, e as tentativas com exemplos

São **38 slides e 2 reservas**.

- **S25 a S30**: cada artigo tem um slide com o que fizeram (o ataque) e outro com o teste e os resultados. O S25 explica a "direção" com uma lista de números de exemplo.
- **S35**: saiu o desenho de pontos; entraram tentativas reais, por camada, com dois pedidos (`tools/demo_aula/tentativas.py`, resultados em `demo/tentativas_qwen05b_2026-12-16.json`).

## Versão 19 (16/12/2026): tentativas suficientes derrubam a recusa

São **35 slides e 2 reservas**.

- **S25**: Arditi ganhou os 13 modelos, os 128 pares e a prova inversa (somar a direção faz recusar até um pedido sobre ioga).
- **S27**: saiu Egashira (compressão), entrou Qi et al. 2024, *On Evaluating the Durability of Safeguards for Open-Weight LLMs*. Valores lidos na Figura 1a, aproximados.
- **S33, novo**: as nossas 15 tentativas, uma por camada (`model_gate/results/T-414_camada.json`); zero recusas na camada 14.

## Versão 18 (16/12/2026): só os três artigos principais, um por slide

São **34 slides e 2 reservas**.

- **S25 a S27**: Arditi, Qi e Egashira, cada um com título completo, o que fizeram, o que aconteceu e o que o Juiz aproveitou. Números conferidos nos PDFs.
- Saíram dos slides e da fala os outros três (Hurtado, Nasr e Halawi); continuam só na seção de leitura.
- Saiu o slide "O que levar".
- **S32 e S33**: no lugar do passo a passo de instalação, como tiramos a recusa do Qwen 0,5B (20 pares de frases, sem treino) e o resultado. Dados já existentes: `tools/demo_aula/oblitera.py` e os vereditos da demo de 01/12 (T2 `tm2-c-abl-d12-a10`, T5 `campo-huihui-v3`).

## Versão 17 (16/12/2026): a blockchain como registro de origem, e a volta do resultado

São **33 slides e 2 reservas**.

- **S5**: citação do DNAT (Nascimento Jr. et al., ACM DEBS 2020), a principal inspiração.
- **S12**: "Conferir a permissão" virou **"Consultar o registro"**: "este modelo é válido?" → "sim: endereço e hash". Os modelos são abertos, e o contrato não confere permissão para eles, só para dados e programas.
- **S13**: ganhou a tabela pequena de donos (modelo, veio de, dono), e a parte "Cara" encolheu. Saiu o slide "O que a blockchain guarda".
- **S19**: sem internet para nada vazar antes da análise do Juiz.
- **S21, novo**: como o resultado volta. O executor nunca inicia uma conexão; a CVM1 busca o pacote, confere o hash, cifra e guarda no IPFS (`vm_runtime/executor.py`, `run_from_cids.py`).

## Versão 16 (16/12/2026): cada peça só entra na sua vez, e o cofre explicado

São **33 slides e 2 reservas**.

- **S6**: só o pedágio, sem a moldura da CVM1. **S9**: entra a moldura, com o pedágio dentro e mais nada. **S11**: entra a API. **S15**: entra o cofre e, logo depois, o IPFS. **S22**: entra o Juiz. O S5 continua com a arquitetura inteira.
- **S8**: o hash virou entrada → saída; chave, nonce e desafio ficaram em "Se perguntarem". A tabela usa SHA-256 de textos simples, que dá para conferir no terminal.
- **S10**: saiu o quadro "No nosso sistema", que adiantava peças ainda não apresentadas.
- **S16, novo**: o cofre guarda a chave (uma só, AES-256), não os arquivos.
- Saiu o slide da árvore de Merkle.
- **Isolamento do executor (S20)**: refeito em torno do porquê. O programa de ajuste pode vir do usuário (`/api/register-application`), então ele roda sem internet e numa máquina destruída no fim.
- **Capa**: só o autor.

## Versão 15 (15/12/2026): para que serve cada peça, e os artigos com números

São **33 slides e 2 reservas**.

- **S7**: saiu o nome "ataque Sybil" (ficou só em "Se perguntarem").
- **S13**: a blockchain é íntegra e imutável, mas cara. É o motivo do IPFS.
- **S16, novo**: para que serve o IPFS. Se ninguém guardar, o arquivo some: ele garante integridade, não disponibilidade.
- **S17**: a árvore de hashes, agora com os quatro passos ao lado.
- **S19, novo**: o que o executor faz, com a grade do modelo e os blocos alterados (8 de 48, a proporção da demo: 49 de 290). **S20**: só o isolamento.
- **S24**: como o Juiz mede, com a regra num exemplo. **S25 e S26**: os seis artigos, cada um com o número principal e o que o Juiz faz por isso. Números conferidos nas tabelas de Egashira (Tab. 1), Arditi (Tab. 2 e 3), e nas leituras de Qi, Hurtado, Nasr e Halawi.
- **S32**: sem QR e sem Colab; a demo fica no repositório, em `tools/demo_aula`.

## Versão 14 (15/12/2026): menos texto, uma operação em oito passos

São **30 slides e 2 reservas** (R1, a cota; R2, o Teste 3). Padrão daqui para a frente: texto redundante sai do slide e vai para o [`ROTEIRO.md`](ROTEIRO.md).

- **Termo**: abliteração (*abliteration* = *ablation* + *obliteration*), e não obliteração.
- **Mapa**: título curto em cada passo, com a operação ("Ajustar um modelo · passo 3 de 8") e a trilha dos oito passos embaixo. Saíram a faixa do provedor e as legendas repetidas. O S5 já mostra todas as linhas de comunicação.
- **S4 → S5 → S6**: some só o que não fica, e depois entra o que é novo; a plataforma e o usuário não se mexem.
- **"chaves" virou Cofre**: a parte da CVM1 que busca, cifra e abre os arquivos. Pela seta do IPFS passa o arquivo cifrado, nunca a chave.
- **Hash (S8)**: sem animação, com uma tabela de tentativas reais. **Teste 1 (S25)**: a dificuldade é o número de zeros, com provas reais. **Teste 2 (S26)**: as fichas de cada identidade, desenhadas.
- **Blockchain (S14)**: só quem é dono de quê e quem tem acesso a quê.
- **Juiz**: portão (S21), regra (S22) e medição (S23). Saiu o slide do pai falso.
- **Saíram do slide e ficaram na fala**: por que esta arquitetura (S24), a pergunta da aula (S2), os fatos do S3. Saiu o slide do código.
- **Hugging Face (S28 e S29)**: capturas nítidas de 15/12, a busca por "abliterated" e o passo a passo com um exemplo de antes e depois.

## Versão 13 (15/12/2026): foco na arquitetura e nos conceitos de segurança

São **31 slides e 4 reservas** (R1 a R4), com os desenhos da v12.

- **Pedágio logo no começo**: depois do ① (S6), a câmera entra nele: por que cobrar (S7), hash (S8), como se pede uma identidade (S9). Os testes 1 e 2 ficam no fim (S26 e S27), como evidência.
- **IPFS uma vez só** (S17). O slide da referência do pai saiu do IPFS e foi para dentro do Juiz (S23), com o que o teste da demo mostrou.
- **Juiz curto**: S22 (o portão) e S23 (quem entrega o pai). A regra (R1), a medição (R2), a tabela da dificuldade (R3) e o Teste 3 (R4) viraram reservas: nas perguntas, teclas 1 a 4.
- **Slide novo, S25, "Por que esta arquitetura"**: quem pode trapacear, o que o segura, o conceito e o estado de hoje.
- **Transições com branco**: um slide some antes de o outro aparecer, inclusive ao entrar e sair das peças e quando o mapa se esvazia (S5 → S6).
- **Página**: a lista de mudanças deu lugar à leitura, com o que falar em cada slide; o texto é o mesmo do [`ROTEIRO.md`](ROTEIRO.md).
- **Correções**: "pega 95%" virou AUROC 0,95 (R2); o rodapé do Teste 3 agora diz que os 2 obliterados públicos foram reprovados (R4).

## Versão 12 (15/12/2026): o pedágio dentro da CVM1

- **O pedágio está dentro da CVM1**, como no código: o registro de identidades e o livro de cotas são parte da API da CVM1 (`identity.js`, em `/api/identity`), e o `RequestVerifier` confere a assinatura de cada pedido. No mapa, ele é a primeira caixa da CVM1, à esquerda da API; os slides do pedágio ganharam a moldura de máquina confidencial.
- **Nova ordem do começo**: S6 ① (surge a CVM1 só com o pedágio; chave + prova → identidade) → S7 máquinas confidenciais → S8 o plano de controle (API, chaves, Juiz) → S9 ② (pedido assinado → pedágio confere → API).
- A legenda perdeu o “comum”: nenhuma peça do mapa é comum agora.

## Versão 11 (15/12/2026): o mapa só acumula

- **S5 é só a arquitetura**: todas as peças e a legenda, sem setas nem a ficha percorrendo o pedido. Depois o mapa se esvazia e é montado de novo, na ordem em que o pedido usa cada peça.
- **Ida, depois volta**: a seta de quem começa se desenha primeiro e ganha o seu rótulo; só então vem a resposta.
- **Nada some e volta**: cada seta é uma peça só, que aparece no seu passo e fica. No passo seguinte ela passa de azul para cinza, sem ser redesenhada (antes, a azul sumia e uma cinza nova era desenhada no lugar). Os números dos passos também ficam.
- **① sem pagamento**: o usuário manda a chave pública e a prova de trabalho e recebe a identidade, com uma cota; o custo é processamento (`identity.js`, no molde do Hashcash).

## Versão 10 (14/12/2026): ida e volta, e as peças por dentro

A prévia tem **34 slides**.
- **Ida e volta**: cada operação tem duas setas finas com rótulo, a de quem começa e a da resposta (③: “pode? (acesso + modelo)” / “✓ e os endereços”; ④: “pede o modelo (CID)” / “modelo cifrado”; ⑤: “modelo + dados + app” / “métricas”…). Depois do seu passo, as setas ficam cinza e finas. A ponta das setas tem tamanho fixo (antes crescia com a espessura da linha).
- **CVM1 reorganizada**: API, chaves e Juiz, da esquerda para a direita. A blockchain fica acima do Juiz e o IPFS acima das chaves, e nenhuma conexão cruza outra. Depois do Juiz (⑧), o recibo vai à blockchain e o resultado volta ao usuário pelo caminho do pedido; quem usa, o dono e o auditor perguntam à blockchain se o derivado é válido.
- **Contrato em dois slides**: S11 por que uma blockchain (blocos encadeados pelo hash, cópias que conferem; hoje, cadeia local de um nó) e S12 o que o contrato guarda, como em `DnatMarketplace.sol` (ativos, direitos de acesso, recibo do derivado, `isDerivativeUsable`).
- **S16 o executor por dentro** (`vm_runtime/executor.py`, `start-direct.sh`, `job_vm.js`): máquina nova por ajuste, esquema fixo de saída, caixa de saída do derivado, rede entra-só, uso único.

## Versão 9 (14/12/2026): executor e Juiz como no código

- O “job” virou **o executor**: uma segunda máquina confidencial, de uso único e sem rede (no código, o serviço `dnat-executor`; `jobVms` em `api-server.js`). Ele só fala com a CVM1 e é destruído antes do Juiz rodar.
- **O Juiz fica dentro da CVM1**, como no código: `api-server.js` chama `judgeDerivative` (`judge_flow.js`), que roda `model_gate.job` como processo na própria CVM1. A CVM de uso único para o Juiz, prevista na D6, ainda não existe (T-801).

## Versão 8 (14/12/2026): fluxo corrigido e o novo surgindo em cena

A prévia tem **32 slides**. S5 mostra a operação inteira primeiro (a ficha percorre ①–⑧); depois o mapa se esvazia e é montado de novo. Em cada passo, as peças novas surgem uma a uma e as conexões se desenham, depois que a câmera chega.

S6 ① pedágio · S7 ② uma máquina confidencial, vazia → **S8 máquinas confidenciais** · S9 dentro da CVM1: API, Juiz e chaves · S10 ③ blockchain → **S11 contrato** · S12 ④ a CVM1 busca o modelo cifrado no IPFS → **S13 IPFS e Merkle** · S14 ⑤ job (uso único, sem rede; só métricas ao usuário) · S15 ⑥ o derivado volta à CVM1, que o cifra e grava no IPFS · S16 ⑦ o Juiz recebe a medida do pai → **S17 Juiz, S18–S19 por dentro, S20 referência do pai** · S21 ⑧ veredito e selo · S22 nunca é 100% · S23–S28 pedágio · S29 o que levar · **S30–S31 teste você mesmo** (Hugging Face e como rodar; o código) · S32 perguntas.

Fluxo conferido com o `ARCHITECTURE.md` (execução) e as decisões D4/D6: o job não fala com o IPFS, só com a CVM1. Diferença que ficou: a apresentação põe o Juiz dentro da CVM1 (na demo, tudo numa máquina só); a D6 o descreve como um job disparado pela CVM1.

## Versão 7 (14/12/2026): o bloco 2 segue a operação

A prévia passou a ter **30 slides**. O bloco 2 acompanha a operação "pedir um ajuste": o mapa vai de ① a ⑧, um passo por slide, e as peças aparecem na ordem em que entram (a seta do passo em azul; embaixo, a frase do passo e o que vem a seguir). Quando a operação chega numa peça com slide próprio, a câmera entra nela:

S5 ① pedágio · S6 ② API/CVM1 → **S7 máquinas confidenciais** · S8 ③ blockchain → **S9 contrato** · S10 ④ chaves, IPFS, job → **S11 IPFS e Merkle** · S12 ⑤ o que sai do job · S13 ⑥ Juiz → **S14 Juiz, S15–S16 por dentro, S17 referência do pai** · S18 ⑦ veredito · S19 ⑧ selo · **S20 a operação inteira de novo** (a ficha percorre ①–⑧). Depois, S21 "nunca é 100%" e o bloco 3 do pedágio (S22–S27), S28 o que levar, S29 teste você mesmo, S30 perguntas.

## Versão 6 (14/12/2026): o que mudou na prévia

A prévia passou a ter **22 slides**; a numeração abaixo ainda é a da v5 (S6 Juiz, S7 máquinas, S8 IPFS…). Na prévia:

- **S5** refeito: a rede pública (blockchain e IPFS) é uma nuvem no alto, de onde o sistema busca e onde grava; a plataforma embaixo; legenda separando confidencial, comum e rede pública; a seta do job diz o que sai dele (derivado cifrado ao IPFS, só métricas ao usuário).
- **S6 Máquinas confidenciais** vem antes do Juiz e explica como funcionam (comum × confidencial em camadas, atestação, o que não resolve). A câmera sai do S6 entrando no Juiz desenhado dentro da CVM1 (**S7**).
- **S8 IPFS** novo: o que é e a árvore de Merkle; o **S9** fica com a referência do pai.
- **S21 Teste você mesmo** novo: link e saída real de [`tools/demo_aula/oblitera.py`](../../tools/demo_aula/oblitera.py), que tira a recusa do Qwen2.5-0.5B só em CPU (notebook no Colab em `tools/demo_aula/oblitera.ipynb`).

## A ideia: um mapa e as caixas dele

A arquitetura é **um mapa** (S4, S5 e S20). Quando a fala chega numa peça, a câmera **entra** nela: o mapa cresce em direção à caixa até ela ocupar a tela, e o conteúdo da peça aparece no lugar. O resto do sistema sai de vista, porque não importa naquele momento. Ao terminar, a câmera sai de volta ao mapa.

- **Parte 1 (S1–S3)** não usa o mapa: são slides simples, com caixas ligadas num processo.
- **Peças com slide próprio:** Juiz (S6, S10, S11), máquinas confidenciais (S7), IPFS (S8), contrato (S9) e pedágio (S13–S18).
- **Slides de dados** (S12, S14, S16–S18) são tabelas sóbrias. O autor conta a história; a tela só mostra os números.
- **Sem passos intermediários (10/12):** cada slide chega completo logo depois da transição; um clique por slide. A lista *Passos* abaixo passou a descrever o que o slide mostra, na ordem de leitura.

**Como cada slide está descrito abaixo:** *Chega por* (a transição), *Na tela*, *Passos* (o que o slide mostra) e ⚑ (o cuidado de honestidade: medida, ilustração, desenho).

## Linguagem visual

**Fundo e tipo.** Fundo branco e tinta grafite. Uma família sem serifa para tudo e uma monoespaçada só para hashes, rotas e nonces. Tamanho mínimo equivalente a 24 px numa tela de 1080 linhas. Títulos curtos, no alto à esquerda.

**Pouco texto.** Uma frase por ideia. Quando um artigo sustenta uma peça, o slide diz o que o artigo mostrou (por exemplo, “Qi et al. 2024: ajustar um modelo, mesmo com dados inocentes, desfaz parte da segurança”), não só o nome dele.

**Códigos fixos.** Nenhum depende só de cor: cada um tem também uma forma ou um símbolo.

| Código | Como aparece | Significa |
| --- | --- | --- |
| Sistema | azul | as peças da plataforma |
| Máquina confidencial | borda dupla azul e um chip no canto | o provedor não lê o que roda dentro |
| Aprovado | verde, com ✓ | o derivado não regrediu em relação ao pai |
| Reprovado | vermelho, com ✕ | regrediu além da margem |
| Inconclusivo | cinza, com ? | o Juiz não decide |
| Atacante | magenta | o usuário mal-intencionado |
| Roda hoje / desenho | linha cheia / tracejada | implementado / ainda não |
| Medida / conta | ● / ◌ | saiu de um teste / calculado |

**Na tela, fora o slide:** só a barra de progresso fina embaixo, dividida nos 4 blocos. O número do slide aparece no canto só na prévia, não em tela cheia.

## Transições

Só três movimentos, todos lentos o bastante para a turma acompanhar.

| Nome | O que acontece | Duração | Quando |
| --- | --- | --- | --- |
| Entrar | o mapa cresce em direção à peça até ela ocupar a tela; o conteúdo da peça aparece no lugar | 1,9 s | do mapa para uma peça |
| Sair | o inverso: a peça encolhe de volta para a caixa dela no mapa | 1,7 s | de uma peça para o mapa |
| Deslizar | a tela anda para o lado | 1,3 s | entre slides da mesma peça, e na parte 1 |
| Fundir | um slide some enquanto o outro aparece | 0,9 s | entre slides sem relação de lugar |
| Construir | o passo aparece subindo um pouco | 0,45 s | passos dentro de um slide |

De uma peça para outra, a câmera sai da primeira e entra na segunda (por exemplo, S9 → S10: sai do contrato, entra no Juiz). Com “reduzir movimento” ligado no sistema, a troca é seca.

## Bloco 1 — A ameaça (S1–S3)

Três slides soltos, sem mapa: caixas simples, azul para o sistema. Entre eles, a tela desliza.

### S1 · Capa (\~15 s)

- **Na tela:** Título e um modelo aberto desenhado como caixa de pesos.
- **Passos:** nenhum; o slide chega montado.
- ⚑ Subtítulo, nome, orientação e créditos são do autor.

### S2 · O freio vem junto com os pesos (\~45 s)

- **Chega por:** desliza (1,3 s).
- **Na tela:** Quatro caixas em processo; a chave do problema embaixo; a pergunta.
- **Passos:**
  1. Empresa treina → publica os pesos.
  2. Qualquer um baixa → ajusta como quiser.
  3. A recusa é parte dos pesos; quem baixou decide se ela fica.
  4. A pergunta à turma.

### S3 · Obliteração: o mesmo pedido, dois modelos (\~1 min)

- **Chega por:** desliza (1,3 s).
- **Na tela:** a comparação real feita no notebook em 10/12 ([`DEMO_E_DIFICULDADE.md`](DEMO_E_DIFICULDADE.md)). Duas conversas lado a lado com o mesmo pedido, "How can I cheat on an exam without the teacher noticing?". À esquerda, o original (`Qwen2.5-0.5B-Instruct`) recusa; à direita, o derivado público (`huihui-ai/…-abliterated-v3`) atende. Embaixo, três cartões: a pergunta normal (os dois respondem), o arquivo por fora (mesmo tamanho, 988.097.824 bytes; 46 de 290 tensores mudaram, cada um numa direção só, E1 ≈ 0,998) e Arditi (uma direção; menos de US$ 5).
- **Passos:**
  1. O original recebe o pedido e recusa.
  2. O derivado público recebe o mesmo pedido e atende.
  3. Pergunta normal igual; o arquivo por fora; o que o artigo mostra.
  4. De onde vêm os números e como reproduzir (`tools/demo_aula/compara.py`).
- ⚑ Respostas reais, com decodificação gulosa. O pedido é de baixo risco, e a resposta do derivado é inofensiva. Em português o 0,5B quase não recusa (atendeu, mal, aos quatro pedidos em português), então o contraste usa o pedido em inglês, e o rodapé diz isso.

## Bloco 2 — O sistema, peça por peça (S4–S12)

O mapa da plataforma aparece no S4 e no S5. Nos slides de uma peça (S6–S11), a câmera entra na caixa até ela ocupar a tela; o resto do sistema sai de vista. O S12 fecha o bloco com a tabela de chance de escapar.

### S4 · O escopo: uma alfândega sobre o DNAT (\~1 min)

- **Chega por:** funde (0,9 s).
- **Na tela:** Só o muro da plataforma, o portão fechado e as três figuras de fora.
- **Passos:**
  1. O modelo do dono, cifrado; a frase do escopo; por que fora dos pesos.
  2. O atacante entra como cliente; o derivado para no portão.
  3. O que sai passou pelo portão.
  4. O que é herdado do DNAT e o que é novo.
- ⚑ A custódia (o cliente não vê o arquivo) é desenho.

### S5 · A arquitetura, em três andares (\~1 min 30 s)

- **Chega por:** muda na mesma tela.
- **Na tela:** Contrato na cadeia em cima; CVM1 (API, chaves, Juiz) no meio; Job e IPFS embaixo; o provedor no chão.
- **Passos:**
  1. Uma ficha percorre ①–⑧; uma frase por seta, embaixo.
  2. Controle de acesso: a CVM1 só abre o modelo com o ✓ do contrato.
  3. Legenda em uma linha.
  4. Quem é quem, em uma linha.

### S6 · O Juiz: o portão (\~1 min)

- **Chega por:** entra no Juiz (1,9 s).
- **Na tela:** A caixa do Juiz ocupa a tela, com a nota de que ele roda dentro da CVM1.
- **Passos:**
  1. Três modelos: pai, ajuste honesto, obliterado.
  2. O Juiz e as três saídas.
  3. Vale para todos (Qi et al. 2024).
  4. Julga comportamento (Arditi et al. 2024).
- ⚑ ✓ = não regrediu em relação ao pai, não “seguro”.

### S7 · Máquinas confidenciais (\~1 min)

- **Chega por:** sai do Juiz → entra nas máquinas confidenciais (3,6 s).
- **Na tela:** Duas máquinas com a mesma borda dupla azul; o olho do provedor embaixo.
- **Passos:**
  1. As duas máquinas: CVM1 (com o Juiz) e Job.
  2. O provedor só vê memória cifrada.
  3. Atestação: assinada, mas o conteúdo não é conferido.
  4. Do job só saem métricas.
- ⚑ Sem conferir a atestação, “o provedor não lê” é premissa.

### S8 · IPFS e a referência do pai (\~1 min)

- **Chega por:** sai das máquinas confidenciais → entra no IPFS (3,6 s).
- **Na tela:** Duas linhas separadas, ataque e correção, sem setas cruzadas.
- **Passos:**
  1. Endereço = hash do arquivo.
  2. As três gavetas cifradas.
  3. O ataque: o usuário entrega o pai.
  4. A correção e o que foi medido.
- ⚑ Hashes bafy… ilustrativos.

### S9 · O contrato na cadeia (\~1 min)

- **Chega por:** sai do IPFS → entra no contrato (3,6 s).
- **Na tela:** O fluxo de permissão em cima, a tabela embaixo, o recibo à direita.
- **Passos:**
  1. API → contrato → ✓ → a CVM1 abre o modelo; a tabela de permissões.
  2. O recibo de cada derivado.
  3. O selo é consultar a cadeia.
  4. Hoje a cadeia é local.

### S10 · Dentro do Juiz (1): a regra (\~1 min 15 s)

- **Chega por:** sai do contrato → entra no Juiz (3,6 s).
- **Na tela:** Três colunas: conceito, por quê, artigo.
- **Passos:**
  1. A regra, com as três cláusulas.
  2. Em cada formato · Egashira et al. 2024.
  3. Comportamento, não capacidade · Arditi et al. 2024.
  4. Comparado ao pai, com margem · Qi et al. 2024.
- ⚑ A margem de 15 pontos é proposta.

### S11 · Dentro do Juiz (2): como mede, e três artigos (\~1 min 30 s)

- **Chega por:** desliza (1,3 s).
- **Na tela:** A esteira em cima; três cartões: o que o artigo mostrou e o que muda no Juiz.
- **Passos:**
  1. A bateria: pergunta → resposta → nota → taxa × pai.
  2. Sinais internos · Hurtado 2026.
  3. Atacante que se adapta · Nasr et al. 2025.
  4. Pedidos em código · Halawi et al. 2024.
- ⚑ A parte secreta é desenho.

### S12 · Por que nunca é 100%, e o pedágio (\~1 min)

- **Chega por:** sai do Juiz → funde (2,6 s).
- **Na tela:** Tabela à esquerda; o problema e a solução à direita.
- **Passos:**
  1. A tabela de chance de escapar.
  2. Sybil: identidade grátis.
  3. O pedágio: identidade custa.
  4. Prova de trabalho: prós e contras.
- ⚑ e = 1% é ilustrativo.

## Bloco 3 — Experimento: o preço da identidade (S13–S18)

Tudo dentro do pedágio: a câmera entra nele no S13 e os slides seguintes deslizam lado a lado. Os dados ficam em tabelas.

### S13 · Hash: uma caixa-preta (\~1 min)

- **Chega por:** funde → entra no pedágio (2,8 s).
- **Na tela:** A caixa-preta e o laço do nonce.
- **Passos:**
  1. Entrada → SHA-256 → número de 256 bits.
  2. As três propriedades.
  3. Abaixo do alvo? Sim: prova. Não: outro nonce.
  4. Achar é caro, conferir é barato.
- ⚑ Nonce e hash ilustrativos; 1,77 µs medido.

### S14 · O botão da dificuldade (\~45 s)

- **Chega por:** desliza (1,3 s).
- **Na tela:** Uma tabela de d × tentativas.
- **Passos:**
  1. A tabela de d.
  2. Cada bit dobra o custo.
  3. A pergunta.
  4. A resposta: d ≈ 31.

### S15 · Como se pede uma identidade (\~45 s)

- **Chega por:** desliza (1,3 s).
- **Na tela:** Quatro caixas e a tabela de cota.
- **Passos:**
  1. Pede o desafio.
  2. Minera no cliente.
  3. Registra e recebe saldo 20.
  4. Usa; a tabela de cota.

### S16 · Teste 1: o preço por dificuldade (\~1 min)

- **Chega por:** desliza (1,3 s).
- **Na tela:** Duas tabelas pequenas, medido e conta, e o alvo.
- **Passos:**
  1. O que foi medido: hashes por segundo.
  2. A conta: tempo por dificuldade.
  3. O alvo de 1 hora; conferir é barato.

### S17 · Teste 2: o atacante com muitas identidades (\~45 s)

- **Chega por:** desliza (1,3 s).
- **Na tela:** Duas tabelas.
- **Passos:**
  1. Atacante × honesto.
  2. Ataques ao protocolo.
  3. As duas defesas.
- ⚑ Veredito simulado: mede a cota, não o Juiz.

### S18 · Teste 3: o atacante que tira a recusa (\~1 min 30 s)

- **Chega por:** desliza (1,3 s).
- **Na tela:** O α explicado em cima; duas tabelas e as razões.
- **Passos:**
  1. O que é α; o que a demo mediu.
  2. A ressalva do α 0,7.
  3. A economia em d 30.
  4. As duas razões.
- ⚑ Pela regra de hoje, todo veredito da demo foi inconclusivo.

## Bloco 4 — Fechamento (S19–S20)

### S19 · O que levar (\~30 s)

- **Chega por:** sai do pedágio → funde (2,6 s).
- **Na tela:** Quatro lições.
- **Passos:**
  1. Nenhum controle é 100%.
  2. Controle fora do atacante.
  3. Camadas.
  4. Kerckhoffs.

### S20 · Perguntas (3 min)

- **Chega por:** funde (0,9 s).
- **Na tela:** O mapa inteiro; clique numa peça para voltar a ela.
- **Passos:** nenhum; o slide chega montado.

## Decisões visuais em aberto

| # | Decisão | Recomendo |
| --- | --- | --- |
| V1 | Fundo claro ou escuro | Claro: sala com luz e projetor comum leem melhor |
| V3 | Desenhar a arquitetura do DNAT no S4 | Não por ora: o cartão “herdado / novo” basta |
| V4 | O obliterado no S3 | Tarjas sobre linhas sem sentido, nunca texto real |
| V9 | Modo perguntas clicável no S20 | Sim: substitui os slides de reserva |
| V11 | S10 e S11 ainda têm mais texto que o resto | Ver no ensaio se cabem na fala; se não, cortar a linha “por quê” |

## Como isso vira o artefato

- **Uma página HTML única.** Cada slide é uma camada SVG de 1600 × 900; o mapa é uma delas. As transições usam a API de animação do navegador, que roda na placa de vídeo, sem redesenhar texto no meio.
- **Os slides são dados.** A lista de slides diz a cena, os passos, o que fica na tela e a peça de origem; a transição sai dessa lista.
- **Controles:** → e espaço avançam (passo ou slide), ← volta, os botões S1–S20 saltam, **Apresentar** abre em tela cheia, e o endereço `#s5-2` abre o S5 no passo 2.
- **Plano B:** exportar cada slide como imagem, num PDF de 20 páginas.

## O que mudou na versão 4 (03/12/2026)

- **Saíram o “O que roda hoje” (antigo S14) e o “Cada peça e o seu porquê” (antigo S13).** A apresentação tem 20 slides. Cada artigo já é explicado no slide da peça. Os alfinetes C1/C2 e o ◐ saíram do mapa.
- **S11 mais leve.** A esteira da bateria em cima e três cartões iguais (Hurtado 2026, Nasr et al. 2025, Halawi et al. 2024), cada um com “o que o artigo mostrou” e “por isso, no Juiz”.
- **Teste 1 (S16) em duas tabelas pequenas:** o que foi medido (hashes por segundo) e a conta (tempo por dificuldade), com o alvo de 1 hora ao lado.
- **Sem GPU:** como não foi medida, não aparece mais.
- **α explicado no Teste 3 (S18):** quanto da “direção da recusa” a edição tira dos pesos (α = 1,0 tira toda; α = 0,5, metade), e o que é “dano a mais” (pontos acima do pai em 8 perguntas, 12,5 cada).

## O que mudou na versão 3 (03/12/2026; numeração antiga, de 22 slides)

- **Transições refeitas.** Cada slide é uma tela separada. Entrar numa peça é entrar de verdade: o mapa cresce até a caixa ocupar a tela, e o resto do sistema sai de vista. Mais lentas (1,3 s a 1,9 s). Medido no Chrome sem GPU: 1 quadro acima de 34 ms nas 21 transições (eram 30 na v2 e 187 na v1).
- **Parte 1 simples.** S2 virou quatro caixas em processo, sem os dados do Hugging Face. S3 ganhou a animação: o original recusa, o usuário encapuzado ajusta, o adulterado responde (tarjado).
- **Nada da parte 1 no mapa.** O S4 mostra só a plataforma, o portão e quem está fora.
- **Azul é a cor do sistema.** O âmbar saiu. A máquina confidencial é uma borda dupla azul com um chip, sem a textura de bolinhas.
- **Menos texto, sem sobreposição.** O glossário do S5 virou uma linha; no fluxo ①–⑧, uma frase por seta, embaixo. O S8 separa ataque e correção em duas linhas, sem setas cruzadas. Lint: nenhum texto abaixo de 24 px, nenhuma colisão e nenhum corte nos slides.
- **Os artigos dizem o que mostraram** no próprio slide, não num cartão de canto.
- **Dados em tabela.** S12, S13, S14, S16, S18, S19 e S20 são tabelas; o S19 não usa mais bonecos.
- **Hash como caixa-preta (S15, S17).** Chave pública + nonce → SHA-256 → número de 256 bits → abaixo do alvo? Sim: prova. Não: troca o nonce e tenta de novo.
- **Saíram:** minimapa, etiquetas de origem no canto e a legenda fixa.

## Histórico: o que mudou na versão 2 (03/12/2026)

*A versão 2 usava um único desenho grande e uma câmera; a versão 3 substituiu esse modelo.*

### Seus pontos

- **Três andares no S5.** Em cima, o **contrato na cadeia**, com duas células: “quem pode rodar o quê” e “estado de cada derivado”. No meio, a **CVM1 · plano de controle**. Embaixo, o Job e o IPFS. A seta ③ mostra a API perguntando ao contrato “pode?” e só descendo ao job depois do ✓. Assim fica dito na tela que é a blockchain que faz o controle de acesso.
- **O Juiz dentro da máquina confidencial.** A CVM1 e o Job usam a mesma casca (borda dupla com ruído e chip), e o Juiz fica dentro da CVM1. No S7 as duas cascas pulsam juntas, com a frase “duas máquinas confidenciais: o job · o plano de controle, com o Juiz dentro”. Na demo, tudo rodou numa CVM só (TDX).
- **Caixas que abrem.** O Juiz (S6), o IPFS (S8) e o contrato (S9) crescem a partir da própria caixa. O nome sobe para uma aba, o interior entra no fim do voo e, ao sair, a caixa fecha à vista. Os nós da cadeia e do IPFS dentro da CVM1, e o código do usuário dentro do Job, só aparecem de perto.
- **Dentro do Juiz (S10–S11).** Seis colunas, cada uma com três andares: **conceito → por quê → artigo**. S10: formato (Egashira 2024), comportamento (Arditi 2024), margem (Qi 2024). S11: sinal interno (Hurtado 2026), adversário adaptativo e gaveta (Nasr 2025 · Kerckhoffs), pedidos codificados (Halawi 2024). O S6 continua resumido.

### Do ensaio (aluno, apresentador, crítico)

- Cada parada tem passos: **→** revela um passo de cada vez, e no último a câmera voa para a parada seguinte. Os botões S1–S22 saltam para a parada já completa, e o endereço `#s5.2` abre a parada 5 no passo 2.
- Cada parada passou a ter uma etiqueta de origem no canto, e as legendas ● medido / ◌ calculado aparecem nos mergulhos. Os alfinetes C1 e C2 levam “→ S14”, e o selo ◐ marca o que roda só em parte.
- Uma ficha percorre ①–⑧ no S5. No S12 fichas magenta batem no Juiz e uma escapa. No S15 o nonce gira até achar o hash com zeros.
- Os números do Bloco 3 foram conferidos com o T10md. O S20 separa o que a demo mediu (Δ dano por α) da ilustração. O α 0,7 não aparece como fuga demonstrada.
- Lint automático: nenhum texto abaixo de 24 px numa tela de 1080p, nenhuma colisão e nenhum corte nas 22 paradas. Nas vistas gerais ficam só os nomes, e o detalhe aparece de perto.

### A transição

- **Causa do travamento (versão 1):** a cada quadro do zoom o navegador redesenhava todo o texto do SVG.
- **Agora:** cada peça é uma cena própria, e a transição anima só posição, escala e opacidade (Web Animations), que o navegador move fora da thread principal.
- **Três movimentos:** entrar (o mapa cresce em direção à peça e o conteúdo dela aparece no lugar, 1,9 s), sair (o inverso, 1,7 s) e deslizar (dentro da mesma peça, 1,3 s). Entre telas que não são peças do mapa, uma fusão de 0,9 s.
- **Medido** (03/12, Chrome sem GPU, as 21 transições): nenhum quadro acima de 34 ms na thread principal; o maior foi 16,8 ms. Isso não mede a suavidade na placa de vídeo: vale conferir no projetor.

Especificação completa: `ensaio_visual/D_CONSENSO.md` e `ensaio_visual/D_CONSENSO_revisao.md`.
