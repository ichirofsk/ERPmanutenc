import json, os, pathlib, shutil, subprocess, sys, tempfile, threading, unittest
R = pathlib.Path(__file__).resolve().parent.parent
T = pathlib.Path(tempfile.mkdtemp())
G = ["git", "-c", "user.name=t", "-c", "user.email=t@t"]
subprocess.run(["git", "init", "-q", "--bare", "-b", "main", T / "remoto"], check=True)
subprocess.run(["git", "clone", "-q", T / "remoto", T / "site"], check=True, capture_output=True)
for f in ("pareceres.json", "DECISOES.md", "config.json"):
    shutil.copy(R / f, T / "site")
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
        o.Condutor().conduzir(["DEC-01"])
        p = next(x for x in json.loads(remoto("pareceres.json")) if x["id"] == "DEC-01")
        self.assertEqual(p["analise"]["sugestao"], "aprovar")
        self.assertNotIn("evidencias", p["analise"])
        md = remoto("DECISOES.md")
        self.assertIn("Análise dos orquestradores (não é voto)", md)
        self.assertEqual(o.carregar(T / "site")[2], [])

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

    def test_5_nova_versao_apaga_analise(self):
        subprocess.run(["git", "-C", T / "site", "pull", "-q"], check=True, capture_output=True)
        processar(T / "site", [dict(number=1, title="[novo] x", body="titulo: T\nproposta: Decidir\nsubstitui: DEC-01\ndefesa: d\nagente: a", author=dict(login="ichirofsk"))])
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
