from datetime import date

from backend.app.models import (
    Credenciado,
    SolicitacaoEntrada,
    StatusCredenciado,
    StatusSolicitacao,
)
from backend.app.rules import avaliar_solicitacao


def test_deve_aprovar_solicitacao_quando_credenciado_ativo_e_sem_duplicidade():
    credenciado = Credenciado(
        id=1,
        nome="Clínica Coração Saudável",
        especialidade="CARDIOLOGIA",
        cidade="São Paulo",
        uf="SP",
        status=StatusCredenciado.ATIVO,
    )
    solicitacao = SolicitacaoEntrada(
        beneficiario_id=100,
        credenciado_id=1,
        especialidade="CARDIOLOGIA",
        data_atendimento=date(2026, 12, 15),
    )

    decisao = avaliar_solicitacao(solicitacao, credenciado, solicitacoes_existentes=[])

    assert decisao.status == StatusSolicitacao.APROVADA


def test_deve_negar_quando_credenciado_estiver_suspenso():
    credenciado = Credenciado(
        id=2,
        nome="Dr. Paulo Mendes",
        especialidade="ORTOPEDIA",
        cidade="Rio de Janeiro",
        uf="RJ",
        status=StatusCredenciado.SUSPENSO,
    )
    solicitacao = SolicitacaoEntrada(
        beneficiario_id=100,
        credenciado_id=2,
        especialidade="ORTOPEDIA",
        data_atendimento=date(2026, 12, 15),
    )

    decisao = avaliar_solicitacao(solicitacao, credenciado, solicitacoes_existentes=[])

    assert decisao.status == StatusSolicitacao.NEGADA
    assert "SUSPENSO" in decisao.motivo


def test_deve_negar_quando_houver_solicitacao_duplicada_no_mesmo_dia():
    credenciado = Credenciado(
        id=1,
        nome="Clínica Coração Saudável",
        especialidade="CARDIOLOGIA",
        cidade="São Paulo",
        uf="SP",
        status=StatusCredenciado.ATIVO,
    )
    existente = SolicitacaoEntrada(
        beneficiario_id=100,
        credenciado_id=1,
        especialidade="CARDIOLOGIA",
        data_atendimento=date(2026, 12, 15),
    )
    nova_solicitacao = SolicitacaoEntrada(
        beneficiario_id=100,
        credenciado_id=1,
        especialidade="CARDIOLOGIA",
        data_atendimento=date(2026, 12, 15),
    )

    decisao = avaliar_solicitacao(
        nova_solicitacao,
        credenciado,
        solicitacoes_existentes=[existente],
    )

    assert decisao.status == StatusSolicitacao.NEGADA
    assert "mesma data" in decisao.motivo
