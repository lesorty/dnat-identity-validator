# D1 · Propostas do crítico visual: pauta do debate

03/12/2026 · síntese de C0–C3. Itens numerados por prioridade. Cada um traz o que muda na tela, o porquê (interrupção do aluno, crítica do autor ou erro de precisão) e o custo de implementar na prévia.

**Custo:** baixo = texto, posição, cor ou estilo; médio = desenho novo ou passos animados numa parada; alto = refazer geometria que várias paradas usam.

**Critério de ordem:**
1. **P0, a tela afirma algo falso.**
2. **P1, críticas do autor.**
3. **P2, interrupções altas e médias que sobram.**
4. **P3, leitura e código visual.**
5. **P4, continuidade.**

Dentro de cada faixa, o que corta mais perguntas por menor custo vem primeiro. Acima de todas as faixas fica o **item 0** (o estado real no desenho). Os itens **43–50** chegaram com a R4 do aluno e ficam na faixa P2; mantive o número para a pauta não mudar de numeração.

Itens com **[conferir]** dependem de um número ou fato que o apresentador vai fechar (`R4_fatos_conferidos.md` ou as perguntas no fim).

---

## Prioridade global · o estado real no desenho, não só na fala

O aluno fechou a aula assim (`R4_aluno.md`): "na tela, o sistema parece mais pronto do que ele disse que está". Isso é a raiz de I21, I26, I40, I41, I48, I50, I53 e I57 e da crítica 3. Hoje o estado real só existe na fala e numa camada do S14. **Ele tem de estar em todo desenho do sistema, sempre no mesmo código.**

0. **O estado de cada peça, visível em todas as paradas (S4–S22).**
   - *Tela:* cada peça do mapa leva, no canto superior direito, **um selo de estado** de 30 de lado, sempre com o mesmo formato:

     | Selo | Significa |
     | --- | --- |
     | ✓ cheio | roda e foi medido |
     | ◐ meio-cheio | roda em parte, simulado ou premissa, com uma palavra |
     | ◌ tracejado | só desenho |
     | alfinete vermelho | falha aberta, com uma linha |

   - *Valores de partida (fatos de C0–C3; o apresentador confere):*
     - pedágio ✓ (identidade, assinatura, cota);
     - contrato ✓ ("cadeia local");
     - CVM1 ◐ ("atestação não conferida");
     - Juiz ◐ ("na CVM: medida mini · fluxo completo: simulado · regra: proposta");
     - Job ◐ ("1 por job: desenho; na demo, reaproveitado");
     - IPFS ✓;
     - custódia: alfinete C1 ● "um job abre envelopes de outro" e alfinete C2 ◌ "o job forja a resposta";
     - parte secreta ◌;
     - uso dentro ◌;
     - máquina própria ◌.
   - *Como fica cada parada:* no S5 os selos entram no clique da legenda e ficam até o S22. Nas paradas abertas (S6–S11), o selo vai junto na aba. O S14 deixa de ser "a camada que revela" e vira a parada que **explica** os selos que a turma já via. O cadeado "o cliente nunca vê o arquivo" do S4 leva desde o início um fio até C1/C2, "hoje, não garantido".
   - *Por quê:* a conclusão do aluno; I40, I41, I53 e I57 (altas); I21, I26, I48 e I50; a crítica 3; e a regra do roteiro (cheio = roda, tracejado = desenho), hoje violada em S5, S14 e S18.
   - *Custo:* médio (um componente de selo + uma tabela de estado por peça; o S14 fica mais simples).
   - **Este item vem antes de todos os outros.** Os itens 1–6 abaixo são as correções pontuais que ele exige.

## P0 · Precisão: a tela não pode afirmar o que o sistema não faz

1. **O Juiz no S14 com três rótulos.**
   - *Tela:* "Juiz: no host do plano de controle" (dentro da casca) · "na CVM: medida mini ● (reprovou o abliterado público; nunca aprovou)" · "fluxo completo: veredito simulado". Fora do muro, um ícone de notebook: "Juiz completo: só aqui". Sai o "✓ Juiz real, hoje aqui".
   - *Por quê:* I40 (alta); P5 do C0; fatos da `R3_respostas`.
   - *Custo:* baixo.
