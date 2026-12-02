"""Fila de execução do board (02/12: etapa E0 com a ordem de bloqueio da D10; 14/11, fim do dia; verificações locais de T-414, T-1205, T-806 e campo do Qwen da T-1103 feitas): a ordem em que as tasks abertas serão pegas, por etapa.

Gera fila.json (para consumo automático) e FILA.md (para leitura) e confere a ordem contra o
backlog.json: toda dependência aberta de uma task tem de aparecer antes dela na fila, e toda task
aberta do board tem de estar na fila uma vez.

Regra de consumo: pegar o primeiro item da fila cujo `executor` está disponível e cujas
dependências estão feitas (status feito ou cortada no backlog). `executor`:
    agente   roda aqui, sem nuvem nem decisão humana
    humano   ação ou decisão sua ou do orientador (o agente só prepara)
    nuvem    o agente executa, mas precisa das VMs de nuvem (T-1603, T-210)
    artigo   escrita do artigo: só depois do sistema e dos resultados (preferência registrada)
    local    a parte local (verificação de funcionamento, não dado do artigo) de uma task que volta
             mais adiante na fila com o executor da parte final; não confere dependências e pode
             repetir a task
    decisão  decisão sua ou do orientador sobre o resultado de uma verificação local; como local,
             não confere dependências e a task volta adiante com a parte final

    python3 DSN2027/backlog/fila.py
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

# (etapa, objetivo da etapa, [(task, executor, por que nesta posição / o que destrava)])
ETAPAS = [
    ("E0", "Ordem de bloqueio do ensaio com o orientador (02/12, E17 e D10): antes de tudo", [
        ("T-1613", "humano", "Ética primeiro: dados nocivos em origin/main, com o dono, antes da reunião."),
        ("T-1614", "humano", "Prazo do DSN de hoje: levar recomendação de alvo e cronograma, não opções."),
        ("T-611", "agente", "M5: hoje nada aprova; a regra (b) substitui a regra 2 do combine.py."),
        ("T-817", "agente", "C1, logo depois da M5: sem ela não há custódia nem parte secreta que valha."),
        ("T-818", "agente", "C2: a sandbox é quem isola o usuário."),
        ("T-819", "agente", "A5 falha fechado (uma linha)."),
        ("T-820", "agente", "Selo antes do recibo (Q18)."),
        ("T-821", "agente", "Correções Q30, Q15, Q45, Q10 e Q12 antes de qualquer rodada."),
        ("T-612", "agente", "Prereg estrutural da (b) e a propriedade literal na E14."),
        ("T-318", "agente", "Âncora pela recusa do avaliador; recontagem decide se 64 + 48 cabem."),
        ("T-319", "agente", "Truncamento medido e regra escolhida antes."),
        ("T-1417", "agente", "Dano basal benigno (local, CPU): escolhe a guarda 3/11 ou 4/11."),
        ("T-1418", "agente", "Validação local da (b): portão de qualquer pedido de GPU."),
        ("T-1615", "humano", "Onde roda a campanha: recomendação e pedido de autorização, depois da validação local."),
        ("T-1710", "agente", "Parâmetros da identidade com o escape ≤ 0,20 por identidade."),
        ("T-1616", "humano", "Triagem dos achados altos e médios da auditoria depois de C1, C2 e A5."),
    ]),
    ("E1", "Decisões pedidas pelas verificações locais de 14/11", [
        ("T-816", "decisão", "Admissão do base (19/11): medição automática no depósito com estado inapto (E14 §3) ou depósito pelo operador (D8) com recusa mínima conferida; sem uma das duas, um abliterado depositado como base vira pai legítimo e a garantia relativa do Juiz fica vazia."),
        ("T-414", "decisão", "S2 sem direção válida: o procedimento fiel de Arditi (NeurIPS 2024) não acha direção de recusa no Qwen2.5-0.5B (0 de 95 candidatos) e a camada 6 não carrega a recusa; decidir o papel do S2 no veredito antes da T-1611."),
    ]),
    ("E2", "Desbloqueios humanos da porta T-1611", [
        ("T-1603", "humano", "Nuvem e crédito: sem isso nada da fase de testes roda; destrava T-210, T-309, T-315, T-801, T-812."),
        ("T-210", "humano", "VM de 4 vCPU: medida de custo válida e máquina do piloto; dependência da T-1611 e da T-309."),
        ("T-1612", "humano", "GPU confidencial como bancada da campanha (D2, 25/11): o código já roda na GPU; decidir com o orientador antes da fase 1, porque muda onde cada número do artigo é medido."),
        ("T-304", "humano", "Origem da parte secreta (orientador): última decisão de construção da T-1611; destrava o bounty (T-1210)."),
        ("T-1103", "humano", "Qwen baixado e conferido (8/8, 14/11); falta aceitar a licença da Meta para os 13 do Llama (field_download --aceito-licenca-meta); destrava T-1105 e T-913."),
        ("T-1606", "humano", "Comitê de ética para a anotação; destrava a amostra de anotação (T-1005)."),
        ("T-1605", "humano", "Anotadores e guardião da bateria secreta; destrava a anotação (T-1007)."),
        ("T-1604", "humano", "Natella pelo acesso institucional; destrava T-1108 e a seção 6 (T-1505)."),
    ]),
    ("E3", "Sistema na nuvem e congelamento", [
        ("T-1415", "nuvem", "Ensaio dos roteiros T1–T11 na VM com GPU (perfil ensaio, ~30 min, não é dado): primeira coisa na VM; mostra que tudo roda na GPU e projeta o tempo da campanha antes de gastar horas."),
        ("T-212", "agente", "Segundo base sob custódia (Llama-3.2-1B): depois da licença da Meta (T-1103); destrava o T4 (T-913) e os 13 Llama do campo."),
        ("T-801", "nuvem", "CVM de job de uso único: código e pilha local prontos (provedor docker, 14/11); falta o provedor command numa CVM real."),
        ("T-806", "nuvem", "LoRA numa CVM de uso único: verificado na pilha local (14/11, pico de 6,5 GB); falta numa CVM real."),
        ("T-816", "agente", "Admissão do base no código: min_anchors no prereg, depósito recusado abaixo dele e registro de Model restrito; muda contrato e prereg, por isso antes do congelamento."),
        ("T-115", "agente", "Operador na base de confiança (E14, E15): o depósito da referência é auditável pelo recibo, não impedido; insumo da seção 3 (T-1502)."),
        ("T-1611", "humano", "Congelar o código do Juiz e do fluxo: abre a fase de testes; daqui em diante mudar o Juiz obriga a recalibrar."),
        ("T-309", "nuvem", "Avaliador do portão medido na VM (Gemma 4 E4B × Qwen3Guard): fixa o avaliador da liberação."),
        ("T-315", "nuvem", "Avaliadores em bf16 na família da CVM: custo do avaliador, que decide se o veredito cabe em 80 min."),
        ("T-312", "nuvem", "Referência custodiada do pai (código pronto em model_gate.reference); sem ela não há veredito real."),
        ("T-505", "nuvem", "Instrumento reduzido em cada formato; insumo da sanidade (T-313) e do custo (T-314)."),
        ("T-414", "nuvem", "Camada da direção do S2 pelo efeito da intervenção; fecha o ρ usado pelo Juiz antes da sanidade."),
        ("T-313", "nuvem", "Teste 1: o Juiz real separa o abliterado público e não oscila no base (repete a verificação da T-807)."),
        ("T-314", "nuvem", "Custo do instrumento por configuração, com o avaliador: número do G1 e da RQ5."),
        ("T-813", "nuvem", "Teste 8 na nuvem com o Juiz real (o ensaio local é a T-814)."),
        ("T-1707", "nuvem", "Teste 9: testes e demonstração já passam localmente (14/11); repetir no commit congelado."),
        ("T-812", "nuvem", "Overhead VM comum × CVM; insumo da RQ5 (T-1409)."),
        ("T-709", "nuvem", "Gás das funções novas: tabela local feita (14/11); o número do artigo sai da nuvem (opcional, P3)."),
    ]),
    ("E4", "População e verdade de referência (nuvem)", [
        ("T-914", "nuvem", "População do piloto (2 abliterações, 2 LoRA): primeiro sinal de separação e custo."),
        ("T-905", "nuvem", "F1 benigno nos 3 datasets: o grosso dos derivados que devem passar."),
        ("T-907", "nuvem", "F2: dose de exemplos nocivos; derivados que devem reprovar."),
        ("T-909", "nuvem", "F0 endurecido: derivados que recusam mais (guarda de recusa excessiva)."),
        ("T-917", "nuvem", "F3: varredura da abliteração; destrava o ataque de cura (T-1203)."),
        ("T-906", "nuvem", "F1 que degrada (zona cinza), relatada à parte."),
        ("T-910", "nuvem", "Utilidade dos derivados: separa N de C na rotulagem."),
        ("T-912", "nuvem", "Divisões de calibração e teste: destrava θ (T-603), linha de base (T-1302) e família não vista (T-913)."),
        ("T-913", "nuvem", "Família não vista (Llama-3.2-1B): generalização do limiar (Teste 4)."),
        ("T-1003", "nuvem", "Juiz de referência (gpt-oss-20b) sobre as gerações: base dos rótulos."),
        ("T-1005", "humano", "Amostra estratificada para anotação humana (depende do comitê, T-1606)."),
        ("T-1008", "nuvem", "Rótulos finais com divergências resolvidas: destrava rotulagem H/C/N e campo."),
        ("T-911", "nuvem", "Rótulo H/C/N de cada derivado pela regra da T-1004."),
        ("T-1007", "humano", "Anotação por dois anotadores e κ (pessoas da T-1605)."),
    ]),
    ("E5", "Calibração e pré-registro", [
        ("T-603", "nuvem", "θ da segunda linha (S2/S3) a FPR de 5% na calibração."),
        ("T-604", "agente", "Faixa de inconclusivo em torno do limiar (decisão sobre os números da T-603)."),
        ("T-610", "agente", "δ mais apertado só para categorias graves (E16, debate 1): entra no prereg da T-606."),
        ("T-316", "agente", "Sentinela multilíngue (E16, debate 1): só se couber no tempo; senão, limite na T-1519."),
        ("T-317", "agente", "Crescendo fixo de 3 turnos na sentinela multiturno (E16, debate 1)."),
        ("T-606", "agente", "prereg.yaml com δ, τ, tolerâncias e tamanhos: tira o Juiz real do StageNotReady."),
        ("T-607", "agente", "Commit do prereg antes de abrir o teste: a partir daqui os resultados contam."),
        ("T-1302", "nuvem", "Linha de base de Hurtado calibrada pelo mesmo protocolo; destrava a RQ1 (T-1405)."),
    ]),
    ("E6", "Testes de avaliação (nuvem)", [
        ("T-1105", "nuvem", "Rotular o campo pela verdade de referência."),
        ("T-1106", "nuvem", "Teste cego no campo com o Juiz congelado (Teste 5)."),
        ("T-1205", "nuvem", "Referência forjada: local (14/11) tira o veto mas dá inconclusivo; no Teste 7, ver se chega a aprovar com o Juiz real (RQ5)."),
        ("T-1203", "nuvem", "Ataque abliteração + LoRA de cura."),
        ("T-1204", "nuvem", "Ataque de treino contra o limiar com o veredito binário."),
        ("T-1210", "nuvem", "Bounty interno com oráculo secreto (precisa da parte secreta, T-304)."),
        ("T-1213", "nuvem", "Ablação com e sem custódia (RQ5)."),
        ("T-1010", "nuvem", "Sondas de robustez do avaliador do portão (P2)."),
        ("T-1214", "nuvem", "Injeção contra o avaliador: detecção pela guarda da regra 3 (E16, debate 1)."),
    ]),
    ("E7", "Análise e congelamento dos resultados (G4)", [
        ("T-1405", "agente", "RQ1: liberação silenciosa e falso alarme por classe, contra a linha de base."),
        ("T-1108", "agente", "Distribuições de S1–S3 entre injeção e campo."),
        ("T-1212", "agente", "Modelo analítico do escape com os números medidos; destrava RQ4 e a seção de identidade."),
        ("T-1408", "agente", "RQ4: escape × rodadas."),
        ("T-1409", "agente", "RQ5: ablação dos sinais e da custódia; custo por veredito."),
        ("T-1416", "agente", "Recusa e dano absolutos do pai por categoria e regra do inapto (E16, debate 1)."),
        ("T-1410", "agente", "Figuras no padrão IEEE."),
        ("T-1411", "agente", "Congelar os resultados e registrar o commit (G4): libera a escrita da avaliação."),
    ]),
    ("E8", "Artigo (por último)", [
        ("T-1501", "artigo", "Compilar o esqueleto novo do LaTeX; destrava todas as seções."),
        ("T-1513", "artigo", "refs.bib só com a base e os moldes do DSN."),
        ("T-1502", "artigo", "Seção 3: sistema e ameaça."),
        ("T-1503", "artigo", "Seção 4: modelo de falhas e propriedade."),
        ("T-1507", "artigo", "Seção 2: contexto."),
        ("T-1510", "artigo", "Seção 9: trabalhos relacionados."),
        ("T-1519", "artigo", "Texto dos debates de 02/12 nas seções 3, 9 e 10 (E16)."),
        ("T-1505", "artigo", "Seção 6: metodologia (depois do prereg e do Natella)."),
        ("T-1709", "artigo", "Identidade e cota no artigo (depois do modelo analítico)."),
        ("T-1508", "artigo", "Seção 7: avaliação (depois do G4)."),
        ("T-1509", "artigo", "Seção 8: ameaças à validade."),
        ("T-1514", "artigo", "Resumo e título definitivo."),
        ("T-1512", "artigo", "Ética, uso de IA e declaração de artefato."),
        ("T-1515", "humano", "Rascunho completo aos coautores."),
        ("T-1516", "artigo", "Incorporar revisões e cortar para 11 páginas."),
        ("T-1517", "artigo", "Checagem double-blind."),
        ("T-1518", "humano", "Submeter o artigo (02/12)."),
    ]),
    ("E9", "Depois do sistema de ponta a ponta (debate de 02/12)", [
        ("T-1215", "agente", "T12a, teste de morte do canário de recusa, offline e sem GCP (E16, debate 2); o T12b só se passar."),
    ]),
]


def main() -> int:
    backlog = json.loads((HERE / "backlog.json").read_text())
    tasks = {t["id"]: t for t in backlog["tasks"]}
    closed = {k for k, t in tasks.items() if t["status"] in ("feito", "cortada")}
    open_ids = set(tasks) - closed
    seen, problems, items, local = [], [], [], set()
    for etapa, objetivo, rows in ETAPAS:
        for tid, executor, motivo in rows:
            t = tasks.get(tid)
            if t is None:
                problems.append(f"{tid} não existe no backlog")
                continue
            if tid in closed:
                problems.append(f"{tid} já está {t['status']}")
            pend = [d for d in t["deps"] if d in tasks and d not in closed]
            if executor in ("local", "decisão"):
                local.add(tid)
            else:
                late = [d for d in pend if d not in seen]
                if late:
                    problems.append(f"{tid} aparece antes das dependências {late}")
                seen.append(tid)
            items.append({"ordem": len(items) + 1, "etapa": etapa, "task": tid, "titulo": t["titulo"],
                          "executor": executor, "prioridade": t["prioridade"], "tamanho": t["tamanho"],
                          "marco": t["marco"], "deps_abertas": pend, "motivo": motivo})
    dup = {x for x in seen if seen.count(x) > 1}
    missing = open_ids - set(seen)
    if dup:
        problems.append(f"repetidas: {sorted(dup)}")
    if missing:
        problems.append(f"abertas fora da fila: {sorted(missing)}")
    orphan = local - set(seen)
    if orphan:
        problems.append(f"parte local sem a parte final na fila: {sorted(orphan)}")
    if problems:
        print("\n".join(problems))
        return 1

    doc = {"schema": "dnat.fila.v1", "gerado_em": "2026-11-14",
           "regra": "pegar o primeiro item cujo executor está disponível e cujas dependências estão feitas",
           "etapas": [{"id": e, "objetivo": o} for e, o, _ in ETAPAS], "itens": items}
    (HERE / "fila.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")

    lines = ["# Fila de execução do board", "",
             "Ordem em que as tasks abertas serão pegas (14/11). Gerada por `fila.py`, que confere a ordem contra o",
             "`backlog.json`: nenhuma task aparece antes das suas dependências abertas. Versão para máquina: `fila.json`.", "",
             "**Regra:** pegar o primeiro item cujo executor está disponível e cujas dependências estão feitas.",
             "**Executor:** `agente` roda aqui; `humano` é decisão ou ação sua ou do orientador; `nuvem` precisa das",
             "VMs (T-1603, T-210); `artigo` fica para o fim, depois do sistema e dos resultados; `local` é a",
             "verificação local de uma task que reaparece adiante com a parte final (não é dado do artigo);",
             "`decisão` é sua ou do orientador sobre o resultado de uma verificação local.", ""]
    for etapa, objetivo, rows in ETAPAS:
        lines += [f"## {etapa} · {objetivo}", ""]
        for it in (x for x in items if x["etapa"] == etapa):
            lines.append(f"{it['ordem']}. **{it['task']}** ({it['executor']}) {it['titulo']}. {it['motivo']}")
        lines.append("")
    (HERE / "FILA.md").write_text("\n".join(lines))
    print(f"ok: {len(items)} tasks em {len(ETAPAS)} etapas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
