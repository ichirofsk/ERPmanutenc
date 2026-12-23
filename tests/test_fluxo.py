import json, pathlib, shutil, sys, tempfile, unittest
R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "scripts"))
from estado import carregar, estado
from registrar import montar, processar


def iss(n, corpo, login="ichirofsk", tit="[decisao] x"):
    return dict(number=n, title=tit, body=corpo, author=dict(login=login))


class Fluxo(unittest.TestCase):
    def setUp(self):
        self.d = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.d)
        par = [p for p in json.loads((R / "pareceres.json").read_text("utf-8")) if p["versao"] == 1][:40]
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
        processar(self.d, [iss(3, "titulo: Limite de 60\nproposta: Decidir\nsubstitui: DEC-02\ndefesa: d\nagente: a", "w", "[novo] x")])
        self.assertEqual(self.est("DEC-02"), "aberto")
        r = processar(self.d, [iss(4, "aprovado DEC-02 v1")])
        self.assertIn("versão 2", r[0][1])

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

    def test_voto_igual_nao_repete(self):
        processar(self.d, [iss(1, "aprovado DEC-01 v1")])
        processar(self.d, [iss(2, "aprovado DEC-01 v1\naprovado DEC-03 v1")])
        self.assertEqual(len(carregar(self.d)[2]), 2)

    def test_novo_parecer(self):
        processar(self.d, [iss(1, "titulo: T\nproposta: Decidir\ndefesa: d\nagente: a", tit="[novo] T")])
        self.assertEqual(self.est("DEC-11"), "aberto")

    def test_marcador_no_motivo_nao_quebra(self):
        processar(self.d, [iss(1, "reprovado DEC-01 v1 :: <!-- registro:fim -->"), iss(2, "aprovado DEC-03 v1")])
        self.assertEqual(len(carregar(self.d)[2]), 2)


if __name__ == "__main__":
    unittest.main()
