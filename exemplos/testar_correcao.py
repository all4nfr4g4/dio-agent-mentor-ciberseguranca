#!/usr/bin/env python3
"""
Validação antes/depois (laboratório, dados fictícios).

Demonstra que a entrada clássica de SQL Injection burla o login
vulnerável e é bloqueada pela consulta parametrizada, sem quebrar
o login legítimo. Rode: python exemplos/testar_correcao.py
"""

from app_corrigido import login_corrigido
from app_vulneravel import criar_banco, login_vulneravel

# Entrada de teste que, no código vulnerável, fecha a aspa e torna a
# condição sempre verdadeira. Só faz sentido neste banco fictício local.
ENTRADA_INJECAO = "' OR '1'='1"


def main() -> int:
    banco = criar_banco()
    casos = [
        ("login legítimo", "aluna_exemplo", "senha-ficticia-1", True, True),
        ("senha errada", "aluna_exemplo", "errada", False, False),
        ("injeção no nome", ENTRADA_INJECAO + "' --", "qualquer", True, False),
        ("injeção na senha", "aluna_exemplo", ENTRADA_INJECAO, True, False),
    ]
    falhas = 0
    for descricao, nome, senha, esperado_vuln, esperado_corr in casos:
        vuln = login_vulneravel(banco, nome, senha)
        corr = login_corrigido(banco, nome, senha)
        ok = vuln == esperado_vuln and corr == esperado_corr
        falhas += 0 if ok else 1
        print(
            f"{descricao:18} vulnerável={vuln!s:5} corrigido={corr!s:5} "
            f"{'OK' if ok else 'DIFERENTE DO ESPERADO'}"
        )
    print()
    if falhas == 0:
        print("Validação concluída: injeção mitigada e login legítimo preservado.")
    return falhas


if __name__ == "__main__":
    raise SystemExit(main())
