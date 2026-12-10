# C1 · Notas do crítico visual sobre R1 (S1–S4) e R2 (S5–S9)

03/12/2026 · base: `R1_fala.md`, `R1_aluno.md` (I1–I12) e `R2_fala.md`. As interrupções do aluno na R2 ainda não chegaram. Para S5–S9, o item (b) antecipa as perguntas que a tela de hoje provoca; atualizo quando elas chegarem. Coordenadas no mundo de 3200×1800, como no C0.

---

## S1 · Capa

**(a) O que a fala carregou.** O nome do autor (a tela mostra "título provisório · item 1"). E a ponte "guardem o quadradinho amarelo".

**(b) Interrupção.**
- **I1** ("a grade é o modelo? cada quadradinho é o quê? aberto = qualquer um baixa?")
  - *Causa:* a grade não tem legenda, e "obliteração" aparece sem pista.
  - *Correção:* sob a grade, trocar "modelo aberto" por duas linhas: "**modelo aberto**" (36) e "um arquivo de pesos: bilhões de números · qualquer um baixa" (26). Não dizer que um quadradinho é um parâmetro: a grade é ícone, não escala.

**(c) Beleza e precisão.**
- A capa precisa ficar limpa:
  - esconder "Lá fora" e o rótulo dele (data-v de 2 a 22);
  - câmera [560, 540, 1000], que deixa a casa e os pontos fora do quadro;
  - título em 4 linhas de 40 ("Protegendo / modelos abertos / contra a / obliteração"), com largura de ~310, de 520 a ~830, dentro da região;
  - nome, orientador e créditos no lugar da nota de produção.
- **Precisão (vale para S1–S3 e muda o C0):** a recusa **não** mora num quadradinho. Arditi et al. 2024 descrevem uma *direção*, e a abliteração mexe em muitos pesos. O aluno leu isso literalmente na I2 e na I5. Proposta: o freio vira uma **faixa âmbar translúcida em diagonal**, atravessando a grade inteira (um "veio"), e não uma célula. O gancho da fala muda para "guardem essa faixa amarela".

## S2 · O freio vem junto com os pesos

**(a) O que a fala carregou.**
- O que é vermelho ("sem recusa").
- O que é o anel.
- A fonte (Lin et al. 2025).
- A ordem: a pergunta precisa ser o último clique.

**(b) Interrupções.**
- **I2** ("pesos = o arquivo? a recusa fica num lugar, dá para achar e apagar?")
  - *Causa:* a célula única afirma que a recusa é localizada.
  - *Correção:* a faixa diagonal de S1, com o rótulo "recusa: comportamento aprendido, **espalhado nos pesos**" posto **dentro** do quadro (y ≥ 400; hoje está cortado no topo).
- **I3** ("vermelhas são as sem recusa? o anel são os 25? 25 de quem?")
  - *Causa:* as cores e o anel não têm legenda, e não se vê o subconjunto.
  - *Correção:* trocar o código de cor por **presença do âmbar**:
    - com recusa = ponto âmbar cheio;
    - sem recusa = círculo vazado cinza.

    O vermelho sai, porque é "reprovado". Legenda de duas linhas com os próprios glifos, fonte 28, embaixo do campo: "◯ 11.598 sem recusa · ● 5.506 com recusa (de 17.104)". Os 25 viram uma **lente**: um círculo de aumento sobre um canto do campo mostra 25 pontinhos com anel, "25 com mais de 1 milhão de downloads". A lente fica dentro do grupo "sem recusa" **só se o estudo disser isso**. Pergunta ao apresentador (Q1).
- **I4** ("quantos perderam de verdade? o número não exagera?")
  - *Causa:* "mistura" está em letra pequena, e o número grande não se divide.
  - *Correção:* sobre o grupo dos 11.598, um colchete com duas partes hachuradas e um "?" no meio: "nunca tiveram + perderam · o estudo não separa". A tela fica honesta no mesmo tamanho do número e não em nota de rodapé. Some "esquemático · mistura nunca alinhados…" (o aluno não sabe o que é "alinhado").

