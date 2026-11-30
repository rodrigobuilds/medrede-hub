# Parte 4 — Front-end em Angular (MedRede Hub)

## Objetivo
Definir a estrutura visual e de integração do Front-end em Angular para consultar a rede credenciada, gerenciar credenciados e realizar/acompanhar solicitações médicas.

## 1. As 3 Telas / Blocos Principais
- **Bloco 1 — Consulta de Rede Credenciada:** permite filtrar médicos e clínicas por especialidade, cidade/UF e status (`ATIVO`, `EM_ANALISE`, `SUSPENSO`), exibindo os resultados em lista ou cards.
- **Bloco 2 — Gestão de Credenciados:** formulário para cadastrar novos credenciados e alterar o status de credenciados existentes, com validação de campos obrigatórios.
- **Bloco 3 — Solicitação Médica e Resultado:** formulário com beneficiário, credenciado, especialidade e data de atendimento, exibindo de forma clara se a solicitação foi `APROVADA` ou `NEGADA` e o motivo retornado pela regra de negócio.

## 2. Estados de Tela
- **Carregando (`loading`):** exibe indicador de carregamento (spinner ou skeleton) e desabilita botões duplicados enquanto aguarda resposta da API.
- **Sucesso (`success`):** renderiza os dados atualizados (lista de credenciados, confirmação de cadastro/alteração ou decisão `APROVADA`/`NEGADA` com motivo).
- **Erro (`error`):** exibe mensagem clara ao usuário quando ocorre falha de rede, validação inválida ou erro do servidor, sem quebrar a tela.
- **Vazio (`empty`):** exibe aviso amigável quando um filtro de busca não encontra nenhum credenciado ou quando ainda não há registros.

## 3. Como o Angular Conversa com o Back-end
- **Models / Interfaces (TypeScript):** definem o formato dos dados enviados e recebidos (`Credenciado`, `SolicitacaoRequest`, `DecisaoSolicitacao`).
- **Services com `HttpClient`:** centralizam as chamadas HTTP para a API REST em Python (ex.: `GET /credenciados`, `POST /credenciados`, `PATCH /credenciados/{id}/status`, `POST /solicitacoes`).
- **Components:** consomem os `Services`, reagem aos estados (`loading`, `success`, `error`, `empty`) e atualizam a interface.
