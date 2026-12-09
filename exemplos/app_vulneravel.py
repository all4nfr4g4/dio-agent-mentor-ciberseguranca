#!/usr/bin/env python3
"""
Login VULNERÁVEL a SQL Injection — apenas para laboratório educacional.

A falha: a consulta SQL é montada juntando o que a pessoa digitou.
Entrada do usuário vira parte do comando, em vez de ser tratada como dado.

Banco em memória, usuários fictícios. Não use este padrão em código real.
Compare com app_corrigido.py e rode testar_correcao.py.
"""

import sqlite3


def criar_banco() -> sqlite3.Connection:
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
    conexao.executemany(
        "INSERT INTO usuarios VALUES (?, ?)",
        [("aluna_exemplo", "senha-ficticia-1"), ("admin_exemplo", "senha-ficticia-2")],
    )
    return conexao


def login_vulneravel(conexao: sqlite3.Connection, nome: str, senha: str) -> bool:
    # VULNERÁVEL: nome e senha entram direto no texto do SQL.
    consulta = (
        f"SELECT nome FROM usuarios "
        f"WHERE nome = '{nome}' AND senha = '{senha}'"
    )
    return conexao.execute(consulta).fetchone() is not None


if __name__ == "__main__":
    banco = criar_banco()
    print("login correto:", login_vulneravel(banco, "aluna_exemplo", "senha-ficticia-1"))
    print("senha errada :", login_vulneravel(banco, "aluna_exemplo", "errada"))