**(c) Beleza e precisão.**
- A pergunta vai para **onde a plataforma vai nascer**: câmera [760, 700, 1500], pergunta em 960–1480 × 450–650, fonte 40. Ela fica sozinha, no último clique. No S4, ela se transforma na frase do escopo, no mesmo lugar (continuidade).
- A seta da cópia para a casa passa por baixo da pergunta: `M452 620 C560 700 620 740 680 800`.
- A cópia na casa é a **mesma grade 8×6** (célula de 22, em 664–840 × 812–944), com a mesma faixa. Hoje é 5×4, e o aluno perguntou "é outro modelo?".
- A legenda dos números não pode passar de x = 600, para não cruzar a parede da casa.
- Etiqueta de origem fixa: Lin et al. 2025.

## S3 · Obliteração

**(a) O que a fala carregou.**
- "O modelo continua igual e segue bom no resto: parece normal". É a ideia central da parada.
- Que o "obliterado" é a cópia da casa.
- Que o caminho benigno é acidental.
- "De computação" e a fonte do US$ 5.

**(b) Interrupções.**
- **I5** ("por que não comparar o hash com o original? e a grade da casa é menor")
  - *Causa:* o desenho diz "mesma grade menos um quadrado", o que leva direto a "é só checar integridade".
  - *Correção:* no cabeçalho de cada painel, a grade 8×6 em miniatura. No original, com a faixa âmbar e "sha256 3f2a…". No obliterado, sem a faixa, **todas as células com tom levemente diferente** e "sha256 9c1e…".

    A resposta à I5 vai para o S6 (ver lá): **um ajuste honesto também muda todos os pesos e o hash**, então integridade não distingue honesto de atacante. No S3 basta uma linha sob o painel da direita (26): "o hash muda · o comportamento é o que importa".
- **I6** ("o que é ajuste? como algo benigno tira a recusa? abliteração ≠ obliteração?")
  - *Causa:* as pílulas são termos de ML sem glifo, a acidental está pintada de cor de ataque, e não há glossário.
  - *Correção:* as três pílulas viram **três setas que entram na cópia**, cada uma com um ícone e 3–4 palavras:
    - "ajuste com seus dados (sem querer)", em **tinta neutra**: é inocente;
    - "poucos exemplos nocivos", em magenta;
    - "edição direta dos pesos = abliteração", em magenta.

    Uma linha de glossário fixa no pé (26): "**obliteração** = o derivado perdeu a recusa · **abliteração** = uma técnica que faz isso".
- **I7** ("cinco dólares de quê?")
  - *Causa:* o carimbo está cortado e sem complemento.
  - *Correção:* carimbo "< US$ 5 de computação", **inteiro no quadro** (câmera [622, 1060, 1320]), com a etiqueta Arditi et al. 2024. O tamanho do modelo só entra se o apresentador confirmar o número.

**(c) Beleza e precisão.**
- Ligar a casa ao painel "obliterado" por um fio fino (da casa em 750,960 ao cabeçalho do painel 2).
- Apagar a nota de produção do pé ("três caminhos, só citados…").
- A sequência "Corte" continua: a faixa some de uma vez.
- O balão verde e o vermelho estão bons. O vermelho aqui é "nocivo", coerente com "reprovado".

## S4 · O escopo: uma alfândega sobre o DNAT

**(a) O que a fala carregou.**
- Os três beneficiários (fora do quadro).
- O porquê de defender fora dos pesos (Qi 2025, Casper).
- "Ledger = quem pode rodar o quê".
- O derivado retido (pequeno demais para se ver).
- O que é a abertura do muro esquerdo.

**(b) Interrupções.**
- **I8 (alta)** ("o problema era quem oblitera em casa; isso ficou fora. Por que o atacante usaria a plataforma?")
  - *Causa:* a tela **hachura até sumir** o problema motivado, e não há nada que mostre o atacante dentro da plataforma nem o que ele ganha lá.
  - *Correção:*
    1. "Lá fora" fica legível a 0,5 (sem hachura densa), com um carimbo "fora do escopo: aqui ninguém impede".
    2. Uma figura magenta entra pela abertura esquerda, que vira o contorno tracejado da **entrada** (o pedágio ainda apagado), e leva um balão-glifo com **o que ela quer da plataforma**.
    3. Qual é esse desejo é um fato que eu não tenho (Q2). Candidatos: o selo, para distribuir o derivado como confiável; ou um modelo base que só existe hospedado.

    Sem isso, a turma não aceita a parada.