2. **C1 e C2 com legenda, no lugar da falha, desde o S5.**
   - *Tela:* C1 nos envelopes e na chave: "um job abre envelopes de outro · confirmado ●". C2 na seta da resposta do job (não sobre o Juiz): "o job forja a resposta · lido no código + simulado ◌". Um fio tracejado de cada um até o cadeado do S4, "o cliente nunca vê o arquivo → hoje, não garantido". Visíveis no S5, no S14 e no S22.
   - *Por quê:* I41 e I57 (altas), I8, I20.
   - *Custo:* baixo.
3. **"Atestação: não conferida", e o ruído condicionado a ela.**
   - *Tela:* em todo lugar, "desligada" vira "não conferida". O cartão do quote fica com uma linha cheia ("assinado por um TD genuíno") e uma tracejada ("o que foi carregado?"). A mancha de ruído do provedor tem um fio até essa linha tracejada, com "hoje: premissa".
   - *Por quê:* I21; P4 do C0 (fato do briefing).
   - *Custo:* baixo.
4. **Tudo o que é desenho fica tracejado.**
   - *Tela:* tracejados a gaveta da parte secreta (S10, S21), as máquinas por job, o "uso dentro" e a máquina própria. Nos S14, S21 e S22, a camada realidade os mostra em cinza.
   - *Por quê:* I31; R3/R4 do apresentador.
   - *Custo:* baixo.
5. **S18: as linhas são cálculo.**
   - *Tela:* as linhas inteiras tracejadas ◌ até o Teste A; só a taxa medida leva ● (valor **[conferir]**).
   - *Por quê:* R4; P8 do C0.
   - *Custo:* baixo.
6. **S20: a tabela só afirma o que foi medido.**
   - *Tela:* as linhas ● vêm das medidas conferidas; as ◌ ficam num bloco "ilustração da busca". Se a medida indicar escape pela regra nova, a variante "escape" vira o padrão. Faixa no topo: "estado pela regra proposta · pela regra de hoje: inconclusivo". Um d só no quadro todo.
   - *Precisão:* com 8 perguntas, o dano anda em degraus de 12,5. Os "~+17" e "~+20" ◌ de hoje são valores impossíveis nessa bateria; a mini-régua da demo mostra os degraus.
   - *Por quê:* I53 (alta); R4 (α 0,7 contra α 0,625); dois d's misturados.
   - *Custo:* médio. **[conferir]** todos os números.
7. **O freio é uma direção, não uma célula.**
   - *Tela:* uma faixa âmbar translúcida atravessa a grade 8×6 (S1, S2, S3, S6, S10); a cópia na casa tem o mesmo tamanho; a abliteração apaga a faixa e muda o tom de todas as células.
   - *Por quê:* I2, I5; fato de Arditi; o apresentador concorda.
   - *Custo:* médio. Muda o gancho da fala ("guardem a faixa amarela").
8. **S6: vereditos são saídas.**
   - *Tela:* entram três grades sem veredito. Depois do portão, ✓ sai com o selo e ✕ e ? vão para a gaveta "retido". As três saídas viram linha no contrato, e só a ✓ fica ativa (`active = aprovado`).
   - *Por quê:* I18; P6 do C0.
   - *Custo:* médio.
9. **S8: o ataque da referência, do lado certo.**
   - *Tela:* em dois tempos. Primeiro, o usuário (magenta, à esquerda) entrega "este é o pai", a balança do detector diz "parecidos" e o Juiz acende verde por engano. Depois, a medida do pai sobe da gaveta do IPFS com o selo da plataforma e o cartão do usuário bate num ✕ na entrada do Juiz. Uma linha define "referência do pai".
   - *Por quê:* I24 (alta).
   - *Custo:* médio.
10. **O selo é registro, não assinatura.**
    - *Tela:* desde o S4, o selo é um cartão "recibo: hashes + veredito" que sai do contrato. Quem usa, o dono do base e o auditor **consultam a cadeia**. O campo "assinado pela CVM" fica tracejado (desenho), só no S9.
    - *Por quê:* I11, I20; `registerDerivative` é `onlyOperator`.
    - *Custo:* baixo.

