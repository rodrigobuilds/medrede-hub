# Parte 1 — Planejamento, Requisitos e BDD (MedRede Hub)

## Objetivo
Simular uma solução de Gestão de Rede Credenciada e Gestão Médica com foco em clareza de regras, qualidade e entrega incremental.

## Requisitos Funcionais (RF)
- **RF01:** Consultar credenciados por especialidade, cidade/UF e status (`ATIVO`, `EM_ANALISE`, `SUSPENSO`).
- **RF02:** Cadastrar credenciados e atualizar seus dados/status.
- **RF03:** Registrar solicitação de consulta/exame (beneficiário, credenciado, especialidade, data).
- **RF04:** Validar regras da solicitação (status `ATIVO`, compatibilidade de especialidade e ausência de solicitação duplicada no mesmo dia para o mesmo beneficiário e especialidade).

## Requisitos Não Funcionais (RNF)
- **RNF01:** Consultas locais em tempo de resposta rápido (meta < 300 ms em carga normal).
- **RNF02:** Retorno de erros padronizado para entradas inválidas e registro de logs em falhas/validações importantes.
- **RNF03:** Separação clara entre regras de negócio, acesso a dados e interface/rotas.

## Cenários BDD
- **Cenário 1 (Aprovação):**
  - **Dado** que existe credenciado `ATIVO` na especialidade desejada
  - **Quando** o beneficiário solicita atendimento sem duplicidade no mesmo dia para aquela especialidade
  - **Então** a solicitação é registrada como `APROVADA`
- **Cenário 2 (Bloqueio por status):**
  - **Dado** que o credenciado está `SUSPENSO` ou `EM_ANALISE`
  - **Quando** uma solicitação é enviada para ele
  - **Então** a solicitação é marcada como `NEGADA` com motivo explícito