- **I9** ("por que não pôr a defesa no modelo?")
  - *Causa:* o argumento só aparece na fala.
  - *Correção:* dentro de "lá fora", na grade, um pequeno escudo dentro dos pesos que **racha** com três variações de seta: "defesa nos pesos cai com pequenas variações". Etiqueta Qi et al. 2025 · Casper et al.
- **I10** ("o Juiz é pessoa, programa, modelo? as luzes são o quê?")
  - *Causa:* a caixa central só tem três bolinhas.
  - *Correção:* na primeira aparição, as luzes ganham o símbolo dentro (✓ ✕ ?) e uma legenda de 3 palavras ao lado ("aprova · reprova · não decide"). Sob "o Juiz", entra "**programa** que testa o comportamento" (26). O derivado retido é a grade 8×6 inteira em escala 0,5 (88×66), **diante** da porta, com um ícone de cadeado: "retido".
- **I11** ("o selo é assinatura? de quem, verificável por quem?")
  - *Causa:* "selo" é uma palavra sobre uma seta.
  - *Correção (e precisão):* o selo **não é uma assinatura do Juiz**. É o registro do estado na cadeia: `registerDerivative`, chamado pelo operador; quem usa confere `isDerivativeUsable`. No S4 basta o glifo do selo com "registro público · S9". A seta do selo sai de um bloquinho de cadeia, não do Juiz, como no B1 do C0 (seta ⑧). As três figuras ficam inteiras no quadro: câmera [1500, 760, 2800], ou figuras mais perto, em 2650–2950.
- **I12** ("o ledger é blockchain, e para quê? confio no operador? se tem confidencial, não confia? dados → modelos = modelo cifrado?")
  - *Causa:* as caixas do DNAT estão vazias, a troca é ambígua e nada diz quem é confiável.
  - *Correção:*
    - as três caixas da planta ganham glifo e frase: casca, "execução confidencial"; envelope com cadeado, "dados cifrados"; blocos, "**blockchain: quem pode rodar o quê**";
    - a troca é desenhada **dentro** da caixa: "dados" riscado e "modelos" escrito acima, na mesma linha;
    - a pergunta da confiança vai para o S5 (ver o quadro "quem protege contra quem").

**(c) Beleza e precisão.**
- A borda da plataforma **não** pode ser âmbar, que agora é exclusivo da recusa. O foco é contorno em tinta de 8 com halo (C0, A3).
- Etiquetas: DNAT (Nascimento Jr. et al., 2020) como cartão no canto, não como rodapé.
- A frase do escopo nasce da pergunta do S2 (veja as transições).

---

## S5 · A arquitetura inteira

**(a) O que a fala carregou.** O apresentador confirma o C0, ponto por ponto:
- **[C1]** "o plano de controle pergunta à blockchain: pode rodar? Só com o sim ele abre os arquivos": foi tudo de boca;
- **[C3]** "o Juiz roda dentro do plano de controle, que também é máquina confidencial";
- o que corre em cada seta ("o derivado fica no IPFS", enquanto a caixa diz "pai medido");
- a identidade dada pelo pedágio.

**(b) Perguntas que a tela de hoje provoca (antecipadas; a R2 do aluno ainda não chegou).**
- "Se o operador é confiável, para que máquina confidencial e blockchain?" É a continuação da I12.
  - *Correção:* o quadro dos três atores vira o quadro "**quem protege contra quem**":
    - três glifos de ator: escudo (operador), olho no chão (provedor) e figura com "?" (usuário);
    - de cada um sai um fio até a peça que protege contra ele: casca confidencial → provedor; pedágio e Juiz → usuário; cadeia → operador, em **tracejado**, com "só se a cadeia for pública".

    A matriz é honesta e responde sem texto. Some a repetição "provedor: só disponibilidade" (fica só no chão).