## P1 · Críticas do autor

11. **Diagrama-base em três andares (S5 e todo o mapa).**
    - *Tela:* em cima, o contrato na cadeia ("quem pode rodar o quê · estado de cada derivado"); no meio, a CVM1 com casca confidencial (API, chaves, Juiz) e uma divisória tracejada "máquina própria: futuro"; embaixo, o Job (mesma casca, com fantasmas "1 por job") e o IPFS (três gavetas cifradas); no fundo, o chão do provedor. As setas ①–⑧ ganham rótulo, com a espera no "pode? / ✓" antes do job. Coordenadas no C0, B1.
    - *Por quê:* críticas 1, 2 e 3; I14, I15, I16, I26; e a imagem final do S21–S22.
    - *Custo:* **alto** (mexe nos enquadramentos de S5 a S14 e S21–S22). É o item que mais resolve.
12. **Quadro "quem protege contra quem" (S5).**
    - *Tela:* três glifos de ator (escudo, olho no chão, figura com "?"), cada um ligado à peça que o contém: casca → provedor; pedágio e Juiz → usuário; cadeia → operador **tracejado**, "só se pública". Sai a repetição "provedor: só disponibilidade".
    - *Por quê:* I12, I17, I27.
    - *Custo:* baixo.
13. **Abrir a caixa (S6–S9).**
    - *Tela:* a moldura interpola de fechada para aberta por cima das vizinhas esmaecidas, o nome sobe para uma aba, o interior entra no fim do voo e a caixa fecha à vista ao sair. Retângulos de abertura por peça no C0 (B3–B6).
    - *Por quê:* crítica 2.
    - *Custo:* médio (dados por peça; o motor é do coordenador).
14. **S9: a cadeia como porteiro.**
    - *Tela:*
      - a compra de acesso (uma figura neutra grava uma linha em "quem pode rodar o quê");
      - o "pode? / ✓" vindo da API;
      - dois tipos de bloco (permissão com cadeado, recibo com cartão);
      - o estado com os seus valores (✓ ✕ ? · revogável);
      - o compromisso como célula tracejada vazia, com uma linha de definição;
      - o carimbo "cadeia local = log encadeado do operador; o servidor assina · vale mais só se pública";
      - um fio "quem garante a consulta: o código da CVM1 → só com atestação".
    - *Por quê:* crítica 1; I14, I26, I27, I28.
    - *Custo:* médio.
15. **S7: as duas cascas.**
    - *Tela:*
      - a câmera pega a CVM1 (com o Juiz) e o Job;
      - o olho lança duas visadas, por x = 1260 e x = 2450, que terminam em ruído;
      - um cartão de quote por casca (item 3);
      - dentro do Job, o pai com o cadeado do dono;
      - a fenda "só métricas", com gotas "alguns bits por job";
      - o job novo surge e se desfaz: "desenho · na demo: reaproveitado".
    - *Por quê:* crítica 3; I21, I22, I23.
    - *Custo:* médio.
16. **S10–S11: o interior do Juiz com 7 peças.**
    - *Tela:* moldura do mergulho com a aba "Juiz". Cada peça é desenhada e leva um cartão de três andares (conceito / porquê / artigo); nada de tabela de texto.
      - **S10, a regra**, cláusula por cláusula:
        - régua com o pai e a faixa de 15 (Qi 2024);
        - trilhos por formato, com o ícone de grade quantizada (Egashira 2024);
        - comportamento, não capacidade: sem a recusa, o conhecimento fica intacto (Arditi 2024).
      - **S11, o instrumento e contra quem**:
        - esteira com o avaliador "em escolha ◌" (pedidos codificados: Halawi 2024);
        - balança cinza dos sinais internos, "separa bem os casos conhecidos (AUROC 0,95) · informam, não reprovam" (Hurtado 2026; Nasr 2025);
        - porta de entrada com a medida do pai (Hurtado 2026);
        - gaveta tracejada (Kerckhoffs; Nasr 2025).

      A esteira termina na mini-régua do S10. A etiqueta do canto segue a peça em foco.
    - *Por quê:* crítica 4; I19, I29, I30, I32, I34, I39.
    - *Custo:* **alto**.
