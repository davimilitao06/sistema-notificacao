"""Modelos de domínio do sistema de notificação."""
from __future__ import annotations

import itertools
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum

_contador_id = itertools.count(1)


class Canal(Enum):
    EMAIL = "E-mail"
    SMS = "SMS"
    PUSH = "Push"


class StatusNotificacao(Enum):
    CRIADA = "criada"
    ENVIADA = "enviada"
    FALHA = "falha"


@dataclass
class Destinatario:
    nome: str
    email: str = ""
    telefone: str = ""
    token_push: str = ""


@dataclass
class Notificacao:
    destinatario: Destinatario
    assunto: str
    mensagem: str
    canal: Canal
    status: StatusNotificacao = StatusNotificacao.CRIADA
    erro: str = ""
    id: int = field(default_factory=lambda: next(_contador_id))
    criada_em: datetime = field(default_factory=datetime.now)
