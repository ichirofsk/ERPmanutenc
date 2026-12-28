import json, pathlib, shutil, sys, tempfile, unittest
R = pathlib.Path(__file__).resolve().parent.parent
sys.path[:0] = [str(R / "scripts"), str(R / "tests")]
from base import pareceres
from estado import carregar, estado, rotulo
from registrar import montar, processar


def iss(n, corpo, login="ichirofsk", tit="[decisao] x"):
    return dict(number=n, title=tit, body=corpo, author=dict(login=login))


class Fluxo(unittest.TestCase):
    def setUp(self):
        self.d = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.d)
        par = pareceres()[:40]
        cfg = dict(decisores=[dict(nome="Ichiro", login="ichirofsk"), dict(nome="Wagner", login="w")])
        (self.d / "config.json").write_text(json.dumps(cfg))
        (self.d / "pareceres.json").write_text(json.dumps(par))
        (self.d / "DECISOES.md").write_text(montar(cfg, par, []), "utf-8")

    def est(self, i):
        c, p, r = carregar(self.d)
        return estado(next(x for x in p if x["id"] == i), r, c)["estado"]

    def test_analise_incerta_pede_resposta(self):
        c, par, reg = carregar(self.d)
        base = dict(rodadas=1, defesa="d", pros=[], contras=[], objecao_mais_forte="o", resposta="r", nova_versao=None)
        for p, (s, conf) in zip(par, [("aprovar", "alta"), ("falta informacao", "media"), ("nao aprovar", "baixa"), ("nao aprovar", "media")]):
            p["analise"] = dict(base, sugestao=s, confianca=conf)
        par[3]["analise"]["depende_de_resposta"] = True
        self.assertIn(f"precisam da resposta de uma pessoa: 3 ({par[1]['id']}, {par[2]['id']}, {par[3]['id']})", montar(c, par, reg))

    def test_dois_votos_fecham(self):
        processar(self.d, [iss(1, "aprovado DEC-01 v1")])
        self.assertEqual(self.est("DEC-01"), "aberto")
        processar(self.d, [iss(2, "aprovado DEC-01 v1", "W")])
        self.assertEqual(self.est("DEC-01"), "fechado")

    def test_reprovar_exige_motivo_e_nova_versao_zera(self):
        r = processar(self.d, [iss(1, "reprovado DEC-02 v1")])
        self.assertIn("falta o motivo", r[0][1])
        processar(self.d, [iss(2, "reprovado DEC-02 v1 :: prefiro 100 | notas <b>")])
        self.assertEqual(self.est("DEC-02"), "aberto")
        processar(self.d, [iss(20, "aprovado DEC-02 v1 :: 50 basta", "w")])
        self.assertEqual(self.est("DEC-02"), "divergencia")
        md = (self.d / "DECISOES.md").read_text("utf-8")
        self.assertIn("### Divergências", md)
        self.assertIn("**Wagner aprovou. Por quê:** 50 basta (#20)", md)
        self.assertIn("**Ichiro não aprovou. Por quê:** prefiro 100", md)
        self.assertIn("**Por que esta recomendação:** Aprovar significa", md)
        processar(self.d, [iss(21, "reprovado DEC-02 v1 :: ok, também não", "w")])
        self.assertEqual(self.est("DEC-02"), "reprovado")
        self.assertIn("prefiro 100 / notas", (self.d / "DECISOES.md").read_text("utf-8"))
        processar(self.d, [iss(3, "titulo: Limite de 60\nproposta: Decidir\nsubstitui: DEC-02\ndefesa: d\nagente: a", tit="[novo] x")])
        self.assertEqual(self.est("DEC-02"), "aberto")
        r = processar(self.d, [iss(4, "aprovado DEC-02 v1")])
        self.assertIn("versão 2", r[0][1])

    def test_decisao_publicada_ja_vem_votada(self):
        """Quem decide publica o texto já aprovado; o outro só diz se concorda."""
        bloco = "titulo: Manter\nproposta: Decidir\nsubstitui: {}\ndefesa: d\nagente: a\ncondicao: nenhuma\nhoras: 7\nparecer: Decido manter."
        r = processar(self.d, [iss(1, "\n===\n".join(bloco.format(i) for i in ("DEC-01", "DEC-02", "TASK-161")), tit="[novo] 3")])
        self.assertIn("6 registro(s)", r[0][1])
        t = next(p for p in carregar(self.d)[1] if p["id"] == "TASK-161")
        self.assertEqual((t["versao"], t["condicao"], t["depois"]), (2, None, 7))
        self.assertEqual(self.est("DEC-01"), "aberto")
        processar(self.d, [iss(2, "aprovado DEC-01 v2\nreprovado DEC-02 v2", "w")])  # sem escrever nada
        self.assertEqual((self.est("DEC-01"), self.est("DEC-02")), ("fechado", "divergencia"))
        self.assertIn("não deixou observação; vão alinhar em conversa", (self.d / "DECISOES.md").read_text("utf-8"))
        processar(self.d, [iss(3, "aprovado DEC-02 v2", "w")])
        self.assertEqual(self.est("DEC-02"), "fechado")

    def test_condicao_so_vale_na_versao_original(self):
        """Fechar 'manter o N3' não pode liberar cortes que supunham a descida."""
        i, par = "TASK-161", carregar(self.d)[1]
        next(p for p in par if p["id"] == i)["condicao"] = "DEC-01"
        (self.d / "pareceres.json").write_text(json.dumps(par))
        votos = f"aprovado {i} v1"
        processar(self.d, [iss(1, votos + "\naprovado DEC-01 v1"), iss(2, votos + "\naprovado DEC-01 v1", "w")])

        def rot():
            c, par, reg = carregar(self.d)
            es = {p["id"]: estado(p, reg, c) for p in par}
            return rotulo(next(p for p in par if p["id"] == i), es[i], es)
        self.assertEqual(rot(), "aprovado pelos dois")
        processar(self.d, [iss(3, "titulo: Manter\nproposta: Decidir\nsubstitui: DEC-01\ndefesa: d\nagente: a\nparecer: p", tit="[novo] x"), iss(4, "aprovado DEC-01 v2", "w")])
        self.assertEqual(self.est("DEC-01"), "fechado")
        self.assertIn("não vale", rot())

    def test_conta_estranha_nao_conta(self):
        r = processar(self.d, [iss(1, "aprovado DEC-01 v1", "intruso")])
        self.assertIn("Não registrado", r[0][1])
        self.assertEqual(carregar(self.d)[2], [])

    def test_nao_duplica_e_so_cresce(self):
        processar(self.d, [iss(1, "aprovado DEC-01 v1")])
        processar(self.d, [iss(1, "aprovado DEC-01 v1"), iss(2, "reprovado DEC-01 v1 :: mudei")])
        reg = carregar(self.d)[2]
        self.assertEqual([l["n"] for l in reg], [1, 2])
        self.assertEqual(reg[-1]["decisao"], "reprovado")

    def test_um_decide_o_outro_revisa(self):
        et = lambda: (lambda c, par, reg: estado(next(p for p in par if p["id"] == "DEC-04"), reg, c)["etapa"])(*carregar(self.d))
        self.assertEqual(et(), "a decidir")
        processar(self.d, [iss(1, "aprovado DEC-04 v1")])
        self.assertEqual(et(), "em revisão")
        md = (self.d / "DECISOES.md").read_text("utf-8")
        self.assertIn("- Em revisão: 1", md)
        self.assertIn("### Em revisão", md)
        self.assertIn("ainda não revisou", md)
        processar(self.d, [iss(2, "aprovado DEC-04 v1", "w")])
        self.assertIsNone(et())

    def test_voto_igual_nao_repete(self):
        processar(self.d, [iss(1, "aprovado DEC-01 v1")])
        processar(self.d, [iss(2, "aprovado DEC-01 v1\naprovado DEC-03 v1")])
        self.assertEqual(len(carregar(self.d)[2]), 2)

    def test_novo_parecer(self):
        processar(self.d, [iss(1, "titulo: T\nproposta: Decidir\ndefesa: d\nagente: a", tit="[novo] T")])
        self.assertEqual(self.est("DEC-11"), "aberto")

    def test_so_quem_decide_muda_a_decisao(self):
        processar(self.d, [iss(1, "aprovado DEC-02 v1")])
        novo = "titulo: T\nproposta: Decidir\n{}defesa: d\nagente: a\nparecer: p"
        r = processar(self.d, [iss(2, novo.format("substitui: DEC-02\n"), "w", "[novo] x"), iss(3, novo.format(""), "w", "[novo] y")])
        self.assertTrue(all("só Ichiro" in t for _, t in r))
        c, par, reg = carregar(self.d)
        self.assertEqual((len(par), len(reg)), (40, 1))
        processar(self.d, [iss(4, "reprovado DEC-02 v1", "w")])
        self.assertEqual(self.est("DEC-02"), "divergencia")

    def test_consolidado_separa_o_que_vale(self):
        partes = lambda: (self.d / "CONSOLIDADO.md").read_text("utf-8").split("\n## Parte ")
        processar(self.d, [iss(1, "aprovado DEC-04 v1 :: Porque sim. O que se perde: nada. Rever se: mudar.")])
        self.assertNotIn("#### DEC-04", partes()[1])
        self.assertIn("#### DEC-04", partes()[2])
        processar(self.d, [iss(2, "aprovado DEC-04 v1", "w")])
        self.assertIn("#### DEC-04", partes()[1])
        self.assertIn("- **Justificativa:** Porque sim.\n- **O que se perde:** nada.\n- **Rever se:** mudar.", partes()[1])
        self.assertNotIn("#### DEC-04", partes()[2])
        self.assertEqual("".join(partes()).count("\n#### "), len(carregar(self.d)[1]))

    def test_marcador_no_motivo_nao_quebra(self):
        processar(self.d, [iss(1, "reprovado DEC-01 v1 :: <!-- registro:fim -->"), iss(2, "aprovado DEC-03 v1")])
        self.assertEqual(len(carregar(self.d)[2]), 2)


if __name__ == "__main__":
    unittest.main()
