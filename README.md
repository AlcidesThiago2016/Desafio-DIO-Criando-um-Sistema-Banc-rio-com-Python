# 💰 Sistema Bancário v1 - Desafio DIO

Este projeto foi desenvolvido como parte do **Desafio de Projeto da DIO (Digital Innovation One)** no curso de **Python - Criando um Sistema Bancário**.  
O objetivo é criar um sistema simples que permita **depósitos, saques e visualização de extratos** em uma conta bancária fictícia.

---

## 📌 Funcionalidades

1. **Depósito**
   - Permite depositar **valores positivos**.
   - Registra cada depósito no **extrato**.

2. **Saque**
   - Limite de **3 saques diários**.
   - Valor máximo de **R$ 500,00 por saque**.
   - Verificação de **saldo suficiente** antes de liberar o saque.
   - Registra cada saque no **extrato**.

3. **Extrato**
   - Lista **todas as movimentações (depósitos e saques)**.
   - Exibe o **saldo final** formatado em reais (R$ xxx.xx).
   - Caso não haja movimentações, informa que não há registros.

4. **Encerramento**
   - O usuário pode sair do sistema digitando **q**.

---

## ⚙️ Tecnologias utilizadas

- **Python 3** (recomendado: versão 3.8 ou superior)
- Conceitos aplicados:
  - Estruturas de controle (`if`, `elif`, `else`)
  - Laços de repetição (`while`)
  - Manipulação de strings e formatação monetária
  - Variáveis e operações matemáticas básicas

---

## 🚀 Como executar o projeto

1. **Clone este repositório (se estiver no GitHub)**:

   ```bash
   git clone https://github.com/AlcidesThiago2016/Desafio-DIO-Criando-um-Sistema-Banc-rio-com-Python.git
   cd sistema-bancario-dio