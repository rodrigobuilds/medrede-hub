from dataclasses import dataclass
from datetime import date
from enum import Enum


class StatusCredenciado(str, Enum):
    ATIVO = "ATIVO"
    EM_ANALISE = "EM_ANALISE"
    SUSPENSO = "SUSPENSO"


class StatusSolicitacao(str, Enum):
    APROVADA = "APROVADA"
    NEGADA = "NEGADA"


@dataclass
class Credenciado:
    id: int
    nome: str
    especialidade: str
    cidade: str
    uf: str
    status: StatusCredenciado


@dataclass
class SolicitacaoEntrada:
    beneficiario_id: int
    credenciado_id: int
    especialidade: str
    data_atendimento: date


@dataclass
class DecisaoSolicitacao:
    status: StatusSolicitacao
    motivo: str
