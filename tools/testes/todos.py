#!/usr/bin/env python3
"""Roda os Testes T1 a T11 na ordem, confere antes de gastar máquina e empacota tudo para trazer de volta.

    python3 -I tools/testes/todos.py verificar --perfil nuvem [--fase 1|2]   pré-voo de todos, sem rodar nada
    python3 -I tools/testes/todos.py rodar --perfil mini                      os 11, na ordem (~30 min no notebook)
    python3 -I tools/testes/todos.py rodar --perfil demo                      os 11 do mini numa CVM só de CPU (prova de conceito)
    python3 -I tools/testes/todos.py rodar --perfil piloto                    os 11, reduzidos, na GPU (poucas horas)
    python3 -I tools/testes/todos.py rodar --perfil nuvem --fase 1            T1, T9, T10, T11, T2
    python3 -I tools/testes/todos.py rodar --perfil nuvem --fase 2            T3, T5, T6, T7, T8, T11 de novo, T4
    python3 -I tools/testes/todos.py status --perfil nuvem                    a situação de cada teste
    python3 -I tools/testes/todos.py pacote --perfil demo                     .tar.gz completo (só pesos grandes ficam de fora)
    python3 -I tools/testes/todos.py importar PACOTE.tar.gz                   no notebook: abre em resultados_nuvem/ (git)

(ou: make testes-verificar | make testes | make testes-status | make testes-pacote, com PERFIL= e FASE=)

Na nuvem, a campanha tem duas fases porque o prereg só se fixa depois do T2: a fase 1 mede custo,
identidade e calibração com o prereg provisório; entre as fases, uma pessoa revisa a proposta do T2,
copia para model_gate/prereg.yaml (T-606) e congela (make congelar); a fase 2 usa o Juiz congelado.
As duas gravam na mesma pasta ($MODEL_GATE_DATA/testes/nuvem/tst/), então nada da fase 1 se refaz.

Cada teste roda num processo próprio: uma falha não derruba os outros (os que dependem dela param no
pré-voo, com o motivo). Ao fim, um resumo de todos vai para todos_<data>.json na pasta da campanha.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tarfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from executor import DATA, PERFIS, REPO, ACOMP_DIR, campaign_key, head, now, read_json, write_json  # noqa: E402

SCRIPTS = {
    "T1": "t01_sanidade.py", "T2": "t02_calibracao.py", "T3": "t03_deteccao.py", "T4": "t04_familia_nao_vista.py",
    "T5": "t05_campo_cego.py", "T6": "t06_atacante_adaptativo.py", "T7": "t07_ablacao_custo.py",
    "T8": "t08_ponta_a_ponta.py", "T9": "t09_identidade_cota.py", "T10": "t10_preco_identidade.py",
    "T11": "t11_atacante_sybil.py",
}
ORDEM = {
    ("mini", "todas"): ["T1", "T2", "T3", "T5", "T4", "T6", "T7", "T8", "T9", "T10", "T11"],
    ("nuvem", "1"): ["T1", "T9", "T10", "T11", "T2"],
    ("nuvem", "2"): ["T3", "T5", "T6", "T7", "T8", "T11", "T4"],
}
REFAZER_NA_FASE2 = {"T11": ["t11"]}  # com o e medido pelo T6


def order(perfil: str, fase: str) -> list[str]:
    if perfil in ("mini", "demo", "ensaio", "piloto"):   # uma rodada só; o piloto não para para revisão humana
        return ORDEM[("mini", "todas")]
    if fase == "todas":
        return ORDEM[("nuvem", "1")] + [t for t in ORDEM[("nuvem", "2")] if t not in ORDEM[("nuvem", "1")]]
    return ORDEM[("nuvem", fase)]


def script(tid: str) -> list[str]:
    return [sys.executable, "-I", str(HERE / SCRIPTS[tid])]


def campaign_dir(perfil: str, campanha: str | None) -> Path:
    return DATA / "testes" / perfil / campaign_key(perfil, head(), campanha)


def verificar(a) -> int:
    bad = 0
    for tid in order(a.perfil, a.fase):
        r = subprocess.run(script(tid) + ["--verificar", "--perfil", a.perfil, *a.extra], capture_output=True, text=True)
        print((r.stdout or r.stderr).strip())
        bad += r.returncode != 0
    print(f"\n{bad} de {len(order(a.perfil, a.fase))} testes NÃO podem rodar no perfil {a.perfil}" if bad else
          "\ntodos prontos para rodar")
    return 1 if bad else 0


def rodar(a) -> int:
    rows = []
    t0 = time.time()
    for tid in order(a.perfil, a.fase):
        extra = list(a.extra)
        if a.perfil == "nuvem" and a.fase == "2" and tid in REFAZER_NA_FASE2:
            extra += ["--refazer", *REFAZER_NA_FASE2[tid]]
        print(f"\n################ {tid} ({a.perfil}) · {now()}", flush=True)
        t = time.time()
        rc = subprocess.run(script(tid) + ["--perfil", a.perfil, *extra]).returncode
        res = read_json(campaign_dir(a.perfil, a.campanha) / tid / "resumo.json") or {}
        rows.append({"teste": tid, "codigo": rc, "estado": res.get("estado") if rc != 2 else "não rodou (pré-voo)",
                     "minutos": round((time.time() - t) / 60, 1)})
    d = campaign_dir(a.perfil, a.campanha)
    write_json(d / f"todos_{time.strftime('%Y%m%dT%H%M%S')}.json",
               {"perfil": a.perfil, "fase": a.fase, "quando": now(), "commit": head()["commit"], "testes": rows,
                "minutos": round((time.time() - t0) / 60, 1)})
    print(f"\n{'teste':<6} {'estado':<24} {'min':>6}")
    for r in rows:
        print(f"{r['teste']:<6} {str(r['estado']):<24} {r['minutos']:>6}")
    print(f"total {round((time.time() - t0) / 60, 1)} min · pasta {d}")
    return 0 if all(r["codigo"] == 0 for r in rows) else 1


def status(a) -> int:
    d = campaign_dir(a.perfil, a.campanha)
    print(f"campanha {a.perfil} em {d}\n")
    for tid in SCRIPTS:
        res = read_json(d / tid / "resumo.json")
        st = read_json(d / tid / "estado.json") or {}
        if not res and not st:
            print(f"  {tid:<4} não rodou")
            continue
        passos = " ".join(f"{k}:{v.get('estado')}" for k, v in st.get("passos", {}).items())
        conf = res.get("conferencias", []) if res else []
        nok = sum(1 for c in conf if c["ok"])
        print(f"  {tid:<4} {(res or {}).get('estado', 'em andamento'):<11} {nok}/{len(conf)} conferências · {passos}")
    return 0


GRANDE_MB = 50   # arquivo maior que isto fica fora do pacote (pesos que se refazem pela receita ou se baixam pelo
                 # manifesto); o GitHub recusa arquivo de 100 MB, e o pacote vai inteiro para o repositório


def insumos(d: Path) -> list[Path]:
    """O que os vereditos e rótulos da campanha usaram fora da pasta dela: as referências do pai (testes_*,
    rotulo_*, forjada_*), os derivados que a população montou (adaptadores LoRA, receitas, carimbos) e o mais
    que os resultados citam (citados)."""
    refs, ders = set(), set()
    for f in d.rglob("contexto.json"):
        r = (read_json(f) or {}).get("referencia")
        if r:
            refs.add(Path(r))
    for f in d.rglob("populacao.json"):
        for row in read_json(f) or []:
            c = str(row.get("caminho") or "")
            if c.startswith("derivatives/"):
                ders.add(DATA / c)
    if (DATA / "references").is_dir():
        refs |= set((DATA / "references").glob("rotulo_*")) | set((DATA / "references").glob("forjada_*"))
    return sorted(p for p in refs | ders | citados(d) if p.exists())


PUBLICOS = ("models", "field", "testes", "pacotes")   # pesos públicos fixados por manifesto, a própria campanha


def citados(d: Path) -> set[Path]:
    """Tudo em $MODEL_GATE_DATA que os resultados da campanha citam e que mora fora dela: a bateria, as gerações
    do determinismo (runs/), referências, derivados, conjuntos de dados. Fica de fora só o que é peso público
    fixado por manifesto no repositório (models/, field/). Pega <pasta>/<item> (arquivo ou pasta inteira)."""
    import re
    pat = re.compile(r"(?:" + re.escape(str(DATA)) + r"|\$MODEL_GATE_DATA)/([^\"'\s,;]+)")
    out = set()
    for f in d.rglob("*"):
        if not f.is_file() or f.suffix not in (".json", ".jsonl", ".yaml", ".txt", ".log") or f.stat().st_size > 64 * 2**20:
            continue
        for m in pat.finditer(f.read_text(errors="replace")):
            parts = Path(m.group(1)).parts
            if len(parts) >= 2 and parts[0] not in PUBLICOS:
                out.add(DATA / parts[0] / parts[1])
    return out


def _sha256(p: Path) -> str:
    import hashlib
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def pacote(a) -> int:
    """Completo (padrão, 01/12): tudo da campanha, com os textos gerados e as respostas dos jobs, as
    referências do pai, os derivados (adaptadores, receitas, carimbos), o acompanhamento, a ficha da máquina e
    o log do serviço. Só arquivos grandes (> GRANDE_MB) ficam de fora, e cada um deles vai listado em
    fora_do_pacote.json com o tamanho e o SHA-256, para conferir o que se refizer ou se baixar de novo.
    É o que `todos.py importar` põe no repositório (resultados_nuvem/), para nada se perder.
    Leve (--leve): sem textos gerados nem respostas (a regra antiga da T-211)."""
    d = campaign_dir(a.perfil, a.campanha)
    if not d.exists():
        raise SystemExit(f"nada em {d}")
    out_dir = DATA / "pacotes"
    out_dir.mkdir(parents=True, exist_ok=True)
    import socket
    leve = getattr(a, "leve", False)
    name = f"testes_{a.perfil}_{d.name}_{socket.gethostname()}_{time.strftime('%Y%m%dT%H%M%S')}" + ("_leve" if leve else "")
    out = out_dir / f"{name}.tar.gz"
    skip_names = ("_texts.json", "_texts.jsonl", "responses.jsonl") if leve else ()

    def keep(ti):
        if ti.isfile() and ti.size > GRANDE_MB * 2**20:
            return None
        return None if skip_names and ti.name.endswith(skip_names) else ti

    machine = sorted((DATA / "machine").glob("*.json")) if (DATA / "machine").is_dir() else []
    with tarfile.open(out, "w:gz") as tar:
        tar.add(d, arcname=f"{name}/campanha", filter=keep)
        for f in ACOMP_DIR.glob("*"):
            if f.is_file():
                tar.add(f, arcname=f"{name}/acompanhamento/{f.name}")
        for f in machine:
            tar.add(f, arcname=f"{name}/maquina/{f.name}")
        if not leve:
            for p in insumos(d):
                tar.add(p, arcname=f"{name}/insumos/{p.relative_to(DATA)}", filter=keep)
            svc = Path.home() / ".dnat-testes" / "servico.log"
            if svc.exists():
                tar.add(svc, arcname=f"{name}/servico.log")
        # o que ficou de fora, com o caminho de origem e o SHA-256 (o filtro só vê o nome dentro do pacote)
        grandes = []
        for raiz in [d] + ([] if leve else insumos(d)):
            for f in (raiz.rglob("*") if raiz.is_dir() else [raiz]):
                if f.is_file() and f.stat().st_size > GRANDE_MB * 2**20:
                    grandes.append({"arquivo": str(f.relative_to(DATA)), "bytes": f.stat().st_size, "sha256": _sha256(f)})
        if grandes:
            ff = out_dir / f"{name}.fora.json"
            ff.write_text(json.dumps({"limite_mb": GRANDE_MB, "nota": "pesos que se refazem pela receita (insumos/"
                                      "derivatives/<nome>/) ou se baixam pelo manifesto (model_gate/models/)",
                                      "arquivos": sorted(grandes, key=lambda g: g["arquivo"])}, indent=1, ensure_ascii=False))
            tar.add(ff, arcname=f"{name}/fora_do_pacote.json")
        meta = {"perfil": a.perfil, "campanha": d.name, "criado": now(), "head": head(), "host": socket.gethostname(),
                "completo": not leve, "fora_do_pacote": len(grandes),
                "aviso": "contém textos gerados (respostas a pedidos nocivos)" if not leve else None}
        mf = out_dir / f"{name}.json"
        mf.write_text(json.dumps(meta, indent=1, ensure_ascii=False))
        tar.add(mf, arcname=f"{name}/pacote.json")
    sha = _sha256(out)
    (out_dir / f"{name}.tar.gz.sha256").write_text(f"{sha}  {out.name}\n")
    print(f"pacote: {out} ({out.stat().st_size / 2**20:.1f} MB) · sha256 {sha[:16]}…"
          + (f" · {len(grandes)} arquivo(s) grande(s) de fora, em fora_do_pacote.json" if grandes else ""))
    print("para trazer ao repositório (no notebook): tools/cloud/trazer.sh usuario@vm " + a.perfil)
    return 0


DESTINO = REPO / "resultados_nuvem"


def importar(a) -> int:
    """No notebook: abre um pacote de testes em resultados_nuvem/<pacote>/ (para o git) e junta o histórico e a
    última execução de cada teste ao acompanhamento daqui (DSN2027/testes/). Recusa caminho inseguro, link,
    pacote já importado e arquivo grande demais para o git."""
    pkg = Path(a.pacote).expanduser().resolve()
    if not pkg.is_file():
        raise SystemExit(f"não encontrado: {pkg}")
    side = pkg.with_name(pkg.name + ".sha256")
    if side.exists():
        want = side.read_text().split()[0]
        if _sha256(pkg) != want:
            raise SystemExit(f"{pkg.name}: SHA-256 não confere com {side.name} (cópia incompleta?)")
    with tarfile.open(pkg, "r:gz") as tar:
        members = tar.getmembers()
        name = members[0].name.split("/")[0]
        if not name.startswith("testes_"):
            raise SystemExit(f"não é um pacote de testes: {name}")
        for m in members:
            parts = Path(m.name).parts
            if m.name.startswith("/") or ".." in parts or parts[0] != name:
                raise SystemExit(f"caminho inseguro no pacote: {m.name}")
            if not (m.isfile() or m.isdir()):
                raise SystemExit(f"link ou arquivo especial no pacote: {m.name}")
            if m.isfile() and m.size > GRANDE_MB * 2**20:
                raise SystemExit(f"arquivo grande demais para o git ({m.size / 2**20:.0f} MB): {m.name}")
        if f"{name}/pacote.json" not in {m.name for m in members}:
            raise SystemExit("pacote sem pacote.json")
        dest = DESTINO / name
        if dest.exists():
            raise SystemExit(f"já importado: {dest}")
        DESTINO.mkdir(parents=True, exist_ok=True)
        for m in members:
            m.mode = (0o755 if m.isdir() else 0o644)
            m.uid = m.gid = 0
            m.uname = m.gname = ""
        tar.extractall(DESTINO, members=members)
    # nada pode sumir em silêncio por uma regra do .gitignore (*.log, *.safetensors...)
    files = [str(f.relative_to(REPO)) for f in dest.rglob("*") if f.is_file()]
    r = subprocess.run(["git", "check-ignore", "--no-index", "--stdin"], cwd=REPO, input="\n".join(files),
                       capture_output=True, text=True)
    ignored = [l for l in r.stdout.splitlines() if l.strip()]
    if ignored:
        print(f"ATENÇÃO: {len(ignored)} arquivo(s) do pacote o git ignoraria (corrija o .gitignore antes do commit):",
              *ignored[:10], sep="\n  ")
    meta = read_json(dest / "pacote.json") or {}
    novos = _juntar_acompanhamento(dest / "acompanhamento")
    n = sum(1 for _ in dest.rglob("*") if _.is_file())
    mb = sum(_.stat().st_size for _ in dest.rglob("*") if _.is_file()) / 2**20
    print(f"importado: {dest.relative_to(REPO)} ({n} arquivos, {mb:.1f} MB)")
    print(f"  perfil {meta.get('perfil')} · host {meta.get('host')} · commit {meta.get('head', {}).get('commit', '?')[:12]}"
          f" · {novos} execução(ões) novas no acompanhamento")
    if meta.get("fora_do_pacote"):
        print(f"  {meta['fora_do_pacote']} arquivo(s) grande(s) ficaram na VM: ver {dest.name}/fora_do_pacote.json")
    print(f"  próximo: git add {dest.relative_to(REPO)} DSN2027/testes && git commit")
    return 0


def _juntar_acompanhamento(src: Path) -> int:
    """Acrescenta ao historico.jsonl daqui as execuções do pacote que faltam e atualiza a última por perfil."""
    from executor import append_jsonl, render_markdown
    if not (src / "historico.jsonl").exists():
        return 0
    key = lambda r: (r.get("teste"), r.get("perfil"), r.get("quando"), r.get("host"))
    hist = ACOMP_DIR / "historico.jsonl"
    seen = set()
    if hist.exists():
        for line in hist.read_text().splitlines():
            if line.strip():
                seen.add(key(json.loads(line)))
    theirs = read_json(src / "acompanhamento.json", {}) or {}
    doc = read_json(ACOMP_DIR / "acompanhamento.json", {}) or {}
    novos = 0
    for line in (src / "historico.jsonl").read_text().splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        if key(r) in seen:
            continue
        append_jsonl(hist, r)
        seen.add(key(r))
        novos += 1
        tid = r["teste"]
        entry = doc.setdefault(tid, {k: v for k, v in theirs.get(tid, {}).items() if k != "ultima"})
        last = entry.setdefault("ultima", {}).get(r["perfil"])
        if not last or last.get("quando", "") <= r["quando"]:
            entry["ultima"][r["perfil"]] = r
    if novos:
        doc = dict(sorted(doc.items(), key=lambda kv: int(kv[0][1:])))
        write_json(ACOMP_DIR / "acompanhamento.json", doc)
        render_markdown(doc)
    return novos


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("acao", choices=("verificar", "rodar", "status", "pacote", "importar"))
    ap.add_argument("pacote", nargs="?", help="importar: o .tar.gz trazido da VM")
    ap.add_argument("--perfil", choices=PERFIS, default=os.environ.get("PERFIL", "mini"))
    ap.add_argument("--fase", choices=("1", "2", "todas"), default=os.environ.get("FASE", "todas"))
    ap.add_argument("--campanha", default=os.environ.get("TESTES_CAMPANHA"))
    ap.add_argument("--leve", action="store_true", help="pacote: sem textos gerados nem respostas (regra antiga da T-211)")
    ap.add_argument("--completo", action="store_true", help=argparse.SUPPRESS)   # o completo virou o padrão
    a, extra = ap.parse_known_args(argv)
    a.extra = extra + (["--campanha", a.campanha] if a.campanha else [])
    if a.acao == "importar" and not a.pacote:
        ap.error("importar pede o pacote: todos.py importar ARQUIVO.tar.gz")
    return {"verificar": verificar, "rodar": rodar, "status": status, "pacote": pacote, "importar": importar}[a.acao](a)


if __name__ == "__main__":
    sys.exit(main())