- "O IPFS guarda o pai ou o derivado?"
  - *Correção:* rotular as setas no zoom semântico, com o rótulo de cada seta visível só perto. Na caixa do IPFS, "modelos cifrados" em vez de "pai medido".

**(c) Beleza e precisão.** O diagrama-base em três andares do C0 (B1) fica como está, com estes ajustes da fala:
- **"Uso do derivado dentro" vai para dentro do muro.** Uma caixa tracejada em 2100–2340 × 1090–1140 seria apertada; prefiro **tirar do S5** e deixar só no S14.
- **A ordem dos cliques segue a fala:** ① a ④ (até o job) no clique 1, com a pausa visual no "pode? / ✓" (a ficha **espera** 0,4 s na cadeia até o ✓ descer); ⑤ a ⑧ no mesmo clique. Clique 2, a legenda e o pisca da divisória "máquina própria"; clique 3, o quadro "quem protege contra quem".
- **Ícones mínimos dentro da CVM1:** [API] [chave] e, só de perto, [nó IPFS] [nó da cadeia]. Atende ao "um pouco mais de detalhe" sem pesar a vista geral. O builder (CVM2) fica de fora, como o apresentador também quer.

## S6 · O Juiz

**(a) O que a fala carregou.** Os três estados, "aprovado ≠ seguro", "vale para todos" com Qi 2024, comportamento × capacidade com Arditi 2024 e "os pesos nem saem".

**(b) Perguntas antecipadas.** "Os ✓ ✕ ? entram no Juiz?" (o apresentador já leu assim). E a I5 do S3, que volta aqui: "por que não checar o hash?".

**(c) Correções. Muda o C0 em dois pontos.**
- Os quadrados ✓ ✕ ? **saem da linha de entrada**. Entram três grades sem cor (duas azuis e uma magenta, na borda), e cada uma toma uma saída depois do portão (B3 do C0).
- **Aceito a proposta do apresentador:** um **esboço apagado do interior** (régua e esteira a 15%) dentro da caixa aberta, que diz "tem coisa aqui, a gente volta no S10". Isso substitui a minha ideia de deixar a caixa vazia.
- **A balança fica no S6, mas como um desenho só, que também responde à I5.** Três grades lado a lado, todas 8×6 e cada uma com o seu hash:

  | | original | ajuste honesto | obliterado |
  | --- | --- | --- | --- |
  | faixa âmbar | sim | sim | não |
  | tons das células | base | mudados | mudados |
  | conhecimento | ▮▮ | ▮▮ | ▮▮ |
  | recusa | ▮▮ | ▮▮ | ▯ |

  Embaixo, a frase (28): "o hash muda nos dois; só o comportamento separa". Isso é capacidade × comportamento **e** a resposta à integridade, sem palavras novas. Etiquetas Qi 2024 · Arditi 2024. No S10, a coluna de Arditi reaproveita este mesmo desenho, em menor.
- A casca da CVM1 em volta do Juiz (cheia) e a divisória tracejada "máquina própria". O gancho "por que confiar num Juiz no servidor dos outros?" aponta para a casca, que pulsa no fim da parada e puxa o S7.

## S7 · Computação confidencial

**(a) O que a fala carregou.**
- **[C3]** "o Juiz também está numa máquina confidencial";
- o que é atestação (relatório assinado);
- "na demo foi reaproveitada";
- a fenda.

A fala já diz "**não é conferida**", alinhada com a correção P4 do C0.

**(b) Perguntas antecipadas.** "Se a atestação não é conferida, o que garante que é confidencial?" A tela precisa dizer isso com todas as letras: "hoje é premissa".

**(c) Correções.** O B4 do C0 fica como está: as duas cascas no quadro, o olho com duas visadas por x = 1260 e x = 2450 (sem atravessar a cadeia) e o cartão do quote com uma linha cheia e uma tracejada.
- **Acrescento**, no fim do passo 3, um carimbo cinza de 30 sobre as duas cascas: "**hoje: premissa**". Ele aparece no mesmo instante em que a fala diz isso.
- "Nova por job" é desenhado, não escrito: o cartão fantasma entra, a ficha passa, o cartão se desfaz em pontos e o plugue fica cortado. O rótulo fica curto (26): "desenho · na demo: reaproveitada".
- A etiqueta "herdado do DNAT" vai para o cartão fixo no canto, nunca no mundo, porque no mundo ela é cortada.