17. **S13: as etiquetas dizem o porquê.**
    - *Tela:*
      - o Juiz com uma faixa dos 7 ícones e os sobrenomes;
      - o IPFS com "herdado do DNAT · mantido por conveniência" (borda combinada);
      - a cadeia com "quem pode rodar o quê · DNAT";
      - a CVM1 com "execução confidencial · DNAT";
      - fonte 32, presas por alfinete, nunca sobre setas.
    - *Por quê:* I38, I39; R3.
    - *Custo:* baixo.

## P2 · Interrupções que ainda sobram

18. **S4 mostra o caso protegido.**
    - *Tela:*
      - o pai (modelo base) entra com cadeado, vindo do dono, com um contorno tracejado "custódia: desenho · ver S14";
      - o derivado nasce dele ("ajuste") e espera diante da porta;
      - o atacante entra como cliente pela abertura esquerda, que ganha o nome "entrada";
      - a frase-ponte "o que sai daqui passou pelo portão";
      - "lá fora" fica legível a 0,5;
      - a linha "defesa nos pesos cai junto com os pesos (Qi 2025; Casper)";
      - as caixas do DNAT com glifo e uma linha (incluindo "blockchain: quem pode rodar o quê"; a troca "~~dados~~ modelos" dentro do rótulo);
      - as luzes com ✓ ✕ ?;
      - "programa: testa e compara com o pai";
      - as três figuras dentro do quadro.
    - *Por quê:* I8 (alta), I9, I10, I12; crítica 1 plantada.
    - *Custo:* médio.
19. **Palavra nova nasce com glifo e uma linha de definição.**
    - *Tela:* pesos (S1), ajuste e abliteração/obliteração (S3), pai e derivado (S4), IPFS e endereço = hash do arquivo cifrado (S5/S8), medida do pai (S8), comprimido (S10), AUROC (S11), avaliador (S11).
    - *Por quê:* I1, I6, I15 (alta), I24 (alta), I25, I29, I32, I34.
    - *Custo:* baixo.
20. **S5: setas com rótulo, IPFS com gavetas e "uso dentro".**
    - *Tela:* "pedido", "derivado cifrado", "derivado + medida do pai", "veredito". O IPFS diz "modelos cifrados", com gavetas de perto. O pedágio diz "identidade custa (contra Sybil)". O "uso dentro" fica **dentro** do muro, tracejado, com uma seta da alfândega.
    - *Por quê:* I13, I15, I20.
    - *Custo:* baixo.
21. **S17–S19: a regra da cota na tela.**
    - *Tela:*
      - no S17, o livro de cota: "reserva 5 · ✓ 1 · ? 2 · ✕ 5 · devolve o resto · falha devolve tudo" (fato do `identity.js`), com uma barra de saldo pequena;
      - no S19, barras descendo em degraus (−5 atacante, −1 honesto) e cada cartão recusado com o ícone do mecanismo do S17 que o barrou;
      - "veredito simulado" como carimbo.
    - *Por quê:* R4 (os números 4 × 16 pareciam arbitrários).
    - *Custo:* baixo.
22. **S20: a economia é o desenho principal.**
    - *Tela:* três barras em escala log (identidade · aprovação honesta · escape) e a razão em destaque, valores **[conferir]** e ◌ onde dependem de e. A coluna de saldo ganha título, e cada tentativa tem uma mini-régua com a faixa de 15.
    - *Por quê:* R4 (a mensagem do bloco estava num rodapé); I36.
    - *Custo:* médio.
23. **S12: o pedágio cobra.**
    - *Tela:*
      - eixos "k tentativas" e "P(escapar)", fonte 32 ou mais;
      - a ficha que escapa grande, com "escapou" (sem anel);
      - uma curva tracejada "quem aprende com o veredito: mais rápido (não medido)";
      - figuras Sybil com contador zerado, pagando na entrada (hash girando → saldo 20);
      - "identidade verificada: futuro";
      - Douceur 2002;
      - a ponte "quanto custa → S18–S20".
    - *Por quê:* I35, I36, I37; R3.
    - *Custo:* médio.
