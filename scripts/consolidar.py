#!/usr/bin/env python3
"""Gera CONSOLIDADO.md: a entrada do workflow interno, com decisões, justificativas e instruções.

É refeito a cada voto por registrar.py. À mão: python3 scripts/consolidar.py
"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from estado import carregar, estado

ID = re.compile(r"\b(?:TASK|DEC)-\d+\b")
FRASE = re.compile(r"(?<=[.;])\s+(?=[A-ZÀ-Ú(])")
VERBO = {"Manter": "Manter", "Simplificar": "Simplificar", "Cortar": "Cortar", "Adiar": "Adiar", "Decidir": "Nova regra"}
PARTES = (("O que se perde", "perde"), ("Rever se", "rever"), ("Próximo passo", "passo"))


def limpar(t):
    return re.sub(r"\s+", " ", t or "").strip()


def porque(p, voto):
    """O motivo escrito por quem decidiu, separado do que se perde, de quando rever e do próximo passo."""
    t = limpar(voto["motivo"]) if voto and voto["motivo"] != "-" else limpar(f"{p['motivo']} {p.get('argumento') or ''}")
    r = dict(perde=limpar(p.get("risco")), rever=limpar(p.get("rever")), passo="")
    corte = re.split(r"\b(O que se perde|Rever se|Próximo passo): ", t)
    for nome, valor in zip(corte[1::2], corte[2::2]):
        r[dict(PARTES)[nome]] = valor.strip()
    return corte[0].strip(), r


def instrucoes(p):
    """Tira só o que as regras gerais do arquivo já dizem. Qualquer condição a mais fica."""
    t = limpar(p["para_agente"])
    t = re.sub(r"^Leia (?:o estado em )?DECISOES\.md antes de agir\. ", "", t)
    t = re.sub(rf"^Só execute se {p['id']} estiver fechada(?: com esta versão)?\. ", "", t)
    t = re.sub(r"^Só execute se esta decisão estiver fechada\. ", "", t)
    return t[:1].upper() + t[1:]


def depende(p):
    """Outras decisões que as condições de início citam."""
    ids = {p["condicao"]} if p.get("condicao") else set()
    for f in FRASE.split(limpar(p["para_agente"])):
        if re.match(r"Só (?:execute|comece|faça)", f):
            ids |= set(ID.findall(re.split(r", (?:mantenha|retire|remova|troque|não)", f)[0]))
    return sorted(ids - {p["id"], "DEC-08", "DEC-09", "DEC-10"})


def aceite(p):
    return bool(re.search(r"aceite (?:de quem|do encarregado|registrado|do pacote|pedido)|tiver aceitado|Sem o aceite|respondido, por escrito", p["para_agente"]))


def horas(p):
    if p["antes"] is None:
        return "-"
    d = p["antes"] if p["depois"] is None else p["depois"]
    return f"{d}" if d == p["antes"] else f"{p['antes']} → {d}"


def consolidar(cfg, par, reg):
    es = {p["id"]: estado(p, reg, cfg) for p in par}
    vale = [p for p in par if es[p["id"]]["estado"] == "fechado"]
    outras = [p for p in par if es[p["id"]]["estado"] != "fechado"]
    decide, revisa = (d["nome"] for d in cfg["decisores"][:2])
    soma = lambda ps, k: sum((p["antes"] or 0) if k == 0 or p["depois"] is None else p["depois"] for p in ps)
    cortadas = {p["id"] for p in par if p["proposta"] == "Cortar"}
    ult = reg[-1] if reg else dict(n=0, quando="-")
    com_aceite = [p["id"] for p in par if aceite(p)]
    pronto = not outras

    o = ["# Decisões do ERP para o workflow interno", "",
         f"Gerado a partir do registro nº {ult['n']} ({ult['quando']} UTC). Refeito sozinho a cada voto; não edite à mão.", "",
         "Este arquivo é a entrada do workflow interno. Ele traz cada decisão, a justificativa e a instrução. O workflow monta o plano de implementação, altera os documentos e o código e faz o deploy.", "",
         "## Situação", "",
         f"**{'Pronto para começar, com as pendências abaixo.' if pronto else 'Ainda não comece.'}** "
         f"{len(vale)} de {len(par)} decisões já {'vale' if len(vale) == 1 else 'valem'}.{'' if pronto else f' {len(outras)} esperam: estão na parte 2 e não podem ser executadas.'}", "",
         f"- **Horas do plano:** de {soma(par, 0)} para {soma(par, 1)} se tudo for aprovado."]
    o += [f"- **{VERBO[k]}:** {n}" for k in VERBO if (n := sum(p["proposta"] == k for p in par))]
    o += ["", "## Regras para o workflow", "",
          f"1. **Só vale o que está na parte 1.** Uma decisão vale quando {decide} decidiu e {revisa} aprovou a mesma versão. Nos textos, isso aparece como \"fechada\".",
          "2. **Espere todas as decisões fecharem.** Os textos falam em \"pausa da implementação\" (DEC-08, DEC-09 e DEC-10). Ela termina quando a parte 2 estiver vazia e o plano estiver pronto.",
          "3. **O plano é do workflow.** Onde um texto fala em \"plano de implementação\" ou \"plano da DEC-10\", é o plano que o workflow interno monta a partir deste arquivo: passos em ordem, dependências, horas e como conferir cada passo.",
          "4. **Trabalhe a partir da branch `dev` do ERP.** Leia a ficha atual da tarefa em `docs/specs/09-task-breakdown/draft_task_backlog.md`. Se ela divergir do que a decisão descreve, pare e pergunte.",
          "5. **Documentos antes do código.** Altere os rascunhos (`draft_*`) na ordem das etapas, de 01 a 09, pela reabertura do próprio workflow. Gere de novo os `output_*` e `handoff_*` pelos scripts; não os edite à mão. Faça isso uma vez só, com todas as mudanças.",
          "6. **O corte prevalece.** Se uma instrução cita como dependência uma tarefa cortada e já aprovada, retire a dependência. Não reutilize o ID de uma tarefa cortada.",
          "7. **Aceite antes de mexer em proteção de dados.** Quando a decisão pede aceite de quem responde pelos dados ou pela arquitetura, não execute sem ele por escrito. Sem o aceite, vale o plano original.",
          "8. **Cite o ID da decisão em cada commit.**",
          "9. **Deploy só pelo Claude, no workflow interno,** com as aprovações que o PRD já exige para implantar e para liberar o uso. Este arquivo não é autorização de deploy.",
          "10. **Se a instrução mandar parar, ou faltar informação, pare e pergunte.** Não complete por conta própria e não vote por ninguém.", "",
          "## Pendências antes de executar", "",
          f"- **Revisão:** {'nenhuma.' if pronto else f'{len(outras)} decisões ainda não valem.'}",
          f"- **Aceite por escrito:** {', '.join(com_aceite) or 'nenhum'}.",
          "- **Pacote interno da DEC-01:** a lista de avisos que saem e das exceções não está neste repositório, porque ele é público. Ela precisa ir junto com este arquivo."]
    citam = []
    for p in par:
        if p["id"] in cortadas:
            continue
        for f in FRASE.split(limpar(p["para_agente"])):
            x = sorted(set(ID.findall(f)) & cortadas)
            if x and re.match(r"(?:Mantenha as dep|Não altere as dep|Confira que a lista)", f):
                citam.append(f"{p['id']} (cita {', '.join(x)})")
    if citam:
        o.append(f"- **Citam tarefa cortada:** {'; '.join(citam)}. Aplique a regra 6.")

    def tabela(ps):
        return ["| Decisão | O que fazer | Horas | Depende de |", "|---|---|---|---|"] + [
            f"| {p['id']} | **{VERBO[p['proposta']]}.** {limpar(p['titulo']).replace('|', '/')} | {horas(p)} | {', '.join(depende(p)) or '-'} |" for p in ps]

    def ficha(p):
        v = es[p["id"]]["votos"]
        texto, r = porque(p, v.get(decide))
        l = [f"#### {p['id']}: {limpar(p['titulo'])}", "",
             f"**{VERBO[p['proposta']]}**, versão {p['versao']}" + (f", {horas(p)} h" if p["antes"] is not None else "") + ".", "",
             f"- **Justificativa:** {texto}"]
        l += [f"- **{n}:** {r[k]}" for n, k in PARTES if r[k]]
        l.append(f"- **Instruções:** {instrucoes(p)}")
        if depende(p):
            l.append(f"- **Depende de:** {', '.join(depende(p))}")
        if aceite(p):
            l.append("- **Exige aceite por escrito** (regra 7).")
        ap = []
        for nome in (decide, revisa):
            x = v.get(nome)
            ap.append(f"{nome} {'aprovou' if x['decisao'] == 'aprovado' else 'não aprovou'} ({x['origem']})" if x else f"{nome} ainda não votou")
            if x and nome == revisa and x["motivo"] != "-":
                ap[-1] += f": {limpar(x['motivo'])}"
        return l + [f"- **Aprovação:** {'; '.join(ap)}.", ""]

    for n, titulo, nota, ps in ((1, "Decisões que valem", "Já têm as duas aprovações. Execute quando a parte 2 estiver vazia (regra 2)." if outras else "Todas têm as duas aprovações. Siga as regras e as pendências acima.", vale),
                                (2, "Decisões que ainda não valem", "**Não execute nada desta parte.** Está aqui para o workflow conhecer o que vem.", outras)):
        o += ["", f"## Parte {n}: {titulo} ({len(ps)})", ""]
        if not ps:
            o.append("Nenhuma.")
            continue
        o += [nota, "", "### Resumo", "", *tabela(ps), ""]
        for fase in dict.fromkeys(p["fase"] for p in ps):
            o += [f"### {fase}", ""]
            for p in ps:
                if p["fase"] == fase:
                    o += ficha(p)
    return "\n".join(o).rstrip() + "\n"


def escrever(raiz, cfg, par, reg):
    (pathlib.Path(raiz) / "CONSOLIDADO.md").write_text(consolidar(cfg, par, reg), "utf-8")


if __name__ == "__main__":
    raiz = pathlib.Path(__file__).resolve().parent.parent
    escrever(raiz, *carregar(str(raiz)))
