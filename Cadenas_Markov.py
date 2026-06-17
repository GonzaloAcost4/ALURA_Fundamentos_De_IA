import numpy as np


# Posibles estados del clima.
states = ["Soleado", "Nublado", "Lluvioso"]

# Matriz de transición: cada fila representa el estado actual
# y cada columna la probabilidad de pasar al siguiente estado.
transition_matrix = [
	[0.8, 0.15, 0.05],
	[0.2, 0.6, 0.2],
	[0.25, 0.25, 0.5],
]


def get_state_index(state):
	# Devuelve la posición del estado dentro de la lista.
	return states.index(state)


def predict_weather(initial_state, num_days):
	# Validación mínima para que el ejemplo sea más robusto.
	if initial_state not in states:
		raise ValueError(f"Estado inválido: {initial_state}")
	if num_days < 1:
		raise ValueError("num_days debe ser al menos 1")

	# El pronóstico siempre empieza con el estado inicial.
	current_state = initial_state
	forecast = [current_state]

	# Para cada día siguiente, elegimos el nuevo estado según la fila correspondiente.
	for _ in range(num_days - 1):
		current_index = get_state_index(current_state)
		next_state = np.random.choice(states, p=transition_matrix[current_index])
		forecast.append(next_state)
		current_state = next_state

	return forecast


if __name__ == "__main__":
	initial_state = "Soleado"
	num_days = 10
	forecast = predict_weather(initial_state, num_days)

	# Mostramos el resultado de forma simple y legible.
	print(f"Estado inicial: {initial_state}")
	print("Predicción para los próximos días:")
	for day, state in enumerate(forecast, start=1):
		print(f"Día {day}: {state}")