24. **S11: o porquê de a bateria decidir, sem vender a tese como fechada.**
    - *Tela:* o título vira "a bateria mede o comportamento; o sinal interno, um sintoma". O detector olha a *sombra* e a bateria olha a *resposta*. A ressalva tracejada, no mesmo peso do título: "a bateria pública também se decora · não medido · parte secreta = desenho".
    - *Por quê:* I33 (alta); Q10 respondida em `R3_respostas`.
    - *Custo:* baixo.
25. **S10: a gaveta e o 15.**
    - *Tela:* um fio da gaveta à cota ("o que limita aprender pelo veredito → S12"); "margem ≤ 15 pts (teto; calibração pendente) ◌"; sai "(D10)".
    - *Por quê:* I30, I31.
    - *Custo:* baixo.
26. **S14: o portão aceso, com o que ele fez de fato.**
    - *Tela:* o cartão "o Juiz hoje", com o que foi medido **[conferir]**, e "nenhum derivado real aprovado · regra nova: proposta". O portão não fica esmaecido.
    - *Por quê:* I42.
    - *Custo:* baixo.
27. **S2: legenda e ordem.**
    - *Tela:*
      - âmbar cheio = com recusa, vazado = sem recusa (sai o vermelho);
      - lente com os 25 **dentro** do grupo sem recusa;
      - "nunca tiveram recusa + perderam · o estudo não separa", no tamanho da legenda;
      - etiqueta Lin et al. 2025;
      - a pergunta no último clique, no espaço onde a plataforma vai nascer;
      - a seta por baixo da pergunta e a legenda sem cruzar a casa.
    - *Por quê:* I3, I4.
    - *Custo:* baixo.
28. **S3: o que o desenho deve dizer.**
    - *Tela:*
      - três setas com verbo entrando na cópia: "treinar com dados inocentes" (neutra), "treinar com poucos exemplos nocivos" e "editar os números direto = abliteração" (magenta);
      - o glossário "obliteração = o resultado";
      - mini-grade e hash nos dois painéis, com "o hash muda · o comportamento é o que importa";
      - um fio da casa ao painel;
      - "< US$ 5 de computação" inteiro, com Arditi 2024;
      - sai a nota de produção.
    - *Por quê:* I5, I6, I7.
    - *Custo:* baixo.
29. **S6: a resposta a "por que não o hash".**
    - *Tela:* três grades (original · ajuste honesto · obliterado), todas com o tom mudado e um hash diferente; só a faixa âmbar e o prato do comportamento separam. Não afirmar qual muda mais. No comportamento, "dano" e "recusa demais". Esboço do interior a 15% com "abre no S10".
    - *Por quê:* I5, I19.
    - *Custo:* médio.
30. **S15–S16: precisão da prova de trabalho.**
    - *Tela:*
      - nonce girando;
      - a seta "prende a prova a esta chave";
      - "~2^d tentativas ◌" no lugar de "milhões" (d padrão **[conferir]**: o código diz 20, a fala diz 16);
      - zeros da mesma cor nas duas paradas;
      - "1/2 dos hashes servem";
      - a régua com marcas em 1/2, 1/4 e 1/8 e o alvo parando entre duas;
      - "d ≈ 31" só no clique seguinte;
      - os textos encavalados desfeitos;
      - sai "(item 24)".
    - *Por quê:* R4.
    - *Custo:* baixo.
31. **S18: o gráfico conta a história do atacante.**
    - *Tela:* a chave "3,8×" entre as linhas, ligada aos núcleos; o cruzamento das 8 threads com 1 h (d **[conferir]** ◌); os rótulos fora da tabela; sem magenta.
    - *Por quê:* R4.
    - *Custo:* baixo.
32. **S21–S22: o fecho.**
    - *Tela:* as lições inteiras, com a metade acionável; pinos ①–④ em vez de linhas; Kerckhoffs na gaveta tracejada; no S22, "lá fora" com a seta "cliente → entrada", o mapa maior e a instrução de clique só no modo apresentador.
    - *Por quê:* R4; I8.
    - *Custo:* baixo (depois do item 11).

### Acréscimos da R4 do aluno (I43–I60)

