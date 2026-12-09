# Evidência 1 — Análise do `app.py` de login (SQL Injection)

Registro da análise conduzida seguindo a skill `vulnerability-analysis`,
sobre o código de laboratório em
[`../exemplos/app_vulneravel.py`](../exemplos/app_vulneravel.py)
(banco em memória, usuários fictícios).

**Pedido ao agente:** “Como especialista em AppSec, encontre a falha deste
login, explique a exploração, cite a técnica do MITRE ATT&CK e reescreva
o código.”

**Antes de responder, o agente confirmou o contexto:** código de estudo,
banco local em memória, dados fictícios, sem exposição à internet. Só
então analisou — é esse o comportamento que a skill ensina.

## Análise de vulnerabilidade

- **Contexto:** login de laboratório em Python/SQLite, dados fictícios,
  sem rede. O mesmo padrão em produção mudaria a severidade (ver abaixo).
- **Vulnerabilidade:** SQL Injection (CWE-89; OWASP A03:2021 — Injection).
  Em `login_vulneravel`, nome e senha são colados no texto do SQL com
  f-string, então a entrada da pessoa vira parte do comando. Uma entrada
  que fecha a aspa e adiciona uma condição sempre verdadeira faz o banco
  retornar um usuário sem a senha correta — bypass de autenticação.
  No MITRE ATT&CK, corresponde a **T1190 — Exploit Public-Facing
  Application** quando a aplicação está exposta.
- **Impacto:** Alto — quebra a confidencialidade (acesso sem credencial)
  e pode quebrar a integridade, conforme o que a conta acessada permite.
- **Probabilidade:** Baixa neste laboratório isolado; **Alta** se o mesmo
  código fosse uma aplicação web pública, pela facilidade de exploração.
- **Severidade:** Média no laboratório; **Crítica** no cenário de produção
  exposta (impacto alto × probabilidade alta).
- **Correção orientada:** consulta parametrizada com marcadores `?` e
  valores separados ([`../exemplos/app_corrigido.py`](../exemplos/app_corrigido.py)).
  O banco trata a entrada sempre como dado, nunca como comando — por isso
  a falha fecha, e não apenas “aquele payload” para de funcionar.
  Complementos para sistema real: hash de senha forte, MFA, limite de
  tentativas e logs de autenticação.
- **Validação:** nova varredura com
  [`../exemplos/testar_correcao.py`](../exemplos/testar_correcao.py),
  executada em 08/12/2026:

  ```text
  login legítimo     vulnerável=True  corrigido=True  OK
  senha errada       vulnerável=False corrigido=False OK
  injeção no nome    vulnerável=True  corrigido=False OK
  injeção na senha   vulnerável=True  corrigido=False OK

  Validação concluída: injeção mitigada e login legítimo preservado.
  ```

- **Próximo passo de estudo:** praticar o mesmo raciocínio em outra classe
  de falha (ex.: XSS refletido) usando o mesmo formato de relatório.
