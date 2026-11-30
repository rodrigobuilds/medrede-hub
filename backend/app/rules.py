from backend.app.models import (
    Credenciado,
    DecisaoSolicitacao,
    SolicitacaoEntrada,
    StatusCredenciado,
    StatusSolicitacao,
)


def avaliar_solicitacao(
    solicitacao: SolicitacaoEntrada,
    credenciado: Credenciado | None,
    solicitacoes_existentes: list[SolicitacaoEntrada],
) -> DecisaoSolicitacao:
    if credenciado is None:
        return DecisaoSolicitacao(
            status=StatusSolicitacao.NEGADA,
            motivo="Credenciado não encontrado",
        )

    if credenciado.status != StatusCredenciado.ATIVO:
        return DecisaoSolicitacao(
            status=StatusSolicitacao.NEGADA,
            motivo=f"Credenciado indisponível (status: {credenciado.status.value})",
        )

    if credenciado.especialidade.upper() != solicitacao.especialidade.upper():
        return DecisaoSolicitacao(
            status=StatusSolicitacao.NEGADA,
            motivo="Especialidade incompatível com o credenciado",
        )

    duplicada = any(
        item.beneficiario_id == solicitacao.beneficiario_id
        and item.especialidade.upper() == solicitacao.especialidade.upper()
        and item.data_atendimento == solicitacao.data_atendimento
        for item in solicitacoes_existentes
    )

    if duplicada:
        return DecisaoSolicitacao(
            status=StatusSolicitacao.NEGADA,
            motivo="Já existe solicitação para esta especialidade na mesma data",
        )

    return DecisaoSolicitacao(
        status=StatusSolicitacao.APROVADA,
        motivo="Solicitação aprovada conforme regras de rede e gestão médica",
    )
