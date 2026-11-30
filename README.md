# MedRede Hub

Simulação de sistema de **Gestão de Rede Credenciada** e **Gestão Médica** (consulta e gestão de credenciados e validação de solicitações de atendimento).

## Stack e Ferramentas
- **Back-end:** Python + testes unitários com `pytest`
- **Front-end:** Angular (estrutura planejada em models, services e components)
- **Banco de Dados:** PostgreSQL (modelagem relacional definida)
- **Infraestrutura e Qualidade:** Docker / Docker Compose, GitHub Actions (CI) e checklist de homologação
- **Gestão e Versionamento:** Jira e GitHub

## Estrutura do Projeto
- `docs/`: documentação por etapas (`parte-1-planejamento.md`, `parte-2-modelagem-arquitetura.md`, `parte-3-backend-regras-testes.md`, `parte-4-frontend-angular.md`, `parte-5-devops-qualidade-homologacao.md`, `parte-6-encerramento-e-entrevista.md`)
- `backend/app/`: modelos de domínio (`models.py`) e regras de validação da solicitação (`rules.py`)
- `backend/tests/`: testes automatizados das regras de negócio (`test_rules.py`)

## Regras Principais da Solicitação Médica
1. Credenciado deve existir e estar com status `ATIVO` (bloqueia `SUSPENSO` ou `EM_ANALISE`).
2. Especialidade solicitada deve ser compatível com a do credenciado.
3. Não pode haver solicitação duplicada para o mesmo beneficiário, especialidade e data de atendimento.
