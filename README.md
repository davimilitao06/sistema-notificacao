# Sistema de Notificação — Factory Method (prova de conceito)

Projeto de console em Python que demonstra o padrão **Factory Method** em um sistema de
notificação por E-mail, SMS e Push. O envio é simulado com `print()`.

## Como executar

```bash
python main.py
python -m unittest test_servicos -v
```

Requer Python 3.9+ e não tem dependências externas.

## Estrutura

```
main.py              # cliente (demonstração)
modelos.py           # Canal, StatusNotificacao, Destinatario, Notificacao
remetentes.py        # Product: Remetente + EmailRemetente, SmsRemetente, PushRemetente
servicos.py          # Creator: ServicoNotificacao + ServicoEmail, ServicoSms, ServicoPush
test_servicos.py     # testes unitários
```

## Padrão aplicado

`ServicoNotificacao.notificar()` contém o fluxo comum e chama o factory method
`criar_remetente()`, que cada subclasse implementa para devolver o remetente do seu canal.
Para adicionar um canal novo basta criar um `Remetente` e um `Servico` correspondente.
