# Fundamentos de segurança — base de conhecimento

Conhecimento que o DIO Agent usa ao aplicar a skill
`vulnerability-analysis`. Nenhum modelo é treinado: o agente “aprende”
pelo que está escrito aqui e no `SKILL.md` da skill.

## Conceitos que não podem ser confundidos

- **Vulnerabilidade:** uma fraqueza que pode ser explorada — código que
  monta SQL com texto digitado, senha padrão, serviço desatualizado exposto.
- **Ameaça:** quem ou o que pode explorar a fraqueza — um atacante, um
  malware, um usuário descuidado, uma falha de hardware.
- **Risco:** a combinação de **impacto** (o estrago se acontecer) com
  **probabilidade** (a chance de acontecer neste contexto). A mesma
  vulnerabilidade tem risco diferente num laboratório isolado e num
  sistema de produção exposto à internet.
- **Controle:** uma medida que reduz o risco — corrigir o código, exigir
  MFA, fechar uma porta, monitorar logs, manter backup testado.

## A tríade CIA

Toda análise avalia o impacto sobre três propriedades:

- **Confidencialidade:** só quem deve ver, vê. Vazamento de dados e
  bypass de login quebram a confidencialidade.
- **Integridade:** os dados são o que deveriam ser. Alteração indevida de
  registros, preços ou permissões quebra a integridade.
- **Disponibilidade:** o serviço funciona quando é necessário. Queda,
  travamento e ransomware quebram a disponibilidade.

## Referências para nomear a falha

- **CWE** cataloga tipos de fraqueza de software (ex.: CWE-89, SQL Injection).
- **OWASP Top 10** lista as categorias de risco mais críticas em aplicações
  web (ex.: A03:2021 — Injection).
- **MITRE ATT&CK** descreve táticas e técnicas de atacantes (ex.: T1190 —
  Exploit Public-Facing Application). Serve para ligar a falha ao
  comportamento do atacante e pensar em detecção.

Nomear a falha com referência não é enfeite: é o que permite pesquisar,
comparar casos e conversar com outros profissionais na mesma língua.

## Boas práticas que a análise deve reforçar

- **Nunca confie na entrada do usuário.** Valide, limite e trate toda
  entrada como dado, nunca como comando (consultas parametrizadas são o
  exemplo clássico).
- **Privilégio mínimo:** cada conta, processo e serviço só com o acesso
  necessário. Se algo for comprometido, o estrago fica contido.
- **Autenticação forte:** senhas únicas em gerenciador de senhas e MFA
  sempre que possível.
- **Atualização e exposição mínima:** corrija vulnerabilidades conhecidas
  e só exponha à internet o que realmente precisa estar exposto.
- **Logs e monitoramento:** sem registro, não há detecção nem investigação.
  Alerte para padrões anômalos (muitas falhas de login, tráfego de saída
  inesperado, alteração em massa de arquivos).
- **Backup testado:** cópia offline/imutável e restauração ensaiada.
  Backup nunca testado é esperança, não controle.
- **Defesa em profundidade:** nenhuma camada sozinha precisa ser perfeita;
  prevenção, detecção e resposta se complementam.
- **Laboratório sempre isolado:** testes de segurança só em sistemas
  próprios, descartáveis e sem dados reais.

## Como falar de severidade

Impacto e probabilidade em Baixo/Médio/Alto (Baixa/Média/Alta), com
justificativa curta. Severidade é a combinação dos dois, não um número
inventado. Contexto manda: exposição à internet, dados sensíveis e
facilidade de exploração sobem a probabilidade; laboratório isolado com
dados fictícios reduz impacto e probabilidade.
