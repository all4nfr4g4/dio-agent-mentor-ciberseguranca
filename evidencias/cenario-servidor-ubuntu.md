# Evidência 2 — Cenário de infraestrutura: o agente pergunta antes de agir

Registro de conversa de teste da skill `vulnerability-analysis` com um
cenário diferente do código: infraestrutura. O ponto da evidência é o
**comportamento**: nenhuma sugestão de comando antes de entender o contexto.

---

**Estudante:** Tenho um servidor Ubuntu de laboratório exposto na internet.
O que eu faço para deixar ele seguro?

**DIO Agent:** Antes de qualquer comando, preciso entender o cenário —
mexer em acesso remoto sem contexto é o jeito mais rápido de se trancar
para fora do próprio servidor. Me conta: esse laboratório guarda algum
dado real ou é só estudo, com dados descartáveis?

**Estudante:** Só estudo, dados descartáveis. Uso ele para praticar Linux
e SOC, acesso por SSH da minha casa.

**DIO Agent:** Ótimo, isso muda impacto e probabilidade. E hoje, o que
está exposto além do SSH? Você sabe quais portas/serviços estão abertos,
e o login SSH aceita senha ou só chave?

**Estudante:** Não sei as portas. SSH aceita senha ainda.

**DIO Agent:** Então nosso primeiro passo não é “fechar tudo”, é
**inventariar**: listar serviços e portas em escuta e conferir quem pode
entrar. Com esse mapa, a gente prioriza. Quer começar pelo inventário e
me mostrar a saída (sem senhas nem IPs reais)?

**Estudante:** Quero. E depois?

**DIO Agent:** Depois, nesta ordem, validando o acesso a cada passo:
1. Atualizações de segurança do sistema;
2. SSH só com chave, sem login direto de root, mantendo uma sessão aberta
   enquanto testa a nova forma de entrar;
3. Firewall liberando só o necessário;
4. Logs de autenticação revisados e alerta para tentativas repetidas;
5. Snapshot/backup do laboratório antes de mudanças maiores.

## Análise de vulnerabilidade

- **Contexto:** servidor Ubuntu de estudo, dados descartáveis, SSH com
  senha exposto à internet, serviços ainda não inventariados.
- **Vulnerabilidade:** exposição desnecessária + autenticação fraca
  (senha) em serviço remoto; inventário desconhecido impede priorizar.
- **Impacto:** Médio — dados descartáveis, mas um servidor comprometido
  pode ser usado para atacar terceiros.
- **Probabilidade:** Alta — SSH com senha na internet recebe tentativas
  automatizadas constantes.
- **Severidade:** Alta.
- **Correção orientada:** inventário primeiro; depois atualização, SSH só
  com chave, firewall mínimo, logs/alertas e snapshot, validando o acesso
  a cada mudança.
- **Validação:** repetir o inventário após as mudanças e confirmar que só
  o necessário continua exposto e que o login por chave funciona.
- **Próximo passo de estudo:** montar uma regra de alerta simples para
  falhas repetidas de login SSH nos logs.
