import heapq


class Producto:
    def __init__(self, nombre, categoria, probabilidad_conversion):
        self.nombre = nombre
        self.categoria = categoria
        self.probabilidad_conversion = probabilidad_conversion

    def __repr__(self):
        return f"{self.nombre} ({self.categoria})"


class AStarRecommendation:
    def __init__(self, productos, heuristica):
        self.productos = productos
        self.heuristica = heuristica
        self.grafo = self.crear_grafo()

    def crear_grafo(self):
        grafo = {}
        for p in self.productos:
            grafo[p] = [q for q in self.productos if q != p]
        return grafo

    def a_star(self, inicio, objetivo):
        fila = []
        heapq.heappush(fila, (0 + self.heuristica(inicio), 0, inicio))
        visitados = set()
        padres = {inicio: None}

        while fila:
            _, g, actual = heapq.heappop(fila)

            if actual in visitados:
                continue

            visitados.add(actual)
            if actual == objetivo:
                break

            for vecino in self.grafo[actual]:
                if vecino in visitados:
                    continue
                nuevo_g = g + 1  # costo uniforme por salto
                padres.setdefault(vecino, actual)
                heapq.heappush(fila, (nuevo_g + self.heuristica(vecino), nuevo_g, vecino))

        # reconstruir camino incluyendo el inicio
        camino = []
        nodo = objetivo
        if nodo not in padres:
            return []
        while nodo is not None:
            camino.insert(0, nodo)
            nodo = padres.get(nodo)
        return camino


def heuristica(producto):
    # mantengo la idea: productos con mayor probabilidad son mejores
    # uso negativo para que A* prefiera probabilidades altas (menor f)
    return -producto.probabilidad_conversion


if __name__ == "__main__":
    productos = [
        Producto("Producto A", "Categoría 1", 0.9),
        Producto("Producto B", "Categoría 1", 0.8),
        Producto("Producto C", "Categoría 2", 0.7),
        Producto("Producto D", "Categoría 2", 0.6),
    ]

    recomendador = AStarRecommendation(productos, heuristica)
    inicio = productos[0]
    objetivo = productos[2]

    camino = recomendador.a_star(inicio, objetivo)

    print("Camino recomendado:")
    for p in camino:
        print(p)
