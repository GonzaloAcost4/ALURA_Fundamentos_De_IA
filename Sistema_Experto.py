"""
Sistema Experto didáctico (diagnóstico respiratorio simple).

Clases:
- BaseDeConocimiento: almacena hechos y reglas.
- SistemaExperto: aplica reglas de forma iterativa y guarda trazas
  explicando qué regla llevó a qué conclusión.

Este script es intencionalmente simple para fines educativos.
"""

from typing import List, Tuple


class BaseDeConocimiento:
    """Gestiona hechos y reglas.

    Hechos: lista de strings (p. ej. "fiebre alta").
    Reglas: lista de tuplas (condiciones: list[str], conclusion: str, nombre: str opcional).
    """

    def __init__(self):
        self.hechos: List[str] = []
        self.reglas: List[Tuple[List[str], str, str]] = []

    def agregar_hecho(self, hecho: str):
        """Agrega un hecho si no existe (evita duplicados)."""
        if hecho not in self.hechos:
            self.hechos.append(hecho)

    def agregar_regla(self, condicion: List[str], conclusion: str, nombre: str = ""):
        """Agrega una regla. `nombre` ayuda a explicar el razonamiento."""
        self.reglas.append((condicion, conclusion, nombre or f"{condicion} -> {conclusion}"))


class SistemaExperto:
    """Motor de inferencia simple por encadenamiento hacia adelante.

    Repite la aplicación de reglas hasta que no se generan nuevos hechos.
    Guarda trazas para explicar qué reglas se aplicaron.
    """

    def __init__(self, base: BaseDeConocimiento):
        self.base = base
        # Lista de (regla_nombre, condiciones, conclusion)
        self.trazas: List[Tuple[str, List[str], str]] = []

    def inferir(self):
        """Ejecuta el proceso de inferencia y registra trazas.

        Devuelve la lista final de hechos.
        """
        nuevos = True
        while nuevos:
            nuevos = False
            for condicion, conclusion, nombre in self.base.reglas:
                # Si todas las condiciones están presentes
                if all(c in self.base.hechos for c in condicion):
                    if conclusion not in self.base.hechos:
                        # Registrar la nueva conclusión y la traza
                        self.base.hechos.append(conclusion)
                        self.trazas.append((nombre, condicion, conclusion))
                        nuevos = True
        return self.base.hechos

    def explicar(self):
        """Imprime una explicación paso a paso de las inferencias realizadas."""
        if not self.trazas:
            print("No se aplicaron reglas (ningún nuevo hecho inferido).")
            return

        print("Trazas de inferencia:")
        for i, (nombre, condiciones, conclusion) in enumerate(self.trazas, start=1):
            cond_text = " y ".join(condiciones)
            print(f"{i}. Regla: {nombre}")
            print(f"   Si {cond_text} => entonces {conclusion}")


def ejemplo_prueba():
    """Crea una base con reglas y hechos de ejemplo y ejecuta el motor."""
    base = BaseDeConocimiento()

    # Hechos reportados por el paciente (entrada)
    base.agregar_hecho("fiebre alta")
    base.agregar_hecho("tos")
    base.agregar_hecho("dificultad para respirar")

    # Reglas simples (ejemplos educativos)
    base.agregar_regla(["fiebre alta", "tos"], "infección respiratoria", "R1: fiebre+tOS->infección")
    base.agregar_regla(["infección respiratoria", "dificultad para respirar"], "neumonía", "R2: infección+dificultad->neumonía")

    # Motor experto
    sistema = SistemaExperto(base)
    hechos_finales = sistema.inferir()

    # Salida didáctica
    print("Hechos iniciales y inferidos:")
    for hecho in hechos_finales:
        print(f"- {hecho}")

    print()
    sistema.explicar()


if __name__ == "__main__":
    ejemplo_prueba()
