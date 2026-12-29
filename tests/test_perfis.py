import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestPerfis(unittest.TestCase):
    def test_agentes_codex(self):
        arquivos = sorted((ROOT / ".codex" / "agents").glob("*.toml"))
        self.assertEqual(len(arquivos), 8, "Confira se .codex/agents foi extraído.")
        nomes = set()
        for perfil in arquivos:
            with self.subTest(perfil=perfil.name):
                with perfil.open("rb") as f:
                    agente = tomllib.load(f)
                self.assertEqual(perfil.stem, agente["name"])
                self.assertTrue(agente["description"].strip())
                self.assertTrue(agente["developer_instructions"].strip())
                self.assertNotIn(agente["name"], nomes)
                nomes.add(agente["name"])

    def test_documentos(self):
        for path in ["README.md", "AGENTS.md", "BACKLOG.md", "STATUS.md",
                     "docs/PLANO.md", "config/agentes_balsa.yaml"]:
            self.assertGreater((ROOT / path).stat().st_size, 0, path)