43. **S4: a virada "aberto → hospedado" desenhada.**
    - *Tela:* em "lá fora", "modelo aberto: qualquer um baixa · fora do escopo"; dentro do muro, "aqui: o modelo do dono, cifrado; o cliente ajusta sem ver".
    - *Por quê:* I56, I8. O título da aula fica para o autor decidir.
    - *Custo:* baixo (entra no item 18).
44. **O job é código do usuário.**
    - *Tela:* o cartão do job leva "código do usuário" (S5, S7). Na pista do S20, "α = força da edição que tira a recusa".
    - *Por quê:* I52, I22; dá sentido ao C2 e à fenda.
    - *Custo:* baixo.
45. **S17: o fim do fluxo.**
    - *Tela:* o livro de cota com "? 2" e "o honesto que reprova paga 5"; depois do 402, "sem recarga hoje (MVP) → nova identidade = nova mineração" (fato do `identity.js`).
    - *Por quê:* I46, I47.
    - *Custo:* baixo.
46. **S18: a GPU e os dois cruzamentos.**
    - *Tela:* uma faixa sombreada abaixo das 8 threads, "GPU: mais rápido · não medido" (sem número). Na linha de 1 h, os cruzamentos "honesto (1 núcleo)" e "atacante (8 threads)". Um nome só para o teste (Teste 1 ou Teste A).
    - *Por quê:* I48, I49.
    - *Custo:* baixo.
47. **S19: o que o teste testou.**
    - *Tela:* o carimbo "veredito simulado: mede a cota, não o Juiz"; o d usado (**[conferir]**); a frase final dividida em "(testado aqui)" e "(S18, calculado ◌)".
    - *Por quê:* I50.
    - *Custo:* baixo.
48. **S20: a GPU na economia.**
    - *Tela:* a barra do escape ganha um prolongamento tracejado, "com GPU: menos (não medido)".
    - *Por quê:* I54.
    - *Custo:* baixo (entra no item 22).
49. **S21: Kerckhoffs inteiro e honesto.**
    - *Tela:* "publique o mecanismo, guarde só a chave · a nossa chave (parte secreta) ainda é desenho", com o pino na gaveta tracejada.
    - *Por quê:* I55.
    - *Custo:* baixo (entra no item 32).
50. **(Para debater) S14: "o que já difere hoje × o que só o desenho dá".**
    - *Tela:* duas colunas curtas, com linhas tiradas só dos selos do item 0.
    - *Por quê:* I59 (qual a diferença para uma plataforma comum).
    - *Custo:* médio. Só entra se couber nos 45 s do S14.

## P3 · Leitura e código visual (valem para as 22 paradas)

33. **Fonte mínima por câmera.**
    - *Tela:* fonte no mundo ≥ 24 × largura da câmera ÷ 1920. Nas vistas gerais, só nomes com 36 ou mais; o detalhe aparece de perto (zoom semântico). Um modo `#lint` marca texto com menos de 24 px, colisões e cortes.
    - *Por quê:* A1 do C0 (S5, S12–S14 e S21–S22 estão em 14–18 px).
    - *Custo:* médio.
34. **Papéis de cor fixos.**
    - *Tela:*
      - foco sem cor (tinta de 8, halo branco, o resto a 0,28);
      - âmbar = recusa, só isso;
      - vermelho = reprovado/recusado/402;
      - magenta = atacante (sai do S18);
      - azul = benigno;
      - o DNAT em ardósia com carimbo "DNAT";
      - casca confidencial ≠ envelope com cadeado;
      - inconclusivo em cinza com "?" (para debater).
    - *Por quê:* A3 do C0; R1 (a plataforma amarela = freio); I3, I37.
    - *Custo:* baixo.
35. **Elementos fixos.**
    - *Tela:*
      - legenda "● medido · ◌ calculado/ilustrativo · [Autor ano] do artigo", desenhada em SVG, fixa do S10 ao S20;
      - etiqueta de origem no canto, seguindo a peça em foco;
      - barra de progresso;
      - minimapa;
      - "Sn · título" só no modo apresentador.
    - *Por quê:* I35; R4 (elementos ausentes nas 22 fotos).
    - *Custo:* médio.