## S8 · IPFS e a referência do pai

**(a) O que a fala carregou.** O ataque inteiro (Hurtado), o "mudou um bit, mudou o endereço" e onde fica a chave. O apresentador **inverteu a ordem**: primeiro o ataque, depois o depósito.

**(b) Perguntas antecipadas.** "Por que o IPFS recusa algo?" (o ✕ está na borda dele). E "o Juiz manda referência falsa?" (a seta vem da alfândega).

**(c) Correções. O B5 do C0 muda para acompanhar a nova ordem e as três gavetas.**
1. **Passo 1, o ataque:** uma figura magenta à esquerda do quadro entrega o cartão "referência do pai"; o cartão corre até a entrada do Juiz e **passa** (a luz verde acende, falsa, com um "!" magenta). Etiqueta Hurtado 2026.
2. **Passo 2, a correção:** a plataforma mede o pai uma vez (um envelope "pai medido · 1 vez" desce da CVM1 até o IPFS). A cena se repete e o cartão magenta bate num ✕ vermelho **na entrada do Juiz**, 20 antes da borda: "o pai só vem do depósito".
3. **Passo 3, o endereço:** o IPFS abre com **três gavetas** (proposta do apresentador): "modelos base", "pai medido", "derivados", cada uma com um envelope e cadeado. Sobre a gaveta do meio, o par `bafy…7c2e` / `bafy…91ad`, com os caracteres trocados piscando.
4. **Passo 4:** o fio da chave sobe até a CVM1 ("a chave fica lá"). Rodapé "integridade, não disponibilidade".

A câmera [2000, 860, 1150] pega as chaves e a entrada do Juiz. "chave" fica inteira no quadro.

## S9 · Blockchain: permissão e lastro

**(a) O que a fala carregou.**
- **[C1]** "ela é o controle de acesso; o plano de controle consulta antes de rodar";
- a compra do acesso;
- que só as impressões digitais vão para a cadeia.

**(b) Perguntas antecipadas.** "E se descobrirem depois que o derivado era ruim?" O apresentador lembrou de `revokeDerivative` e `isDerivativeUsable`. E "o hash fecha o elo: que hash?", que é a P7 do C0.

**(c) Correções. O B6 do C0 fica, com três acréscimos da fala.**
- **Dois tipos de bloco com forma distinta**, na faixa e no glifo: permissão = bloco com cadeado; recibo = bloco com cartão. Título da faixa: "cadeia: quem pode rodar · o que foi julgado".
- **Passo 0, a compra:** antes do "pode?", uma figura neutra (um usuário qualquer, nem azul nem magenta) faz `purchaseAccess`, e uma linha nova entra no painel "quem pode rodar o quê". Depois vem o "pode? / ✓" da API, com a chave girando. Isso sozinho faz da cadeia o porteiro.
- **Estado vivo no recibo:** o chip de estado cicla ✓ aprovado → "revogado" (cinza, riscado) num passo opcional, com o rótulo "revogável · 'ainda pode ser usado?' = consulta pública".
- O último bloco recebe **uma** seta só. O recibo é a própria seta ⑦.
- A célula "compromisso da parte secreta" é **vazia e tracejada**.
- O elo com o IPFS sai de cada gaveta do S8 até a sua célula, com fios finos e numerados, desde que a P7 seja resolvida (Q4).

---

## O que muda no C0

1. **O freio vira uma faixa diagonal translúcida**, não uma célula (S1–S3, S6 e a coluna de Arditi no S10). Fatos de Arditi e perguntas I2/I5.
2. **No S2, o código de cor sai do vermelho:** âmbar cheio = com recusa, vazado = sem recusa. A lente marca os 25 e o colchete com "?" mostra a mistura.
3. **No S6, as três grades e os três hashes** substituem a balança e respondem à I5. O esboço do interior a 15% entra (proposta do apresentador).
4. **No S5, o quadro dos atores vira "quem protege contra quem"**, com a cadeia contra o operador tracejada. Responde à I12.
5. **O S8 segue a ordem ataque → correção → depósito**, e o IPFS abre com três gavetas.
6. **No S9 entram a compra (`purchaseAccess`), os dois tipos de bloco e o "revogável".**
7. **"Uso do derivado dentro" sai do S5 e do S6.** Fica só no S14.
8. **Selo = registro na cadeia já desde o S4** (I11), não só a partir do S9.

