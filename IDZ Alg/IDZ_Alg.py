import sys
import time
import random

# Велике число для позначення нескінченності (відсутність ребра)
INF = sys.maxsize

class DSU:
    """
    Система неперетинних множин (Disjoint Set Union)
    Використовується для алгоритму Крускала.
    """
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, i):
        """Знаходження кореня множини з оптимізацією стиснення шляху"""
        if self.parent[i] == i:
            return i
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def unite(self, i, j):
        """Об'єднання двох множин"""
        root_i = self.find(i)
        root_j = self.find(j)
        if root_i != root_j:
            self.parent[root_i] = root_j
            return True
        return False

def kruskal(n, edges):
    """
    Алгоритм Крускала.
    Оптимізований для розріджених графів.
    Складність: O(E log E) через сортування.
    """
    # Сортуємо ребра за вагою (w)
    # edges - це список кортежів (u, v, w)
    edges.sort(key=lambda x: x[2])
    
    dsu = DSU(n)
    mst_weight = 0
    edge_count = 0
    
    for u, v, w in edges:
        if dsu.unite(u, v):
            mst_weight += w
            edge_count += 1
            
    return mst_weight

def prim(n, matrix):
    """
    Алгоритм Прима.
    Реалізація для щільних графів (матриця суміжності).
    Складність: O(V^2).
    """
    mst_weight = 0
    selected = [False] * n
    min_e = [INF] * n
    
    min_e[0] = 0  # Починаємо з вершини 0
    
    for _ in range(n):
        v = -1
        
        # Шукаємо невідвідану вершину з мінімальною міткою
        for j in range(n):
            if not selected[j] and (v == -1 or min_e[j] < min_e[v]):
                v = j
        
        if min_e[v] == INF:
            return -1  # Граф незв'язний
            
        selected[v] = True
        mst_weight += min_e[v]
        
        # Оновлюємо відстані до сусідів
        for to in range(n):
            weight = matrix[v][to]
            # Якщо ребро існує (weight < INF) і воно коротше за поточне відоме
            if weight < INF and weight < min_e[to]:
                min_e[to] = weight
                
    return mst_weight

def main():
    print("=== Comparative Analysis: Prim vs Kruskal (Python) ===")
    
    try:
        V = int(input("Enter number of vertices (V): "))
        density = int(input("Enter graph density (0-100%): "))
    except ValueError:
        print("Please enter valid integers.")
        return

    # Генерація графа
    # Використовуємо і список ребер (для Крускала), і матрицю (для Прима)
    matrix = [[INF] * V for _ in range(V)]
    edges = []
    
    print(f"Generating graph ({V} vertices, {density}% density)...")
    
    for i in range(V):
        # Матриця симетрична, заповнюємо верхній трикутник
        for j in range(i + 1, V):
            if random.randint(0, 99) < density:
                w = random.randint(1, 100)
                matrix[i][j] = w
                matrix[j][i] = w
                edges.append((i, j, w))
    
    print(f"Graph generated. Total edges: {len(edges)}")
    
    # --- Тестування Прима ---
    start_time = time.time()
    prim_res = prim(V, matrix)
    end_time = time.time()
    prim_time = end_time - start_time
    
    # --- Тестування Крускала ---
    start_time = time.time()
    kruskal_res = kruskal(V, edges)
    end_time = time.time()
    kruskal_time = end_time - start_time
    
    # Виведення результатів
    print("\nResults:")
    print("-" * 48)
    print(f"| {'Algorithm':<10} | {'Weight':<15} | {'Time (sec)':<15} |")
    print("-" * 48)
    print(f"| {'Prim':<10} | {prim_res:<15} | {prim_time:.6f}          |")
    print(f"| {'Kruskal':<10} | {kruskal_res:<15} | {kruskal_time:.6f}          |")
    print("-" * 48)

if __name__ == "__main__":
    main()
