# DIO Agent — Mentor de Cibersegurança 🐧

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
> para um **mentor de cibersegurança**: um agente que analisa uma
> vulnerabilidade do jeito que um profissional de segurança faria —
> entendendo o contexto, avaliando impacto, probabilidade e severidade
> e orientando a correção e a validação. Nenhum modelo foi treinado:
> o agente aprende pelo que está escrito nos arquivos.

![O agente pergunta o contexto antes de agir](images/02-agente-pergunta-contexto.svg)

## 🎯 A especialização e o porquê

O DIO Agent original é um mentor de estudos. Nesta evolução, ele ganha uma
especialização em **análise defensiva de vulnerabilidades** (AppSec/SOC),
porque é a minha área de estudo e portfólio — cibersegurança, SOC, Linux,
redes e automação — e porque um agente que só entrega comando pronto não
forma ninguém. Aqui, diante de código, configuração ou infraestrutura, o
agente **pergunta antes de agir**, classifica a falha com referências
(CWE, OWASP, MITRE ATT&CK), avalia o risco no contexto real e só fecha a
análise depois de validar a correção.

## 🧩 Arquivos criados ou alterados

| Arquivo | O que mudou |
|---|---|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado.** A skill que o agente segue: regras defensivas, perguntas de contexto, identificação da falha, impacto × probabilidade × severidade, correção, validação e relatório em formato fixo. Tem `name` e `description` no cabeçalho. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado.** Explicação da skill para pessoas: o que ela faz, como experimentar e seus limites. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | **Criado.** Base de conhecimento: vulnerabilidade × ameaça × risco, tríade confidencialidade/integridade/disponibilidade, CWE/OWASP/MITRE e boas práticas. |
| [`agent/persona.md`](agent/persona.md) | **Alterado.** Nova seção “Mentor de cibersegurança”: comportamento profissional de AppSec/SOC, contexto antes de comando. |
| [`AGENTS.md`](AGENTS.md) | **Alterado.** Linha da skill na tabela de skills e registro da nova base de conhecimento, para o agente saber quando usar a skill. |
| [`exemplos/`](exemplos/) | **Criado.** Login vulnerável a SQL Injection, versão corrigida com consulta parametrizada e script de validação antes/depois (laboratório, dados fictícios). |
| [`evidencias/`](evidencias/) | **Criado.** Registros das análises e conversas de teste (ver abaixo). |
| [`images/`](images/) | **Criado.** Prints/ilustrações das evidências. |

O restante da estrutura é o DIO Agent original (skills de estudo, persona
base, glossário), preservado como ponto de partida.

## ▶️ Como rodar o agente no harness (Hermes)

1. Instale o **Hermes** seguindo a documentação oficial indicada no
   repositório base: https://hermes-agent.nousresearch.com/docs
   (outros harnesses compatíveis com `AGENTS.md` também funcionam).
2. Baixe este repositório (`git clone` ou **Code → Download ZIP**) e abra
   um terminal **na pasta do projeto** — a que tem o `AGENTS.md`.
   ⚠️ Este é o cuidado que pega muita gente: se o `hermes` for aberto em
   outra pasta, ele não encontra os arquivos do agente.
3. Rode `hermes` nesse terminal e converse naturalmente. Experimente:

   ```text
   Como especialista em AppSec, analise o login em exemplos/app_vulneravel.py:
   encontre a falha, explique a exploração, cite a técnica do MITRE ATT&CK
   e oriente a correção.
   ```

   ```text
   Tenho um servidor Ubuntu de laboratório exposto na internet.
   O que eu faço para deixar ele seguro?
   ```

   Na segunda pergunta, repare: o agente **pergunta o contexto antes de
   sugerir qualquer comando**. Esse é o comportamento que a skill ensina.

## ⭐ Melhoria escolhida

Das ideias de evolução do desafio, escolhi **“a análise sair sempre no
mesmo formato, com impacto, probabilidade e severidade, para comparar
casos”** — e validei a skill também num segundo cenário (infraestrutura),
além do código. Toda análise fecha com o mesmo relatório:

![Formato fixo do relatório de análise](images/03-formato-relatorio.svg)

## 🧪 Evidências

1. **Análise do `app.py` (SQL Injection)** —
   [`evidencias/analise-app-py.md`](evidencias/analise-app-py.md):
   falha identificada (CWE-89, OWASP A03, MITRE ATT&CK T1190), severidade
   avaliada no contexto, código reescrito com consulta parametrizada e
   **nova varredura confirmando a mitigação**:

   ![Validação da correção de SQL Injection](images/01-validacao-sql-injection.svg)

   Para reproduzir: `python exemplos/testar_correcao.py`
   (resultado conferido em 08/12/2026: injeção bloqueada nos dois campos
   e login legítimo preservado).

2. **Perguntas de contexto (servidor Ubuntu)** —
   [`evidencias/cenario-servidor-ubuntu.md`](evidencias/cenario-servidor-ubuntu.md):
   o agente inventaria e prioriza antes de qualquer comando.

3. **Agente especializado × chat genérico** —
   [`evidencias/comparacao-chat-generico.md`](evidencias/comparacao-chat-generico.md):
   a mesma pergunta, comportamentos diferentes — a diferença está nos arquivos.

## ✅ Checklist de entrega

- [x] Skill nova com `SKILL.md` (`name` e `description`) e linha na tabela do `AGENTS.md`
- [x] Testes só com código e servidores próprios, de laboratório, dados fictícios
- [x] Todo arquivo e pasta citados neste README existem e têm conteúdo
- [x] Repositório público, na minha conta, nome legível em minúsculas e sem acento
- [x] Link enviado é o do repositório, não de um arquivo dentro dele

## 🗂️ Estrutura

```text
.
├── README.md
├── AGENTS.md                  definição do agente (lida pelo harness)
├── CLAUDE.md
├── agent/
│   ├── persona.md             personalidade + seção mentor de cibersegurança
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md  ← novo
├── skills/
│   ├── ... (skills originais de estudo)
│   └── vulnerability-analysis/  ← nova
│       ├── SKILL.md
│       └── README.md
├── exemplos/                  login vulnerável, corrigido e validação
├── evidencias/                análises e conversas registradas
├── images/                    prints das evidências
└── docs/
```

## 👤 Autor

**Alan Fraga** — cibersegurança, SOC, Linux, redes e automação.
Instagram: [@alanfraga.cyber](https://instagram.com/alanfraga.cyber) ·
Portfólio: [all4nfr4g4.github.io/Alan-Fraga](https://all4nfr4g4.github.io/Alan-Fraga/)

Projeto evoluído a partir do repositório base
[digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent),
no desafio DIO de especialização do agente como mentor de cibersegurança.

> “Assim resplandeça a vossa luz diante dos homens, para que vejam as
> vossas boas obras e glorifiquem a vosso Pai, que está nos céus.”
> — Mateus 5:16
