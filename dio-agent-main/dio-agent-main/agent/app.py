import base64
import hashlib
import hmac
import os
import sqlite3
from contextlib import closing

_ITERACOES_HASH = 600_000
_TAMANHO_SALT = 16
_TAMANHO_HASH = 32


def gerar_hash_senha(senha):
    """Gera um hash PBKDF2 para armazenar no lugar da senha em texto puro."""
    if not isinstance(senha, str):
        raise TypeError("A senha deve ser uma string.")

    salt = os.urandom(_TAMANHO_SALT)
    resultado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _ITERACOES_HASH
    )
    salt_codificado = base64.urlsafe_b64encode(salt).decode("ascii")
    resultado_codificado = base64.urlsafe_b64encode(resultado).decode("ascii")
    return f"pbkdf2_sha256${_ITERACOES_HASH}${salt_codificado}${resultado_codificado}"


def _verificar_hash_senha(senha, senha_hash):
    try:
        algoritmo, iteracoes, salt_codificado, hash_codificado = senha_hash.split("$")
        if algoritmo != "pbkdf2_sha256" or int(iteracoes) != _ITERACOES_HASH:
            return False

        salt = base64.b64decode(salt_codificado, altchars=b"-_", validate=True)
        hash_armazenado = base64.b64decode(
            hash_codificado, altchars=b"-_", validate=True
        )
        if len(salt) != _TAMANHO_SALT or len(hash_armazenado) != _TAMANHO_HASH:
            return False

        hash_calculado = hashlib.pbkdf2_hmac(
            "sha256", senha.encode("utf-8"), salt, _ITERACOES_HASH
        )
        return hmac.compare_digest(hash_calculado, hash_armazenado)
    except (AttributeError, TypeError, ValueError):
        return False


def fazer_login(usuario, senha, caminho_banco="banco_de_dados.db"):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    with closing(sqlite3.connect(caminho_banco)) as conexao:
        cursor = conexao.execute(
            "SELECT password FROM usuarios WHERE username = ?", (usuario,)
        )
        resultado = cursor.fetchone()

    if resultado and _verificar_hash_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."
