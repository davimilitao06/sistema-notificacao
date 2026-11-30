import unittest

from modelos import Destinatario, StatusNotificacao
from remetentes import EmailRemetente, PushRemetente, SmsRemetente
from servicos import ServicoEmail, ServicoPush, ServicoSms


class FactoryMethodTest(unittest.TestCase):
    def test_cada_servico_cria_seu_remetente(self):
        self.assertIsInstance(ServicoEmail().criar_remetente(), EmailRemetente)
        self.assertIsInstance(ServicoSms().criar_remetente(), SmsRemetente)
        self.assertIsInstance(ServicoPush().criar_remetente(), PushRemetente)

    def test_envio_com_sucesso(self):
        d = Destinatario("Ana", email="ana@x.com")
        n = ServicoEmail().notificar(d, "Oi", "Olá")
        self.assertEqual(n.status, StatusNotificacao.ENVIADA)

    def test_falha_sem_dado_do_canal(self):
        d = Destinatario("Ana", email="ana@x.com")  # sem telefone
        n = ServicoSms().notificar(d, "Oi", "Olá")
        self.assertEqual(n.status, StatusNotificacao.FALHA)
        self.assertIn("telefone", n.erro)

    def test_sms_acima_do_limite(self):
        d = Destinatario("Ana", telefone="+55 88 90000-0000")
        n = ServicoSms().notificar(d, "Oi", "x" * 161)
        self.assertEqual(n.status, StatusNotificacao.FALHA)


if __name__ == "__main__":
    unittest.main()
