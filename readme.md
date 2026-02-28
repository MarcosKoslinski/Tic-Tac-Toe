# 🎮 Tic-Tac-Toe (Jogo da Velha) -- Python

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Status](https://img.shields.io/badge/Status-Concluded-success)
![License](https://img.shields.io/badge/License-MIT-green) ![Cisco
NetAcad](https://img.shields.io/badge/Cisco-NetAcad-red) ![Beginner
Friendly](https://img.shields.io/badge/Level-Beginner-informational)

------------------------------------------------------------------------

Projeto desenvolvido como atividade prática do curso da **Cisco
Networking Academy (NetAcad)**.

O objetivo é implementar um jogo da velha em Python utilizando conceitos
fundamentais de programação, sem uso de inteligência artificial
avançada, focando em lógica, estrutura e organização de código.

------------------------------------------------------------------------

## 📌 Descrição do Projeto

O programa simula uma partida de Tic-Tac-Toe entre:

-   💻 Computador → joga com **"X"**
-   👤 Usuário → joga com **"O"**

### Regras Implementadas

-   O computador sempre inicia a partida.
-   A primeira jogada do computador é no centro do tabuleiro.
-   O usuário escolhe posições de **1 a 9**.
-   O computador escolhe posições livres de forma aleatória.
-   O jogo termina quando:
    -   O usuário vence
    -   O computador vence
    -   Ocorre empate

------------------------------------------------------------------------

## 🧠 Conceitos Aplicados

✔ Listas aninhadas (matriz 3x3)\
✔ Estrutura de repetição `while`\
✔ Estruturas condicionais `if / else`\
✔ Validação de entrada do usuário\
✔ Modularização com funções\
✔ Uso do módulo `random`\
✔ Conversão matemática (posição → linha e coluna)

------------------------------------------------------------------------

## 🏗 Estrutura do Tabuleiro

O tabuleiro é armazenado como uma lista de listas:

``` python
board[row][column]
```

Cada posição pode conter:

-   `"X"` → Jogada do computador
-   `"O"` → Jogada do usuário
-   Número (1 a 9) → Posição livre

------------------------------------------------------------------------

## ⚙ Funções Implementadas

### 🔹 `enter_move(board)`

Solicita a jogada do usuário, valida entrada e verifica se a posição
está livre.

### 🔹 `make_list_of_free_fields(board)`

Retorna uma lista com todas as posições disponíveis no formato:

``` python
[(linha, coluna), ...]
```

### 🔹 `victory_for(board, sign)`

Verifica se o jogador (`X` ou `O`) venceu por: - Linha - Coluna -
Diagonal

### 🔹 `draw_move(board)`

O computador escolhe uma posição livre de forma aleatória usando
`randrange()`.

### 🔹 `main()`

Controla o fluxo do jogo e gerencia: - Alternância de jogadas -
Verificação de vitória - Verificação de empate

------------------------------------------------------------------------

## ▶ Como Executar

1.  Instale o Python 3\
2.  Clone o repositório:

``` bash
git clone https://github.com/MarcosKoslinski/Tic-Tac-Toe.git
```

3.  Acesse a pasta:

``` bash
cd Tic-Tac-Toe
```

4.  Execute o programa:

``` bash
python main.py
```

------------------------------------------------------------------------

## 🎯 Objetivo Educacional

Este projeto foi desenvolvido para:

-   Fixação de lógica de programação\
-   Treinamento de estrutura de dados\
-   Prática de validação de entrada\
-   Introdução à organização modular de código

Ideal para estudantes iniciantes em Python.

------------------------------------------------------------------------

## 🚀 Possíveis Melhorias Futuras

-   Implementar IA básica (bloqueio de vitória)
-   Versão orientada a objetos (POO)
-   Interface gráfica com Tkinter
-   Versão Web com Flask
-   Sistema de pontuação

------------------------------------------------------------------------

## 👨‍🏫 Autor

**Marcos Koslinski**\
MBA em Tecnologia para Negócios\
Estudos em Ciência de Dados e Inteligência Artificial

------------------------------------------------------------------------

⭐ Se este projeto foi útil para você, considere dar uma estrela no
repositório!
