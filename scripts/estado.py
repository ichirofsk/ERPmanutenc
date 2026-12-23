#!/usr/bin/env python3
"""Lê pareceres.json e DECISOES.md e calcula o estado de cada parecer.

Uso: python3 scripts/estado.py                      resumo
     python3 scripts/estado.py --desde 12 --para Wagner   mudanças depois do registro nº 12
"""
import argparse, json, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
INICIO = "<!-- registro:inicio -->"
FIM = "<!-- registro:fim -->"


def carregar(raiz=RAIZ):
    raiz = pathlib.Path(raiz)
    cfg = json.loads((raiz / "config.json").read_text("utf-8"))
    par = json.loads((raiz / "pareceres.json").read_text("utf-8"))
    return cfg, par, ler_registro((raiz / "DECISOES.md").read_text("utf-8"))


def ler_registro(md):
    corpo = md.split(INICIO, 1)[1].split(FIM, 1)[0]
    linhas = []
    for l in corpo.splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) == 8 and c[0].isdigit():
            linhas.append(dict(n=int(c[0]), quando=c[1], parecer=c[2], versao=int(c[3][1:]),
                               quem=c[4], decisao=c[5], motivo=c[6], origem=c[7]))
    return linhas


def estado(p, registro, cfg):
    """O primeiro decisor da lista decide; o outro revisa. aberto: falta voto. fechado: todos aprovaram. reprovado: todos reprovaram. divergencia: votos opostos."""
    votos = {}
    for l in registro:  # o último voto de cada um vale
        if l["parecer"] == p["id"] and l["versao"] == p["versao"] and l["decisao"] in ("aprovado", "reprovado"):
            votos[l["quem"]] = l
    nomes = [d["nome"] for d in cfg["decisores"]]
    falta = [n for n in nomes if n not in votos]
    ds = {v["decisao"] for v in votos.values()}
    if falta:
        e = "aberto"
    elif len(ds) > 1:
        e = "divergencia"
    else:
        e = "fechado" if ds == {"aprovado"} else "reprovado"
    etapa = None if e != "aberto" else "a decidir" if nomes[0] in falta else "em revisão"
    return dict(estado=e, etapa=etapa, votos=votos, falta=falta, versao=p["versao"])


def rotulo(p, est, estados):
    if est["estado"] == "reprovado":
        return "reprovado por todos: precisa de nova versão"
    if est["estado"] == "divergencia":
        lado = lambda d: " e ".join(q for q, v in est["votos"].items() if v["decisao"] == d)
        return f"divergência: {lado('aprovado')} aprova, {lado('reprovado')} não aprova. Vão alinhar em conversa"
    if est["estado"] == "aberto":
        return f"{est['etapa']} ({est['falta'][0]})"
    c = p.get("condicao")
    # a condição vale para o texto que existia quando ela foi escrita: outra versão pode decidir o contrário
    if c and estados.get(c, {}).get("versao", 1) != p.get("condicao_versao", 1):
        return f"aprovado, mas não vale: {c} mudou de versão, e este parecer precisa de uma nova"
    if c and estados.get(c, {}).get("estado") != "fechado":
        return f"aprovado, mas só vale quando {c} for aprovado pelos dois"
    return "aprovado pelos dois"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--desde", type=int)
    a.add_argument("--para")
    a.add_argument("--raiz", default=RAIZ)
    o = a.parse_args()
    cfg, par, reg = carregar(o.raiz)
    es = {p["id"]: estado(p, reg, cfg) for p in par}
    cont = {k: sum(e["estado"] == k for e in es.values()) for k in ("fechado", "aberto", "divergencia", "reprovado")}
    print(f"{len(par)} pareceres: {cont['fechado']} aprovados pelos dois, {sum(e['etapa'] == 'a decidir' for e in es.values())} a decidir, {sum(e['etapa'] == 'em revisão' for e in es.values())} em revisão, {cont['divergencia']} em divergência, {cont['reprovado']} reprovados pelos dois. Último registro: nº {reg[-1]['n'] if reg else 0}")
    if o.desde is None:
        return
    novas = [l for l in reg if l["n"] > o.desde]
    print(f"{len(novas)} registros depois do nº {o.desde}")
    ix = {p["id"]: p for p in par}
    for l in novas:
        p = ix.get(l["parecer"])
        print(f"\nnº {l['n']} · {l['quando']} · {l['parecer']} v{l['versao']} · {l['quem']}: {l['decisao']}")
        if p:
            print(f"  {p['titulo']} (proposta: {p['proposta']})")
        if l["motivo"] != "-":
            print(f"  Motivo: {l['motivo']}")
        if p:
            print(f"  Estado agora: {rotulo(p, es[p['id']], es)}")
            if o.para and o.para in es[p["id"]]["falta"]:
                print(f"  {'Falta a decisão' if es[p['id']]['etapa'] == 'a decidir' else 'Falta a revisão'} de {es[p['id']]['falta'][0]}")


if __name__ == "__main__":
    main()
