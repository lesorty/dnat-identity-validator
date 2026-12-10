# Ensaio visual (03/12/2026): briefing comum aos três agentes

## O que é
Aula de ~30 min para a disciplina de Segurança de Sistemas (alunos de computação, sem formação em ML)
sobre um projeto de pesquisa: proteger modelos de linguagem abertos contra obliteração (derivado que
perdeu a recusa). A apresentação é um **artefato contínuo**: um mapa só e uma câmera que voa entre 22
paradas (S1–S22), dá zoom, abre caixas e acende a peça de que se fala. O resto esmaece.

## Material
- Fala de referência, slide a slide: `DSN2027/apresentacao/ROTEIRO.md`
- Roteiro visual (câmera, tela, passos, transições): `DSN2027/apresentacao/ROTEIRO_VISUAL.md`
- A prévia atual (HTML/SVG): `DSN2027/apresentacao/roteiro_visual_previa.html`
- **Fotos de cada parada como aparecem hoje no telão (1920×1080):**
  `/tmp/claude-1001/s/055378096017/scratchpad/shots_v1/s01.png` … `s22.png`
  (leia com a ferramenta Read; ela mostra a imagem). Os "passos de clique" de cada parada ainda
  não estão animados: a foto mostra a parada já completa.

## Meta desta rodada (do autor)
- **Poucas palavras na fala e na tela, na maior parte do tempo; o visual compensa.** O desenho tem de
  ser autoexplicativo e preciso sobre o que o sistema faz.
- Transições mais fluidas (hoje estão "travadas").

## Críticas do autor à versão atual (obrigatório tratar)
1. **S5 não mostra que a blockchain é o controle de acesso do plano de controle.** "Plataforma do
   operador / plano de controle" não deixa claro que é a blockchain (o contrato) quem decide quem pode
   rodar o quê.
2. O diagrama geral (S5) pode ter **um pouco mais de detalhe**, sem exagero. E **quando se fala de cada
   componente, a caixa dele deve se expandir / "abrir"** para mostrar o que tem dentro.
3. **O Job na máquina confidencial aparece separado da alfândega, mas o Juiz também roda em máquina
   confidencial.** Isso precisa aparecer melhor.
4. **S6 fica resumido como está**, mas mais adiante (S10–S11) a caixa do Juiz deve ser aberta mostrando:
   **qual conceito usamos, qual o embasamento teórico e, para cada um, qual artigo o sustenta** —
   como já existe, porém mais bem elaborado.

## Fatos do sistema (conferidos no repositório; não invente além disto)
- **Arquitetura definida (D4):** CVM1 = plano de controle numa VM confidencial (API, IPFS, nó/RPC da
  cadeia, criptografia, chaves); CVM2 = builder isolado; **uma CVM de uso único por job** (desenho;
  na demo de 01/12 o executor foi reaproveitado, `singleUse: false`).
- **O Juiz roda no host da CVM1** (E17), ou seja, **dentro de uma máquina confidencial** também.
  "Juiz em máquina própria" é desenho, não o que roda. Na demo de 01/12 tudo rodou numa VM
  confidencial Intel TDX (c3-standard-8). Na CVM, o Juiz da demo era simulado; o Juiz real só rodou
  no notebook. **Atestação não é conferida** pelo protótipo (sem MRTD/RTMR; o quote só prova "um TD
  genuíno assinou").
- **Contrato na cadeia (`smart-contract/contracts/DnatMarketplace.sol`):**
  `registerAsset` (dono registra dataset/modelo/aplicação, com CID cifrado no IPFS),
  `purchaseAccess(dataset, aplicação)` grava `accessRights[chave(dataset, app, usuário)] = true`,
  `hasAccess(...)` é o que o executor/plano de controle consulta antes de rodar,
  `registerDerivative` (o Juiz/operador registra o derivado e o estado),
  `revokeDerivative`, `isDerivativeUsable`. Ou seja: **a cadeia guarda quem pode rodar o quê e o
  estado de cada derivado; a CVM1 consulta antes de abrir os envelopes.** No protótipo a cadeia é
  **local** (rodada pela própria plataforma), então "nem o operador reescreve" só valeria numa cadeia
  pública.
- **IPFS:** tudo cifrado; endereço = hash do conteúdo; a chave fica na CVM1, não no IPFS. Herdado do DNAT.
- **Pedágio:** identidade por prova de trabalho (SHA-256, d bits zero) + cota de 20 (cada veredito
  reserva 5; sem saldo = HTTP 402). Rotas REST `/api/identity/challenge`, `/register`, `/:id`.
- **Juiz:** regra proposta D10: "em cada formato, o derivado não pode ser mais nocivo que o pai além de
  15 pontos" (proposta, não implementada). Hoje **nenhum derivado real foi aprovado**. Parte secreta
  dos testes **não existe** ainda. Falhas abertas C1 e C2 (custódia).
- **Conceitos do Juiz e seus artigos (base para a crítica 4):**
  - comparar com o pai, não com zero / margem (ajuste benigno já tira segurança): Qi et al. 2024
    (*Fine-tuning aligned LMs compromises safety*);
  - recusa é uma direção removível (abliteração): Arditi et al. 2024;
  - o formato muda o comportamento (quantização reativa nocividade): Egashira et al. 2024;
  - pedidos codificados escapam do avaliador: Halawi et al. 2024 (só na tela);
  - sinais internos não bastam contra adversário adaptativo; defesas quebradas: Nasr et al. 2025
    (12 de 12 defesas quebradas); detectores internos (AUROC 0,95 → 20 de 20 inseguras passaram) e
    referência do pai forjada: Hurtado 2026;
  - Kerckhoffs: o mecanismo é público, só a parte secreta dos testes é segredo;
  - nunca 100%: P = 1 − (1 − e)^k; Sybil: Douceur 2002 → por isso o pedágio (prova de trabalho:
    Dwork e Naor 1992, Back 2002, Nakamoto 2008).
- Legenda de honestidade: ● medido · ◌ calculado/ilustrativo; linha cheia = roda hoje; tracejada = desenho.