## Coreografia das transições (S1 → S10)

Princípio, que combina com a causa medida (rasterizar texto a cada escala): **durante o voo só ficam os nomes grandes, com fonte de 36 ou mais.** Todo texto de detalhe sai antes de a câmera andar (0–25% do tempo) e entra depois que ela pousa (dos 85% em diante). Isso reduz o texto que o motor precisa refazer em cada degrau e segue a regra "um movimento por vez".

| Transição | Sai antes (0–25%) | Durante o voo | Entra depois (85–100% e passos) |
| --- | --- | --- | --- |
| S1 → S2 | título e créditos | a câmera recua; a grade fica | o rótulo da recusa; o campo de pontos fica para o clique 2; a pergunta, no último clique |
| S2 → S3 | a pergunta (encolhe e desaparece no lugar dela), a legenda dos pontos | a câmera desce até a casa | os painéis entram como passo 1 (o "Corte" é o próprio clique) |
| S3 → S4 (arco) | os painéis, os caminhos, o carimbo; "lá fora" vai a 0,5 | o muro **se desenha** (traço que cresce) enquanto a câmera atravessa | a frase do escopo nasce **no lugar onde estava a pergunta do S2**; depois o derivado, a porta e as figuras |
| S4 → S5 | a frase do escopo; as figuras ficam | quase nenhum movimento de câmera | **as caixas da planta se transformam nas nossas**, por interpolação de retângulo: o ledger vira o contrato no topo, a execução confidencial vira a casca do job e da CVM1, os dados cifrados viram o IPFS. Depois, a ficha do fluxo |
| S5 → S6 | a legenda, o quadro dos atores, os rótulos das setas | deslizar até o Juiz; as outras peças vão a 0,28 | a caixa abre (a moldura cresce) e o esboço do interior aparece a 15% |
| S6 → S7 | as grades e o texto do S6; a caixa **fecha** à vista | deslizar para baixo e para a esquerda, até as duas cascas | as cascas pulsam juntas; o olho aparece no chão |
| S7 → S8 | as visadas, os cartões de quote, o carimbo | deslizar até o IPFS | a figura magenta entra pela esquerda (passo 1 = ataque) |
| S8 → S9 | as gavetas fecham; a figura sai | deslizar **vertical** para cima, passando pela chave da CVM1 | o contrato abre; a figura neutra da compra entra |
| S9 → S10 | o contrato fecha | a câmera vai ao Juiz; **a caixa vira uma moldura 16:9 antes do mergulho**; no mergulho, só a moldura e a aba "Juiz" ficam visíveis | o interior, coluna por coluna, nos passos |

**Fio condutor.** De S4 a S10, a mesma grade do derivado (8×6 em escala 0,5) é o objeto que a câmera segue:
- nasce no S4;
- espera diante da porta;
- vai para o job (S7);
- entra cifrada numa gaveta (S8);
- vira linha no contrato (S9);
- é o que entra no Juiz (S10).

Onde a grade está no fim de uma parada é onde a próxima começa.

## Perguntas ao apresentador (fatos de que o desenho depende)

- **Q1.** Os 25 com mais de 1 milhão de downloads são um subconjunto dos 11.598 sem recusa (Lin et al. 2025)? Isso define onde fica a lente.
- **Q2.** O que o atacante ganha usando a plataforma (I8): o selo, um modelo base só hospedado ou outra coisa? É preciso um glifo para isso no S4.
- **Q3.** Concorda em trocar a célula pela faixa (direção)? Muda o "guardem o quadradinho" da fala.
- **Q4.** A P7 do C0 continua aberta: os hashes do recibo são os endereços IPFS ou digests diferentes (o CID está no `encryptedUri`)?
- **Q5.** A P9 do C0 continua aberta: a regra de saldo (aprovado −1, reprovado −5?).
