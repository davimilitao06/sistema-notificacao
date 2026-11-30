"""Produtos concretos: cada remetente sabe enviar por um único canal.

O envio é simulado com print(), pois o objetivo é provar o padrão,
não integrar com provedores reais (SMTP, gateway de SMS, FCM).
"""
from __future__ import annotations

from abc import ABC, abstractmethod

from modelos import Notificacao


class Remetente(ABC):
    """Interface do produto no Factory Method."""

    @abstractmethod
    def enviar(self, notificacao: Notificacao) -> bool:
        """Envia a notificação. Levanta ValueError se faltar dado do destinatário."""


class EmailRemetente(Remetente):
    def enviar(self, notificacao: Notificacao) -> bool:
        if not notificacao.destinatario.email:
            raise ValueError("destinatário sem e-mail cadastrado")
        print(
            f"  [E-MAIL] para {notificacao.destinatario.email} | "
            f"assunto: {notificacao.assunto} | {notificacao.mensagem}"
        )
        return True


class SmsRemetente(Remetente):
    LIMITE_CARACTERES = 160

    def enviar(self, notificacao: Notificacao) -> bool:
        if not notificacao.destinatario.telefone:
            raise ValueError("destinatário sem telefone cadastrado")
        if len(notificacao.mensagem) > self.LIMITE_CARACTERES:
            raise ValueError(f"mensagem excede {self.LIMITE_CARACTERES} caracteres")
        print(f"  [SMS] para {notificacao.destinatario.telefone} | {notificacao.mensagem}")
        return True


class PushRemetente(Remetente):
    def enviar(self, notificacao: Notificacao) -> bool:
        if not notificacao.destinatario.token_push:
            raise ValueError("destinatário sem token de push")
        print(
            f"  [PUSH] token {notificacao.destinatario.token_push} | "
            f"{notificacao.assunto}: {notificacao.mensagem}"
        )
        return True
