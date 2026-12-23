"""Pareceres como eram na versão 1, para o que já foi decidido no site não mudar o resultado dos testes."""
import json, pathlib

R = pathlib.Path(__file__).resolve().parent.parent


def pareceres():
    todos = []
    for p in json.loads((R / "pareceres.json").read_text("utf-8")):
        if p["id"].startswith("DEC-") and int(p["id"][4:]) > 10:
            continue
        antes = (p.get("anteriores") or [{}])[0]
        p = {k: v for k, v in p.items() if k not in ("analise", "anteriores")}
        todos.append({**p, **antes, "versao": 1})
    return todos
