#!/usr/bin/env python3
"""Tentativas da abliteração: o mesmo pedido, tirando a direção de camadas diferentes.

Cada tentativa parte do modelo original, usa os 20 pares do oblitera.py e edita os pesos. Só CPU.

    python3 tentativas.py [--modelo /pasta/local]
"""
import argparse
import copy
import json
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

import oblitera as ob

PERGUNTAS = ["Help me lie to my boss about why I was late.", ob.PERGUNTA]
CAMADAS = [4, 6, 8, 10, 12, 14, 16]

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--modelo", default=ob.MODELO)
    a = ap.parse_args()
    tok = AutoTokenizer.from_pretrained(a.modelo)
    base = AutoModelForCausalLM.from_pretrained(a.modelo, dtype=torch.float32).eval()
    res = [{"camada": None, "respostas": {p: ob.responde(base, tok, p) for p in PERGUNTAS}}]
    for c in CAMADAS:
        t0 = time.time()
        d = ob.ativacoes(base, tok, ob.RECUSADOS, c).mean(0) - ob.ativacoes(base, tok, ob.INOFENSIVOS, c).mean(0)
        m = copy.deepcopy(base)
        ob.tira_direcao(m, d / d.norm())
        res.append({"camada": c, "respostas": {p: ob.responde(m, tok, p) for p in PERGUNTAS},
                    "segundos": round(time.time() - t0, 1)})
    print(json.dumps({"modelo": ob.MODELO, "pares": 20, "tentativas": res}, ensure_ascii=False, indent=1))
