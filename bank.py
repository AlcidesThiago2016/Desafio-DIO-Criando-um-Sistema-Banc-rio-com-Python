"""
Sistema Bancário v1
Desafio da DIO - Criando um Sistema Bancário com Python
Autor: Alcides Thiago Bezerra de Morais
"""

# Variáveis principais
saldo = 0.0                       # Saldo inicial
limite = 500.0                    # Limite máximo por saque
extrato = ""                      # Histórico de movimentações
numero_saques = 0                 # Contador de saques
LIMITE_SAQUES = 3                 # Máximo de saques por dia

menu = """
====== BANCO DIO ======
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair
=======================
=> Escolha uma opção: """

while True:
    opcao = input(menu)

    # Operação de DEPÓSITO
    if opcao == "d":
        valor = float(input("Informe o valor do depósito: R$ "))

        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
            print(f"✅ Depósito de R$ {valor:.2f} realizado com sucesso!")
        else:
            print("❌ Operação falhou! Valor inválido para depósito.")

    # Operação de SAQUE
    elif opcao == "s":
        valor = float(input("Informe o valor do saque: R$ "))

        excedeu_saldo = valor > saldo
        excedeu_limite = valor > limite
        excedeu_saques = numero_saques >= LIMITE_SAQUES

        if excedeu_saldo:
            print("❌ Operação falhou! Você não tem saldo suficiente.")
        elif excedeu_limite:
            print(f"❌ Operação falhou! Limite máximo por saque é R$ {limite:.2f}.")
        elif excedeu_saques:
            print("❌ Operação falhou! Número máximo de saques diários atingido.")
        elif valor > 0:
            saldo -= valor
            extrato += f"Saque:    R$ {valor:.2f}\n"
            numero_saques += 1
            print(f"✅ Saque de R$ {valor:.2f} realizado com sucesso!")
        else:
            print("❌ Operação falhou! Valor informado é inválido.")

    # Operação de EXTRATO
    elif opcao == "e":
        print("\n====== EXTRATO ======")
        print("Não foram realizadas movimentações." if not extrato else extrato)
        print(f"\nSaldo atual: R$ {saldo:.2f}")
        print("=====================")

    # Sair do sistema
    elif opcao == "q":
        print("🏦 Obrigado por utilizar nosso banco! Até logo!")
        break

    else:
        print("❌ Operação inválida! Por favor, selecione novamente.")