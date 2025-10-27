# Implementação do Algoritmo para Caminho Hamiltoniano em Python

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-completed-success)

## 📋 Índice

- [Descrição do Projeto](#-descrição-do-projeto)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Como Executar o Projeto](#-como-executar-o-projeto)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Descrição do Algoritmo](#-descrição-do-algoritmo)
- [Relatório Técnico](#-relatório-técnico)
  - [Classes de Complexidade](#1-classes-de-complexidade-p-np-np-completo-e-np-difícil)
  - [Análise da Complexidade Assintótica](#2-análise-da-complexidade-assintótica-de-tempo)
  - [Aplicação do Teorema Mestre](#3-aplicação-do-teorema-mestre)
  - [Análise dos Casos de Complexidade](#4-análise-dos-casos-de-complexidade)
- [Exemplos de Execução](#-exemplos-de-execução)
- [Autor](#-autor)

---

## 🎯 Descrição do Projeto

Este projeto implementa um algoritmo para encontrar **Caminho Hamiltoniano** em grafos orientados e não orientados. Um Caminho Hamiltoniano é um caminho que visita cada vértice do grafo exatamente uma vez.

O problema de encontrar um Caminho Hamiltoniano é um problema clássico em teoria dos grafos e está relacionado ao famoso **Problema do Caixeiro Viajante (TSP - Traveling Salesman Problem)**.

### O que é um Caminho Hamiltoniano?

- **Caminho**: Uma sequência de vértices onde cada vértice adjacente está conectado por uma aresta
- **Hamiltoniano**: O caminho visita cada vértice exatamente uma vez
- **Não retorna**: Diferente do Ciclo Hamiltoniano, o caminho não precisa retornar ao vértice inicial

**Exemplo:**
```
Grafo: 0 -- 1 -- 2 -- 3
       |         |
       +---------+

Caminho Hamiltoniano possível: 0 → 1 → 2 → 3
```

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.7+**: Linguagem de programação principal

---

## 🚀 Como Executar o Projeto

### Pré-requisitos

Certifique-se de ter o Python 3.7 ou superior instalado:
```bash
python --version
```

### Instalação

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/trabalho_individual_2_FPAA.git
cd trabalho_individual_2_FPAA
```

2. O projeto não requer dependências externas, usa apenas bibliotecas padrão do Python.

### Execução

Execute o algoritmo principal com exemplos:
```bash
python main.py
```

Este comando executará 4 exemplos diferentes de grafos, mostrando:
- Matriz de adjacência do grafo
- Busca pelo Caminho Hamiltoniano
- Resultado (caminho encontrado ou não)

---

## 📁 Estrutura do Projeto

```
trabalho_individual_2_FPAA/
│
├── main.py                 # Implementação do algoritmo principal
├── requirements.txt        # Dependências do projeto
└── README.md              # Documentação do projeto
```

---

## 📖 Descrição do Algoritmo

O algoritmo implementado utiliza a técnica de **Backtracking** (retrocesso) para encontrar um Caminho Hamiltoniano. Abaixo está a explicação detalhada linha a linha da lógica:

### Classe `GrafoHamiltoniano`

#### 1. Inicialização (`__init__`)
```python
def __init__(self, num_vertices, orientado=False):
    self.num_vertices = num_vertices
    self.adjacencia = [[0 for _ in range(num_vertices)] 
                      for _ in range(num_vertices)]
    self.orientado = orientado
```
- **Linha 1**: Define o construtor da classe
- **Linha 2**: Armazena o número de vértices do grafo
- **Linhas 3-4**: Cria uma matriz de adjacência n×n inicializada com zeros
- **Linha 5**: Define se o grafo é orientado ou não

#### 2. Adicionar Aresta (`adicionar_aresta`)
```python
def adicionar_aresta(self, origem, destino):
    self.adjacencia[origem][destino] = 1
    if not self.orientado:
        self.adjacencia[destino][origem] = 1
```
- **Linha 2**: Marca a aresta de origem → destino na matriz
- **Linhas 3-4**: Se não orientado, marca também destino → origem (aresta bidirecional)

#### 3. Verificação de Segurança (`eh_seguro`)
```python
def eh_seguro(self, vertice, posicao, caminho):
    # Verifica adjacência
    if self.adjacencia[caminho[posicao - 1]][vertice] == 0:
        return False
    
    # Verifica se vértice já foi visitado
    if vertice in caminho:
        return False
    
    return True
```
- **Linha 3**: Verifica se existe aresta do último vértice no caminho para o novo vértice
- **Linha 7**: Verifica se o vértice já está no caminho (evita repetições)
- **Linha 10**: Retorna True se ambas condições forem satisfeitas

#### 4. Algoritmo de Backtracking (`backtracking_hamiltoniano`)
```python
def backtracking_hamiltoniano(self, caminho, posicao):
    # Caso base: todos os vértices foram visitados
    if posicao == self.num_vertices:
        return True
    
    # Tenta adicionar cada vértice ao caminho
    for vertice in range(self.num_vertices):
        # Verifica se é seguro adicionar
        if self.eh_seguro(vertice, posicao, caminho):
            # Adiciona vértice ao caminho
            caminho[posicao] = vertice
            
            # Recursão: tenta construir o resto
            if self.backtracking_hamiltoniano(caminho, posicao + 1):
                return True
            
            # Backtrack: remove vértice se falhou
            caminho[posicao] = -1
    
    return False
```
- **Linhas 3-4**: **Caso base** - Se todos os vértices foram visitados, encontrou solução
- **Linha 7**: Loop para tentar cada vértice não visitado
- **Linha 9**: Verifica se pode adicionar o vértice (adjacência e não visitado)
- **Linha 11**: Adiciona o vértice na posição atual do caminho
- **Linhas 14-15**: **Recursão** - Tenta completar o caminho a partir dessa escolha
- **Linha 18**: **Backtracking** - Se a recursão falhou, remove o vértice e tenta outro
- **Linha 20**: Se nenhum vértice funcionou, retorna False

#### 5. Encontrar Caminho (`encontrar_caminho_hamiltoniano`)
```python
def encontrar_caminho_hamiltoniano(self, vertice_inicial=None):
    # Se vértice inicial específico foi fornecido
    if vertice_inicial is not None:
        caminho = [-1] * self.num_vertices
        caminho[0] = vertice_inicial
        
        if self.backtracking_hamiltoniano(caminho, 1):
            return caminho
        return None
    
    # Tenta começar de cada vértice
    for inicio in range(self.num_vertices):
        caminho = [-1] * self.num_vertices
        caminho[0] = inicio
        
        if self.backtracking_hamiltoniano(caminho, 1):
            return caminho
    
    return None
```
- **Linhas 3-9**: Se um vértice inicial foi especificado, tenta apenas daquele vértice
- **Linhas 12-17**: Caso contrário, tenta começar de cada vértice possível
- **Linha 4**: Inicializa caminho com -1 (não visitado)
- **Linha 5**: Define o vértice inicial
- **Linha 7**: Chama backtracking começando da posição 1 (posição 0 já está definida)

### Como o Algoritmo Funciona

O algoritmo segue uma abordagem de **tentativa e erro sistemática**:

1. **Inicialização**: Começa com um vértice inicial
2. **Tentativa**: Para cada posição no caminho, tenta adicionar um vértice válido
3. **Validação**: Verifica se o vértice é adjacente ao anterior e não foi visitado
4. **Recursão**: Se válido, continua construindo o caminho recursivamente
5. **Backtracking**: Se chegar em um beco sem saída, volta atrás e tenta outra opção
6. **Solução**: Encontra a solução quando todos os vértices foram visitados

**Analogia**: É como resolver um labirinto - você tenta um caminho, se bater em uma parede, volta e tenta outro caminho até encontrar a saída.

---

## 📊 Relatório Técnico

### 1. Classes de Complexidade (P, NP, NP-Completo e NP-Difícil)

#### O que são essas classes?

##### **Classe P (Polynomial Time)**
- Problemas que podem ser **resolvidos** em tempo polinomial
- Exemplos: ordenação, busca binária, algoritmo de Dijkstra
- Complexidade: O(n), O(n²), O(n³), etc.

##### **Classe NP (Nondeterministic Polynomial Time)**
- Problemas cuja solução pode ser **verificada** em tempo polinomial
- Se alguém te dá uma resposta, você consegue verificar se está correta rapidamente
- Contém todos os problemas da classe P

##### **Classe NP-Completo**
- Problemas mais difíceis da classe NP
- Se algum problema NP-Completo for resolvido em tempo polinomial, **todos** os problemas NP podem ser resolvidos em tempo polinomial (P = NP)
- Exemplos: SAT, Coloração de Grafos, Clique

##### **Classe NP-Difícil (NP-Hard)**
- Problemas pelo menos tão difíceis quanto os mais difíceis da classe NP
- Não precisam ter solução verificável em tempo polinomial
- NP-Completo = NP ∩ NP-Difícil

#### Classificação do Problema do Caminho Hamiltoniano

O problema do Caminho Hamiltoniano pertence à classe **NP-Completo**.

##### **Justificativa:**

1. **Pertence a NP**: 
   - Dado um caminho candidato, podemos verificar em O(n) se ele é um Caminho Hamiltoniano:
     - Verifica se tem n vértices ✓
     - Verifica se todos são distintos ✓
     - Verifica se arestas existem entre consecutivos ✓
   - Portanto, a verificação é polinomial

2. **É NP-Difícil**:
   - Foi provado por Karp (1972) que o problema é NP-Difícil
   - Pode-se reduzir o problema SAT (sabidamente NP-Completo) ao Caminho Hamiltoniano em tempo polinomial
   - Isso significa que qualquer problema NP pode ser transformado em Caminho Hamiltoniano

3. **Relação com o Problema do Caixeiro Viajante**:
   - O **Ciclo Hamiltoniano** (visita todos os vértices e volta ao início) também é NP-Completo
   - O **Problema do Caixeiro Viajante** é uma versão de otimização do Ciclo Hamiltoniano
   - Caminho Hamiltoniano pode ser reduzido a Ciclo Hamiltoniano adicionando um vértice extra
   - Logo, todos esses problemas estão intimamente relacionados na classe NP-Completo

4. **Implicações Práticas**:
   - Não se conhece algoritmo de tempo polinomial para resolver o problema
   - Algoritmos exatos exploram essencialmente todas as possibilidades (força bruta sofisticada)
   - Para grafos grandes, o problema se torna computacionalmente intratável
   - Usamos heurísticas e aproximações para casos práticos

**Diagrama das Classes:**
```
┌─────────────────────────────────────────┐
│         NP-Difícil (NP-Hard)           │
│  ┌──────────────────────────────────┐  │
│  │          Classe NP              │  │
│  │  ┌───────────────────────────┐  │  │
│  │  │  NP-Completo             │  │  │
│  │  │  • Caminho Hamiltoniano  │  │  │
│  │  │  • Ciclo Hamiltoniano    │  │  │
│  │  │  • TSP (decisão)         │  │  │
│  │  │  • SAT                   │  │  │
│  │  └───────────────────────────┘  │  │
│  │       ┌──────────────┐          │  │
│  │       │  Classe P    │          │  │
│  │       │  • Ordenação │          │  │
│  │       │  • Dijkstra  │          │  │
│  │       └──────────────┘          │  │
│  └──────────────────────────────────┘  │
└─────────────────────────────────────────┘
```

---

### 2. Análise da Complexidade Assintótica de Tempo

#### Complexidade Temporal: **O(n! × n)**

onde **n** é o número de vértices do grafo.

#### Como essa complexidade foi determinada?

Utilizamos o método de **contagem de operações** baseado na estrutura recursiva do algoritmo.

##### **Análise Detalhada:**

1. **Estrutura da Recursão**:
   ```
   backtracking_hamiltoniano(caminho, posicao):
       se posicao == n: retorna True          # O(1)
       
       para cada vertice em [0, n-1]:         # n iterações
           se eh_seguro(vertice, ...):        # O(n) - busca linear
               caminho[posicao] = vertice     # O(1)
               se backtracking(...):          # Chamada recursiva
                   retorna True
               caminho[posicao] = -1          # O(1)
       
       retorna False
   ```

2. **Análise da Função `eh_seguro`**:
   - Verificação de adjacência: O(1)
   - Verificação se vértice já está no caminho: O(n) - busca linear
   - **Total: O(n)**

3. **Árvore de Recursão**:
   - **Nível 0** (posicao=0): 1 nó
   - **Nível 1** (posicao=1): n escolhas possíveis
   - **Nível 2** (posicao=2): n-1 escolhas para cada caminho do nível 1 → n(n-1)
   - **Nível 3** (posicao=3): n-2 escolhas → n(n-1)(n-2)
   - ...
   - **Nível n-1**: 2 escolhas → n!

4. **Número Total de Nós na Árvore**:
   ```
   Total = n + n(n-1) + n(n-1)(n-2) + ... + n!
        ≤ n! + n! + ... + n!
        ≤ n × n!
        = O(n!)
   ```

5. **Operações em Cada Nó**:
   - Em cada nó da árvore, executamos `eh_seguro` que é O(n)
   - Portanto, a complexidade total é: **O(n!) × O(n) = O(n! × n)**

#### **Crescimento da Complexidade:**

| Vértices (n) | Operações (aproximadas) |
|--------------|------------------------|
| 5            | 600                    |
| 10           | 36.288.000             |
| 15           | 1,96 × 10¹³            |
| 20           | 4,86 × 10¹⁹            |
| 25           | 3,88 × 10²⁶            |

**Observação**: O crescimento é **extremamente rápido** (fatorial), tornando o problema intratável para grafos com muitos vértices.

---

### 3. Aplicação do Teorema Mestre

#### O que é o Teorema Mestre?

O Teorema Mestre é usado para determinar a complexidade de algoritmos recursivos na forma:

```
T(n) = a × T(n/b) + f(n)
```

onde:
- **a**: número de subproblemas recursivos
- **b**: fator de redução do tamanho do problema
- **f(n)**: custo fora da recursão

#### É possível aplicar ao Caminho Hamiltoniano?

**Resposta: NÃO**

##### **Justificativa:**

O Teorema Mestre se aplica apenas a algoritmos com **divisão e conquista** que possuem:
1. **Subproblemas de tamanho igual**: T(n/b)
2. **Número constante de subproblemas**: a
3. **Redução regular do problema**: n → n/b

**Nosso algoritmo NÃO atende esses critérios:**

1. **Não há divisão regular**:
   - Cada chamada recursiva passa de (n, pos) para (n, pos+1)
   - O tamanho do problema não é dividido por um fator constante
   - A recursão não segue T(n/b)

2. **Número variável de subproblemas**:
   - Em cada nível, o número de ramificações muda
   - Nível 1: n ramificações
   - Nível 2: n-1 ramificações
   - Não temos um 'a' constante

3. **Estrutura de Backtracking vs Divisão e Conquista**:
   ```
   Divisão e Conquista (Merge Sort):
   MergeSort(array):
       divide array em 2 metades
       MergeSort(metade1)  # T(n/2)
       MergeSort(metade2)  # T(n/2)
       merge()             # O(n)
   → T(n) = 2T(n/2) + O(n) ✓ Teorema Mestre aplicável
   
   Backtracking (Caminho Hamiltoniano):
   Backtrack(pos):
       para cada vertice:
           Backtrack(pos+1)  # Não é T(n/2)!
   → Não segue a forma do Teorema Mestre ✗
   ```

#### **Métodos Adequados para Análise:**

Para o nosso algoritmo de backtracking, usamos:
- ✓ **Contagem de operações** (usado neste projeto)
- ✓ **Análise da árvore de recursão** (usado neste projeto)
- ✓ **Indução matemática**
- ✗ Teorema Mestre (não aplicável)

---

### 4. Análise dos Casos de Complexidade

#### Diferenças entre os Casos

##### **Melhor Caso: Θ(n)**

**Quando ocorre:**
- O primeiro vértice escolhido já forma um Caminho Hamiltoniano
- Grafo é um caminho simples: 0 → 1 → 2 → ... → n-1

**Exemplo:**
```
Grafo: 0 → 1 → 2 → 3
Primeira tentativa: [0, 1, 2, 3] ✓ Sucesso imediato!
```

**Análise:**
- Apenas n escolhas corretas sucessivas
- Cada verificação `eh_seguro`: O(n)
- Total: n × O(n) = **O(n²)**, mas como o caminho é direto, na prática é **Θ(n)**

##### **Caso Médio: O(n! × n)**

**Quando ocorre:**
- Grafos aleatórios típicos
- Algumas tentativas de backtracking são necessárias

**Características:**
- Explora uma fração da árvore de recursão
- Depende da densidade do grafo:
  - Grafos mais densos: mais caminhos possíveis → mais rápido
  - Grafos esparsos: menos caminhos → mais backtracking

**Análise Probabilística:**
- Para grafos aleatórios, o tempo esperado ainda é exponencial
- Pode ser melhor que o pior caso, mas não significativamente
- Complexidade esperada: **O(n! × n)** mesmo no caso médio

##### **Pior Caso: O(n! × n)**

**Quando ocorre:**
- Não existe Caminho Hamiltoniano
- Grafo completo onde é necessário explorar todas as permutações

**Exemplo:**
```
Grafo desconexo:
0 -- 1    2 -- 3

Não há caminho entre as componentes.
O algoritmo tentará TODAS as permutações antes de concluir.
```

**Análise:**
- Explora toda a árvore de recursão
- Tenta todas as n! permutações possíveis
- Cada verificação leva O(n)
- Total: **O(n! × n)**

#### **Comparação Visual dos Casos:**

```
Melhor Caso (Θ(n)):
Tempo │
      │    •────────•────────•  (crescimento linear)
      │   /
      │  /
      │ /
      │/
      └────────────────────────────── Vértices (n)

Caso Médio e Pior Caso (O(n! × n)):
Tempo │
      │                          •
      │                     •
      │               •
      │          •
      │      •
      │   •
      │ •• (crescimento fatorial - explode!)
      └────────────────────────────── Vértices (n)
```

#### **Impacto no Desempenho:**

1. **Para Grafos Pequenos (n ≤ 10)**:
   - Todos os casos são aceitáveis
   - Diferença entre melhor e pior caso é perceptível mas gerenciável

2. **Para Grafos Médios (10 < n ≤ 20)**:
   - Melhor caso: ainda rápido (milissegundos)
   - Pior caso: pode levar segundos ou minutos

3. **Para Grafos Grandes (n > 20)**:
   - Melhor caso: ainda viável (segundos)
   - Pior caso: **intratável** (anos ou séculos!)

#### **Estratégias de Otimização:**

Para melhorar o desempenho prático:

1. **Poda Inteligente**:
   - Adicionar heurísticas para descartar caminhos impossíveis cedo
   - Verificar conectividade antes de explorar

2. **Ordenação de Vértices**:
   - Tentar primeiro vértices com menos grau (menos conexões)
   - Reduz backtracking

3. **Algoritmos Aproximados**:
   - Para grafos grandes, usar heurísticas que encontram "caminhos bons" em vez de ótimos
   - Algoritmos genéticos, simulated annealing

4. **Programação Dinâmica com Bitmask**:
   - Complexidade: O(n² × 2ⁿ) - melhor que O(n! × n) para n > 10
   - Trade-off: usa mais memória

**Conclusão**: O algoritmo de backtracking é adequado para grafos pequenos e médios, mas se torna impraticável para grafos grandes. Em aplicações reais, geralmente usamos heurísticas ou algoritmos aproximados.

---

## 📝 Exemplos de Execução

### Exemplo 1: Grafo Não Orientado

**Entrada:**
```
Vértices: 0, 1, 2, 3, 4
Arestas: (0,1), (1,2), (2,3), (3,4), (1,3), (0,3)
```

**Saída:**
```
✓ Caminho Hamiltoniano encontrado: 0 → 1 → 2 → 3 → 4
```

### Exemplo 2: Grafo Orientado

**Entrada:**
```
Vértices: 0, 1, 2, 3
Arestas direcionadas: 0→1, 1→2, 2→3, 0→2
```

**Saída:**
```
✓ Caminho Hamiltoniano encontrado: 0 → 1 → 2 → 3
```

### Exemplo 3: Grafo Desconexo (Sem Caminho)

**Entrada:**
```
Vértices: 0, 1, 2, 3, 4
Arestas: (0,1), (1,2), (3,4)
```

**Saída:**
```
✗ Não existe Caminho Hamiltoniano neste grafo.
```

### Exemplo 4: Grafo Completo

**Entrada:**
```
Vértices: 0, 1, 2, 3, 4, 5
Arestas: Todos os vértices conectados entre si
```

**Saída:**
```
✓ Caminho Hamiltoniano encontrado: 0 → 1 → 2 → 3 → 4 → 5
```

---

## 👨‍💻 Autor

**Mateus Faissal**

Projeto desenvolvido para a disciplina de Fundamentos de Projeto e Análise de Algoritmos (FPAA).

---

## 📚 Referências

- CORMEN, T. H. et al. **Algoritmos: Teoria e Prática**. 3ª ed. Elsevier, 2012.
- KARP, R. M. **Reducibility among Combinatorial Problems**. In: Complexity of Computer Computations, 1972.
- Notas de Aula: **AULA 02_Introdução à teoria da complexidade.pdf**
- Repositório de Referência: [Fundamentos de Projeto e Análise de Algoritmos](https://github.com/joaopauloaramuni/fundamentos-de-projeto-e-analise-de-algoritmos)

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

**Desenvolvido com ❤️ por Mateus Faissal**
