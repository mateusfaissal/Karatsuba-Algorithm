class GrafoHamiltoniano:
    
    def __init__(self, num_vertices, orientado=False):
        self.num_vertices = num_vertices
        self.adjacencia = [[0 for _ in range(num_vertices)] 
                          for _ in range(num_vertices)]
        self.orientado = orientado
    
    def adicionar_aresta(self, origem, destino):
        self.adjacencia[origem][destino] = 1
        if not self.orientado:
            self.adjacencia[destino][origem] = 1
    
    def eh_seguro(self, vertice, posicao, caminho):
        if self.adjacencia[caminho[posicao - 1]][vertice] == 0:
            return False
        if vertice in caminho:
            return False
        return True
    
    def backtracking_hamiltoniano(self, caminho, posicao):
        if posicao == self.num_vertices:
            return True
        
        for vertice in range(self.num_vertices):
            if self.eh_seguro(vertice, posicao, caminho):
                caminho[posicao] = vertice
                if self.backtracking_hamiltoniano(caminho, posicao + 1):
                    return True
                caminho[posicao] = -1
        
        return False
    
    def encontrar_caminho_hamiltoniano(self, vertice_inicial=None):
        if vertice_inicial is not None:
            caminho = [-1] * self.num_vertices
            caminho[0] = vertice_inicial
            if self.backtracking_hamiltoniano(caminho, 1):
                return caminho
            return None
        
        for inicio in range(self.num_vertices):
            caminho = [-1] * self.num_vertices
            caminho[0] = inicio
            if self.backtracking_hamiltoniano(caminho, 1):
                return caminho
        
        return None
    
    def imprimir_grafo(self):
        print("\nMatriz de Adjacência:")
        print("     ", end="")
        for i in range(self.num_vertices):
            print(f"{i:3}", end=" ")
        print()
        print("    " + "-" * (4 * self.num_vertices + 1))
        
        for i in range(self.num_vertices):
            print(f"{i:3} |", end=" ")
            for j in range(self.num_vertices):
                print(f"{self.adjacencia[i][j]:3}", end=" ")
            print()
    
    def obter_arestas(self):
        arestas = []
        for i in range(self.num_vertices):
            for j in range(self.num_vertices):
                if self.adjacencia[i][j] == 1:
                    if self.orientado:
                        arestas.append((i, j))
                    else:
                        if i < j:
                            arestas.append((i, j))
        return arestas


def exemplo_1():
    print("\n" + "="*60)
    print("EXEMPLO 1: Grafo não orientado com 5 vértices")
    print("="*60)
    
    grafo = GrafoHamiltoniano(5, orientado=False)
    arestas = [(0, 1), (1, 2), (2, 3), (3, 4), (1, 3), (0, 3)]
    
    print("\nArestas do grafo:")
    for origem, destino in arestas:
        grafo.adicionar_aresta(origem, destino)
        print(f"  {origem} -- {destino}")
    
    grafo.imprimir_grafo()
    
    print("\nProcurando Caminho Hamiltoniano...")
    caminho = grafo.encontrar_caminho_hamiltoniano()
    
    if caminho:
        print(f"✓ Caminho Hamiltoniano encontrado: {' → '.join(map(str, caminho))}")
    else:
        print("✗ Não existe Caminho Hamiltoniano neste grafo.")
    
    return grafo, caminho


def exemplo_2():
    print("\n" + "="*60)
    print("EXEMPLO 2: Grafo orientado com 4 vértices")
    print("="*60)
    
    grafo = GrafoHamiltoniano(4, orientado=True)
    arestas = [(0, 1), (1, 2), (2, 3), (0, 2)]
    
    print("\nArestas do grafo:")
    for origem, destino in arestas:
        grafo.adicionar_aresta(origem, destino)
        print(f"  {origem} → {destino}")
    
    grafo.imprimir_grafo()
    
    print("\nProcurando Caminho Hamiltoniano...")
    caminho = grafo.encontrar_caminho_hamiltoniano()
    
    if caminho:
        print(f"✓ Caminho Hamiltoniano encontrado: {' → '.join(map(str, caminho))}")
    else:
        print("✗ Não existe Caminho Hamiltoniano neste grafo.")
    
    return grafo, caminho


def exemplo_3():
    print("\n" + "="*60)
    print("EXEMPLO 3: Grafo sem Caminho Hamiltoniano")
    print("="*60)
    
    grafo = GrafoHamiltoniano(5, orientado=False)
    arestas = [(0, 1), (1, 2), (3, 4)]
    
    print("\nArestas do grafo:")
    for origem, destino in arestas:
        grafo.adicionar_aresta(origem, destino)
        print(f"  {origem} -- {destino}")
    
    grafo.imprimir_grafo()
    
    print("\nProcurando Caminho Hamiltoniano...")
    caminho = grafo.encontrar_caminho_hamiltoniano()
    
    if caminho:
        print(f"✓ Caminho Hamiltoniano encontrado: {' → '.join(map(str, caminho))}")
    else:
        print("✗ Não existe Caminho Hamiltoniano neste grafo.")
    
    return grafo, caminho


def exemplo_4():
    print("\n" + "="*60)
    print("EXEMPLO 4: Grafo completo com 6 vértices")
    print("="*60)
    
    grafo = GrafoHamiltoniano(6, orientado=False)
    
    print("\nArestas do grafo:")
    for i in range(6):
        for j in range(i + 1, 6):
            grafo.adicionar_aresta(i, j)
            print(f"  {i} -- {j}")
    
    grafo.imprimir_grafo()
    
    print("\nProcurando Caminho Hamiltoniano...")
    caminho = grafo.encontrar_caminho_hamiltoniano()
    
    if caminho:
        print(f"✓ Caminho Hamiltoniano encontrado: {' → '.join(map(str, caminho))}")
    else:
        print("✗ Não existe Caminho Hamiltoniano neste grafo.")
    
    return grafo, caminho


def main():
    print("\n╔════════════════════════════════════════════════════════════╗")
    print("║  ALGORITMO PARA ENCONTRAR CAMINHO HAMILTONIANO EM GRAFOS  ║")
    print("╚════════════════════════════════════════════════════════════╝")
    
    exemplos = [exemplo_1, exemplo_2, exemplo_3, exemplo_4]
    resultados = []
    
    for exemplo in exemplos:
        grafo, caminho = exemplo()
        resultados.append((grafo, caminho))
        print()
    
    print("\n" + "="*60)
    print("RESUMO DOS RESULTADOS")
    print("="*60)
    for i, (grafo, caminho) in enumerate(resultados, 1):
        status = "✓ Encontrado" if caminho else "✗ Não encontrado"
        print(f"Exemplo {i}: {status}")
        if caminho:
            print(f"  Caminho: {' → '.join(map(str, caminho))}")
    
    print("\n" + "="*60)
    print("Execução finalizada com sucesso!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
