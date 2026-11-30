# Parte 3 — Back-end em Python, Regras de Negócio e Testes (MedRede Hub)

## Objetivo
Implementar o núcleo das regras de negócio de Gestão de Rede e Gestão Médica em Python, aplicando TDD com testes unitários automatizados em `pytest`.

## 1. Estrutura Implementada
- **`backend/app/models.py`:** definição dos modelos de domínio e enums (`Credenciado`, `SolicitacaoEntrada`, `DecisaoSolicitacao`, `StatusCredenciado` e `StatusSolicitacao`).
- **`backend/app/rules.py`:** função pura `avaliar_solicitacao` responsável por validar regras médicas e de credenciamento.
- **`backend/tests/test_rules.py`:** suíte de testes unitários validando cenários de aprovação e bloqueio.

## 2. Regras de Negócio Aplicadas
1. **Existência e Status do Credenciado:** bloqueia solicitações quando o credenciado não existe ou está com status `SUSPENSO` ou `EM_ANALISE` (permite apenas `ATIVO`).
2. **Compatibilidade de Especialidade:** nega a solicitação se a especialidade pedida for diferente da especialidade atendida pelo credenciado.
3. **Controle de Duplicidade:** nega a solicitação caso já exista atendimento registrado para o mesmo beneficiário, mesma especialidade e mesma data.
4. **Aprovação:** quando todas as condições são atendidas, retorna status `APROVADA` com motivo explícito.
