#!/usr/bin/env python3
"""
Login CORRIGIDO — consulta parametrizada.

A correção: o SQL tem marcadores (?) e os valores vão separados, como
dados. O banco nunca interpreta o que a pessoa digitou como comando,
então a injeção deixa de funcionar e o login legítimo continua igual.

Em sistema real, some a isto: hash de senha forte (Argon2/bcrypt), MFA,
limite de tentativas e logs de autenticação.
"""

import sqlite3

from app_vulneravel import criar_banco


def login_corrigido(conexao: sqlite3.Connection, nome: str, senha: str) -> bool:
    consulta = "SELECT nome FROM usuarios WHERE nome = ? AND senha = ?"
    return conexao.execute(consulta, (nome, senha)).fetchone() is not None


if __name__ == "__main__":
    banco = criar_banco()
    print("login correto:", login_corrigido(banco, "aluna_exemplo", "senha-ficticia-1"))
    print("senha errada :", login_corrigido(banco, "aluna_exemplo", "errada"))
