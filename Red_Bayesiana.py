"""Ejemplo simple de red bayesiana para un cliente de tienda online.

Variables:
- HistorialCompras: 0 = no tiene historial, 1 = tiene historial
- TiempoEnElSitio: 0 = poco tiempo, 1 = mucho tiempo
- ClicoEnPromocion: 0 = no clico, 1 = clico
- Compra: 0 = no compra, 1 = compra
"""


probabilidades = {
	"HistorialCompras": {0: 0.7, 1: 0.3},
	"TiempoEnElSitio": {0: 0.6, 1: 0.4},
	"ClicoEnPromocion": {0: 0.8, 1: 0.2},
	"Compra": {
		(0, 0, 0): 0.1,
		(0, 0, 1): 0.3,
		(0, 1, 0): 0.2,
		(0, 1, 1): 0.6,
		(1, 0, 0): 0.4,
		(1, 0, 1): 0.7,
		(1, 1, 0): 0.8,
		(1, 1, 1): 0.9,
	},
}


def calcular_probabilidad_compra(evidencias):
	"""Devuelve la probabilidad de comprar o no comprar."""

	historial = evidencias["HistorialCompras"]
	tiempo = evidencias["TiempoEnElSitio"]
	promocion = evidencias["ClicoEnPromocion"]

	prob_compra = probabilidades["Compra"][(historial, tiempo, promocion)]
	prob_no_compra = 1 - prob_compra

	return {"Comprar": prob_compra, "No Comprar": prob_no_compra}


if __name__ == "__main__":
	evidencias = {
		"HistorialCompras": 1,
		"TiempoEnElSitio": 0,
		"ClicoEnPromocion": 1,
	}

	resultados = calcular_probabilidad_compra(evidencias)
	print("Probabilidades de Compra:")
	for resultado, probabilidad in resultados.items():
		print(f"{resultado}: {probabilidad:.2f}")
