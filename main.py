"""Demonstração em console do Factory Method no sistema de notificação."""
from modelos import Destinatario
from servicos import ServicoEmail, ServicoNotificacao, ServicoPush, ServicoSms


def main() -> None:
    maria = Destinatario("Maria", email="maria@exemplo.com", telefone="+55 88 99999-0000",
                         token_push="tok_maria_123")
    joao = Destinatario("João", email="joao@exemplo.com")  # sem telefone nem token

    # O código cliente trabalha só com a abstração ServicoNotificacao.
    servicos: list[ServicoNotificacao] = [ServicoEmail(), ServicoSms(), ServicoPush()]

    for destinatario in (maria, joao):
        print(f"\n=== Enviando para {destinatario.nome} ===")
        for servico in servicos:
            n = servico.notificar(destinatario, "Pedido enviado", "Seu pedido #42 saiu para entrega.")
            detalhe = f" ({n.erro})" if n.erro else ""
            print(f"  -> #{n.id} {n.canal.value}: {n.status.value}{detalhe}")


if __name__ == "__main__":
    main()
