import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from agent.app import fazer_login, gerar_hash_senha


class FazerLoginTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = Path(self.temp_dir.name) / "usuarios.db"
        with closing(sqlite3.connect(self.database_path)) as conexao:
            conexao.execute(
                "CREATE TABLE usuarios (username TEXT PRIMARY KEY, password TEXT NOT NULL)"
            )
            conexao.execute(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                ("alice", gerar_hash_senha("senha-correta")),
            )
            conexao.commit()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_login_accepts_a_valid_password_hash(self):
        self.assertEqual(
            fazer_login("alice", "senha-correta", self.database_path),
            "Acesso Permitido!",
        )

    def test_login_rejects_an_incorrect_password(self):
        self.assertEqual(
            fazer_login("alice", "senha-incorreta", self.database_path),
            "Acesso Negado.",
        )

    def test_login_rejects_sql_syntax_in_username(self):
        self.assertEqual(
            fazer_login("' OR '1'='1", "qualquer-senha", self.database_path),
            "Acesso Negado.",
        )


if __name__ == "__main__":
    unittest.main()
