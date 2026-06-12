"""Sistema de recomendación de productos con A*.

Este script modela cada producto como un nodo de un grafo simplificado donde
todos los productos se conectan entre sí. El algoritmo A* se usa para encontrar
el camino con menor costo entre un producto de origen y uno de destino.

En este contexto, el "costo" representa fricción para recomendar un producto:
cuanto menor es la probabilidad de conversión, mayor es el costo.
"""

from __future__ import annotations

from dataclasses import dataclass
from heapq import heappop, heappush
from itertools import count
from typing import Dict, List, Optional, Tuple


@dataclass(frozen=True)
class Producto:
	"""Representa un producto del sistema de recomendación.

	Attributes:
		nombre: Nombre visible del producto.
		categoria: Categoría comercial del producto.
		probabilidad_conversion: Valor entre 0 y 1. Un valor más alto indica
			una mayor probabilidad de conversión.
	"""

	nombre: str
	categoria: str
	probabilidad_conversion: float

	def __post_init__(self) -> None:
		if not 0.0 <= self.probabilidad_conversion <= 1.0:
			raise ValueError(
				f"La probabilidad de conversión de {self.nombre!r} debe estar entre 0 y 1."
			)


class AStarRecommendation:
	"""Sistema de recomendación basado en A* para un grafo completamente conectado.

	La implementación es intencionalmente simple para fines educativos. Cada
	producto puede conectarse con todos los demás y el algoritmo prioriza los
	caminos que atraviesan productos con mayor probabilidad de conversión.
	"""

	def __init__(self) -> None:
		self._productos: Dict[str, Producto] = {}

	def agregar_producto(self, producto: Producto) -> None:
		"""Agrega o reemplaza un producto en el grafo simplificado."""

		self._productos[producto.nombre] = producto

	def agregar_productos(self, productos: List[Producto]) -> None:
		"""Agrega una lista de productos al sistema."""

		for producto in productos:
			self.agregar_producto(producto)

	def heuristica(self, producto: Producto) -> float:
		"""Calcula la heurística del nodo.

		Se usa la fricción estimada del producto: cuanto mayor es la probabilidad
		de conversión, menor es el valor heurístico.
		"""

		return 1.0 - producto.probabilidad_conversion

	def costo_transicion(self, origen: Producto, destino: Producto) -> float:
		"""Calcula el costo de moverse entre dos productos.

		En esta versión simplificada, el costo depende de la probabilidad de
		conversión del producto de destino. Si el producto convierte mejor,
		aporta menos fricción al recorrido.
		"""

		del origen
		return 1.0 - destino.probabilidad_conversion

	def encontrar_mejor_camino(
		self, producto_origen: str, producto_destino: str
	) -> Tuple[List[Producto], float]:
		"""Encuentra el mejor camino entre dos productos usando A*.

		Args:
			producto_origen: Nombre del producto inicial.
			producto_destino: Nombre del producto objetivo.

		Returns:
			Una tupla con la ruta encontrada y su costo total.

		Raises:
			KeyError: Si alguno de los productos no existe.
			ValueError: Si origen y destino son el mismo producto.
		"""

		if producto_origen not in self._productos:
			raise KeyError(f"No existe el producto de origen: {producto_origen!r}")
		if producto_destino not in self._productos:
			raise KeyError(f"No existe el producto de destino: {producto_destino!r}")
		if producto_origen == producto_destino:
			raise ValueError("El origen y el destino deben ser productos distintos.")

		inicio = self._productos[producto_origen]
		objetivo = self._productos[producto_destino]

		abiertos: List[Tuple[float, int, str]] = []
		desempate = count()
		heappush(abiertos, (self.heuristica(inicio), next(desempate), inicio.nombre))

		padres: Dict[str, Optional[str]] = {inicio.nombre: None}
		costo_g: Dict[str, float] = {inicio.nombre: 0.0}
		cerrados: set[str] = set()

		while abiertos:
			_, _, nombre_actual = heappop(abiertos)

			if nombre_actual in cerrados:
				continue

			if nombre_actual == objetivo.nombre:
				return self._reconstruir_camino(padres, nombre_actual), costo_g[nombre_actual]

			cerrados.add(nombre_actual)
			producto_actual = self._productos[nombre_actual]

			for nombre_vecino, vecino in self._productos.items():
				if nombre_vecino == nombre_actual:
					continue

				costo_tentativo = costo_g[nombre_actual] + self.costo_transicion(producto_actual, vecino)

				if costo_tentativo < costo_g.get(nombre_vecino, float("inf")):
					padres[nombre_vecino] = nombre_actual
					costo_g[nombre_vecino] = costo_tentativo
					prioridad = costo_tentativo + self.heuristica(vecino)
					heappush(abiertos, (prioridad, next(desempate), nombre_vecino))

		raise RuntimeError("No fue posible encontrar un camino entre los productos.")

	def _reconstruir_camino(
		self, padres: Dict[str, Optional[str]], nombre_final: str
	) -> List[Producto]:
		camino: List[Producto] = []
		nodo_actual: Optional[str] = nombre_final

		while nodo_actual is not None:
			camino.append(self._productos[nodo_actual])
			nodo_actual = padres.get(nodo_actual)

		camino.reverse()
		return camino


def mostrar_camino(camino: List[Producto], costo_total: float) -> None:
	"""Imprime la ruta encontrada de forma legible."""

	print("Ruta recomendada:")
	for indice, producto in enumerate(camino, start=1):
		print(
			f"{indice}. {producto.nombre} | categoría: {producto.categoria} | "
			f"conversión: {producto.probabilidad_conversion:.2f}"
		)
	print(f"Costo total estimado: {costo_total:.2f}")


if __name__ == "__main__":
	recomendador = AStarRecommendation()

	productos = [
		Producto("Notebook Gamer", "Electrónica", 0.82),
		Producto("Mouse Inalámbrico", "Accesorios", 0.68),
		Producto("Silla Ergonómica", "Muebles", 0.74),
		Producto("Monitor 27 pulgadas", "Electrónica", 0.79),
		Producto("Teclado Mecánico", "Accesorios", 0.88),
		Producto("Auriculares Bluetooth", "Audio", 0.71),
	]

	recomendador.agregar_productos(productos)

	camino, costo = recomendador.encontrar_mejor_camino("Notebook Gamer", "Auriculares Bluetooth")
	mostrar_camino(camino, costo)
