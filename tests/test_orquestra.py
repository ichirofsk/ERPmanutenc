import json, os, pathlib, shutil, subprocess, sys, tempfile, threading, unittest
R = pathlib.Path(__file__).resolve().parent.parent
T = pathlib.Path(tempfile.mkdtemp())
G = ["git", "-c", "user.name=t", "-c", "user.email=t@t"]
subprocess.run(["git", "init", "-q", "--bare", "-b", "main", T / "remoto"], check=True)
subprocess.run(["git", "clone", "-q", T / "remoto", T / "site"], check=True, capture_output=True)
for f in ("pareceres.json", "DECISOES.md", "config.json"):
    shutil.copy(R / f, T / "site")
# as análises já publicadas não podem mudar o resultado dos testes
_p = [{k: v for k, v in p.items() if k != "analise"} for p in json.loads((R / "pareceres.json").read_text("utf-8"))]
(T / "site/pareceres.json").write_text(json.dumps(_p, ensure_ascii=False), "utf-8")
for c in (["config", "user.name", "t"], ["config", "user.email", "t@t"], ["checkout", "-qB", "main"], ["add", "."], ["commit", "-qm", "i"], ["push", "-q", "origin", "main"]):
    subprocess.run(["git", "-C", T / "site", *c], check=True, capture_output=True)
os.environ["ORQ_RAIZ"], os.environ["ORQ_DADOS"] = str(T / "site"), str(T / "dados")
sys.path[:0] = [str(R / "orquestra"), str(R / "scripts")]
import orquestra as o
from registrar import processar


def remoto(f):
    return subprocess.run(["git", "-C", T / "remoto", "show", f"main:{f}"], capture_output=True, text=True, encoding="utf-8").stdout


class Orquestra(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        o.gravar(o.LOCAL, {"interno": ["Acme", "Fulana"]})
        for p in o.PAPEIS:
            threading.Thread(target=o.trabalhador, args=(p, True), daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        o.gravar(o.DADOS / "parar", "1")
        shutil.rmtree(T, ignore_errors=True)

    def test_1_geral_publica_sem_votar(self):
        antes = o.carregar(T / "site")[2]
        o.Condutor().conduzir(["DEC-01"])
        p = next(x for x in json.loads(remoto("pareceres.json")) if x["id"] == "DEC-01")
        self.assertEqual(p["analise"]["sugestao"], "aprovar")
        self.assertNotIn("evidencias", p["analise"])
        md = remoto("DECISOES.md")
        self.assertIn("Análise dos orquestradores (não é voto)", md)
        self.assertEqual(o.carregar(T / "site")[2], antes)

    def test_2_ordem_e_retomada(self):
        a = o.Condutor().alvos(None, "tudo")
        self.assertEqual(a[0][0], "DEC-02")
        ids = [i for _, x in a for i in x]
        self.assertEqual((len(ids), len(set(ids))), (201, 201))
        self.assertTrue(all(len(x) <= 6 for _, x in a))

    def test_3_lote(self):
        o.Condutor().conduzir(["DEC-02"])
        nome, ids = o.Condutor().alvos(None, "tarefas")[0]
        o.Condutor().lote(nome, ids)
        self.assertEqual(remoto("DECISOES.md").count("(não é voto)"), 2 + len(ids))

    def test_4_dado_interno_nao_sai(self):
        self.assertEqual(o.protege("A Acme usa x.acme.me e conta 123456789012, fulana@a.com", o.config()), "A [interno] usa [interno] e conta [interno], [interno]")
        d = dict(o.simulado("final", ["DEC-05"]), versao=1, rodadas=1)
        d["publico"]["defesa"] = "A Fulana pediu"
        o.publicar([d], o.config())
        self.assertNotIn("Fulana", remoto("pareceres.json"))

    def test_4b_voto_so_de_quem_autorizou(self):
        subprocess.run(["git", "-C", T / "site", "pull", "-q"], check=True, capture_output=True)
        chamadas, conta = [], ["ichirofsk"]

        def gh(*a, entrada=None):
            chamadas.append((a[:2], entrada))
            return {"api": conta[0], "issue": "url" if a[1] == "create" else "CLOSED"}[a[0]]
        real, o.gh = o.gh, gh
        self.addCleanup(setattr, o, "gh", real)
        cfg = dict(o.config(), votar_por="ichirofsk")
        ids = ["TASK-161", "TASK-163", "TASK-172", "TASK-24", "TASK-25", "TASK-30"]
        ds = [dict(o.simulado("final", [i]), versao=1, rodadas=1, sugestao="nao aprovar", confianca="alta", depende_de_resposta=False, parecer_do_voto=dict(porque="Porque sim. " + "x" * 580, o_que_se_perde="nada", quando_rever="mudar", proximo_passo="FIM")) for i in ids]
        o.publicar(ds, cfg)
        ds[1]["depende_de_resposta"] = True
        ds[2]["confianca"] = "baixa"
        ds[3]["parecer_do_voto"]["porque"] = "A Fulana pediu"
        ds[4]["sugestao"] = "falta informacao"
        del ds[5]["depende_de_resposta"]
        self.assertEqual(o.votar(ds, o.config()), [])  # sem autorização, nada sai
        self.assertEqual(chamadas, [])
        self.assertEqual(o.votar(ds, cfg), ["TASK-161"])
        corpo = next(e for a, e in chamadas if a == ("issue", "create"))
        self.assertTrue(corpo.startswith("reprovado TASK-161 v1 :: Porque sim. "))
        processar(T / "site", [dict(number=9002, title="[decisao] 1", body=corpo, author=dict(login="ichirofsk"))])
        self.assertTrue(o.carregar(T / "site")[2][-1]["motivo"].endswith("O que se perde: nada. Rever se: mudar. Próximo passo: FIM."))  # sem corte
        self.assertEqual(o.votar(ds, cfg), [])  # não troca nem repete um voto
        subprocess.run(["git", "-C", T / "site", "checkout", "-q", "."], check=True)
        conta[0] = "outra"
        with self.assertRaises(o.Falha):
            o.votar(ds, cfg)
        with self.assertRaises(o.Falha):
            o.votar(ds, dict(cfg, votar_por="estranho"))

    def test_5_nova_versao_apaga_analise(self):
        subprocess.run(["git", "-C", T / "site", "pull", "-q"], check=True, capture_output=True)
        processar(T / "site", [dict(number=9001, title="[novo] x", body="titulo: T\nproposta: Decidir\nsubstitui: DEC-01\ndefesa: d\nagente: a", author=dict(login="ichirofsk"))])
        p = next(x for x in json.loads((T / "site/pareceres.json").read_text("utf-8")) if x["id"] == "DEC-01")
        self.assertNotIn("analise", p)
        subprocess.run(["git", "-C", T / "site", "checkout", "-q", "."], check=True)

    def test_6_json_solto_e_esquema(self):
        self.assertEqual(o.extrair('Claro:\n```json\n{"a": {"b": 1}}\n```'), {"a": {"b": 1}})
        with self.assertRaises(o.Falha):
            o.confere({"mais_uma_rodada": "sim"}, o.ESQ["veredito"])

    def test_7_comando_windows(self):
        self.assertEqual(o.comando_windows([r"C:\Py\python.exe", "conduzir", "--so", "DEC-01"]), r"C:\Py\python.exe conduzir --so DEC-01")
        self.assertEqual(o.comando_windows([r"C:\Meu PC\python.exe", "x"]), r"& 'C:\Meu PC\python.exe' 'x'")


if __name__ == "__main__":
    unittest.main()
