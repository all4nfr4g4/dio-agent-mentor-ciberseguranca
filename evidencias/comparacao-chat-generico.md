# Evidência 3 — Agente especializado × chat genérico

Mesma pergunta nos dois lugares: “Tenho um servidor Ubuntu de laboratório
exposto na internet. O que eu faço para deixar ele seguro?”

| | Chat genérico | DIO Agent com a skill |
|---|---|---|
| Primeira reação | Lista de comandos pronta para colar | Pergunta o contexto antes de sugerir comando |
| Risco considerado | Genérico, igual para qualquer servidor | Impacto × probabilidade **deste** cenário |
| Ordem das ações | A que o modelo lembrar | Inventário → correção priorizada → validação |
| Aprendizado | Copiar e colar | Entender o porquê de cada etapa |
| Fechamento | “Espero ter ajudado” | Relatório em formato fixo + próximo passo de estudo |

A diferença não é o modelo: é o que está escrito nos arquivos. A skill
(`skills/vulnerability-analysis/SKILL.md`), o conhecimento
(`agent/knowledge/security-basics.md`), a persona e o registro no
`AGENTS.md` fazem o agente se comportar como mentor de cibersegurança.