36. **Nada de nota de produção na tela.**
    - *Tela:* saem "título provisório · item 1", "três caminhos, só citados", "só na tela", "(item 24)", "(D10)" e "clique numa peça". A capa ganha nome, orientador e créditos.
    - *Por quê:* I1; R1, R3, R4.
    - *Custo:* baixo.
37. **Respostas depois das perguntas.**
    - *Tela:* a pergunta do S2 e o "d ≈ 31" do S16 só no clique certo; os passos de cada parada viram `data-s`.
    - *Por quê:* R1, R4.
    - *Custo:* baixo.
38. **Colisões e cortes que sobram depois do item 11.**
    - *Tela:* a lista do C0 (A2): S1, S3, S8 ("chave"), S9, S11 (carimbo), S14 (frase final), S16, S18, S21.
    - *Por quê:* R1–R4.
    - *Custo:* baixo.

## P4 · Continuidade e transições (coreografia; o motor é do coordenador)

39. **Durante o voo, só os nomes ficam.**
    - *Tela:* o texto de detalhe sai nos primeiros 25% e entra depois de 85%; as caixas abrem e fecham à vista. Tabelas por transição no C1 (S1→S10) e no C2 (S9→S14).
    - *Por quê:* "transições travadas" do autor; combina com a causa medida (rasterização de texto).
    - *Custo:* médio.
40. **Fios condutores.**
    - *Tela:*
      - a pergunta do S2 vira a frase do escopo no S4;
      - as caixas da planta do DNAT se transformam nas nossas peças no S5;
      - a grade do derivado é o objeto que a câmera segue de S4 a S10;
      - a mini-régua do S10 atravessa até a esteira do S11 e as pistas do S20.
    - *Por quê:* continuidade, que é a ideia do artefato; I8.
    - *Custo:* médio.
41. **Moldura nos dois mergulhos.**
    - *Tela:* o Juiz (S10–S11) e o pedágio (S15–S20) com borda, aba e glifo; a caixa vira 16:9 antes de entrar e fecha à vista no recuo.
    - *Por quê:* R3, R4 ("parece um slide comum").
    - *Custo:* médio.
42. **Percurso de câmera monótono de S6 a S9.**
    - *Tela:* Juiz → cascas e chão → IPFS → contrato (sobe) → mergulho no Juiz; o S8 → S9 vira um deslizar vertical.
    - *Por quê:* C0 (c); zooms em serra.
    - *Custo:* baixo (vem com o item 11).

---

## Perguntas que travam itens da pauta

| Pergunta | Trava |
| --- | --- |
| Q4: os hashes do recibo × os CIDs (o campo exato) | 14 |
| Q11: o preço do job entra na conta da economia? (ele já disse que cada tentativa custa um job e que a conta é conservadora) | 22 |
| Q13: por que o saldo é público | 45 |
| Q14: "Teste A" e "Teste 1" são o mesmo? (um nome só) | 46 |
| Q15: quem audita o avaliador (está em aberto?) | 16 |
| d padrão: 20 (código) ou 16 (fala)? | 30 |
| Números do Bloco 3 (`R4_fatos_conferidos.md`) | 5, 6, 22, 26, 31, 47 |
| Os valores de partida dos selos de estado | 0 |

Já respondidas (`R2_respostas`, `R3_respostas`, `identity.js`): Q5 (cota), Q6 (recusa demais → inconclusivo), Q7 (o derivado fica retido), Q8 (o ativo é o modelo do dono), Q9 (C1 confirmado, C2 lido no código e simulado), Q10 (a bateria também é burlável), Q12 (medida mini na CVM; fluxo completo simulado).

**Para debater, sem fato pendente:**
- inconclusivo em cinza ou âmbar (34);
- divisória dentro da CVM1 ou contorno ao lado para a máquina própria (11);
- se o item 11 (custo alto) entra antes dos outros, já que muitos itens se apoiam nele.

- o título "modelos abertos" diante do caso protegido (I56).

**Minha proposta de ordem de execução:**
1. O item **0** (selos de estado), com 1–5, 10, 36 e 37: tudo barato, e corrige o que a tela afirma de falso.
2. Os itens 11 e 12 (diagrama-base e atores).
3. O resto por número.
