"""Factory Method: criadores (Creator) e criadores concretos.

ServicoNotificacao define o fluxo de envio (notificar) e delega às
subclasses apenas a decisão de QUAL Remetente instanciar (criar_remetente).
"""
from __future__ import annotations

from abc import ABC, abstractmethod

from modelos import Canal, Destinatario, Notificacao, StatusNotificacao
from remetentes import EmailRemetente, PushRemetente, Remetente, SmsRemetente


class ServicoNotificacao(ABC):
    """Creator: contém a lógica comum e declara o factory method."""

    canal: Canal

    @abstractmethod
    def criar_remetente(self) -> Remetente:
        """Factory Method: subclasses decidem o produto concreto."""

    def notificar(self, destinatario: Destinatario, assunto: str, mensagem: str) -> Notificacao:
        notificacao = Notificacao(destinatario, assunto, mensagem, self.canal)
        remetente = self.criar_remetente()  # <- o serviço não conhece a classe concreta
        try:
            enviada = remetente.enviar(notificacao)
            notificacao.status = (
                StatusNotificacao.ENVIADA if enviada else StatusNotificacao.FALHA
            )
        except ValueError as erro:
            notificacao.status = StatusNotificacao.FALHA
            notificacao.erro = str(erro)
        return notificacao


class ServicoEmail(ServicoNotificacao):
    canal = Canal.EMAIL

    def criar_remetente(self) -> Remetente:
        return EmailRemetente()


class ServicoSms(ServicoNotificacao):
    canal = Canal.SMS

    def criar_remetente(self) -> Remetente:
        return SmsRemetente()


class ServicoPush(ServicoNotificacao):
    canal = Canal.PUSH

    def criar_remetente(self) -> Remetente:
        return PushRemetente()
