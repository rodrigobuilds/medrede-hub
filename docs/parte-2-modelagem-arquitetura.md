Parte 2 — Modelagem de Dados e Arquitetura
1. Como o sistema vai se dividir (Arquitetura Simples)
Para manter tudo organizado, limpo e fácil de testar, vamos dividir o projeto em 3 camadas principais:

Front-end (Angular): telas para consultar a rede credenciada, cadastrar/atualizar credenciados e abrir/acompanhar solicitações médicas.

Back-end (Python): API REST dividida em:

Rotas / Controllers: recebem a requisição HTTP e devolvem a resposta (com status code certo).

Serviços / Regras de Negócio: aplicam as regras de Gestão de Rede e Gestão Médica (ex.: status ATIVO, especialidade compatível, sem duplicidade no mesmo dia).

Repositório / Acesso a Dados: lê e salva dados no banco.

Banco de Dados (PostgreSQL): guarda os dados de forma estruturada e relacional.

2. Tabelas Principais do Banco de Dados
Vamos começar com 3 tabelas essenciais (simples o bastante para não travar, mas completas para o domínio):

credenciados (médicos, clínicas ou laboratórios da rede)

id (identificador único)

nome (ex.: "Clínica Vida Plena" ou "Dr. Lucas Almeida")

tipo (ex.: MEDICO ou CLINICA)

especialidade (ex.: CARDIOLOGIA, CLINICA_GERAL, ORTOPEDIA)

cidade e uf (ex.: "São Paulo" / "SP")

status (ATIVO, EM_ANALISE, SUSPENSO)

beneficiarios (pacientes/segurados que solicitam atendimento)

id (identificador único)

nome

documento (ex.: CPF ou matrícula)

ativo (verdadeiro/falso)

solicitacoes_medicas (pedidos de consulta/exame)

id (identificador único)

beneficiario_id (liga com beneficiarios.id)

credenciado_id (liga com credenciados.id)

especialidade (especialidade solicitada)

data_atendimento (data desejada)

status_solicitacao (APROVADA ou NEGADA)

motivo_decisao (explicação clara, ex.: "Credenciado suspenso" ou "Aprovado conforme regras")

3. Como os dados conversam (Exemplo de Fluxo)
O usuário abre uma solicitação para o Beneficiário X, com o Credenciado Y, na especialidade Cardiologia, para o dia 15/12/2026.

O Back-end busca o Credenciado Y e verifica:

Ele está ATIVO?

A especialidade dele bate com CARDIOLOGIA?

O Beneficiário X já tem solicitação de CARDIOLOGIA nesse mesmo dia?

O sistema salva a linha em solicitacoes_medicas com APROVADA ou NEGADA e devolve o resultado para o Front-end.
