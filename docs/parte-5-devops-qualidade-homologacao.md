# Parte 5 — Docker, CI/CD e Qualidade/Homologação (MedRede Hub)

## Objetivo
Padronizar a execução do ambiente, automatizar a validação de testes na integração contínua (CI) e estruturar o fluxo de homologação e acompanhamento pós-entrega.

## 1. Containerização (Docker)
- **Back-end (Python):** container com dependências instaladas e execução da API e testes (`pytest`).
- **Front-end (Angular):** build de produção servido em ambiente containerizado.
- **Banco de Dados (PostgreSQL):** banco relacional isolado para persistência de credenciados, beneficiários e solicitações médicas.
- **Orquestração (`docker-compose`):** subida integrada dos serviços com variáveis de ambiente configuráveis.

## 2. Integração Contínua (CI — GitHub Actions)
- Disparado automaticamente em `push` e `pull_request` na branch `main`.
- Etapas principais:
  1. Preparar ambiente Python e instalar dependências de teste.
  2. Executar `pytest` para validar regras de Gestão Médica e Gestão de Rede.
  3. Validar build/lint do código para manter padrão de qualidade.

## 3. Homologação, Implantação e Operação
- **Checklist de homologação:**
  - Cenários BDD e critérios de aceite validados.
  - Testes automatizados verdes.
  - Tratamento de erros e validações de entrada funcionando.
- **Acompanhamento e ajustes:** monitorar logs da aplicação após subida/atualização e registrar falhas encontradas com causa e correção aplicada.
