# Busca Gulosa (Greedy Best-First Search) - Inteligência Artificial

Este repositório contém a implementação do algoritmo de **Busca Gulosa**, desenvolvido como projeto integrado para as disciplinas de IA e Estrutura de Software da Fatec São Carlos.

O problema abordado é o clássico mapeamento da Romênia apresentado no livro de Peter Norvig e Stuart Russell (*Artificial Intelligence: A Modern Approach*).

## 🧠 O Conceito
A Busca Gulosa avalia os nós expandindo aquele que parece estar mais próximo do objetivo, baseando-se estritamente na função heurística $h(n)$ (distância em linha reta até o destino), ignorando o custo acumulado do caminho percorrido até o momento.

## 📁 Estrutura de Engenharia de Software
O projeto foi modularizado para seguir boas práticas de desenvolvimento:
* `dados.py`: Contém a representação do grafo e a tabela de heurísticas.
* `busca_gulosa.py`: Armazena o algoritmo genérico de busca.
* `main.py`: Ponto de entrada do programa.

## 🚀 Como Executar
Certifique-se de ter o Python 3 instalado e execute:
```bash
python main.py
