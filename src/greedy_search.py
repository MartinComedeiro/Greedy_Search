import matplotlib.pyplot as plt

needed_states = {
    "MT", "WA", "OR", "ID",
    "CA", "NV", "UT", "AZ",
    "NM", "TX", "OK", "KS",
    "CO", "NE", "SD", "WY",
    "ND", "IA", "MN", "MO",
    "AR", "LA",
}

stations = {
    "kone": {"ID", "NV", "UT"},
    "ktwo": {"WA", "ID", "MT"},
    "kthree": {"OR", "NV", "CA"},
    "kfour": {"NV", "UT"},
    "kfive": {"CA", "AZ"},
    "ksix": {"NM", "TX", "OK"},
    "kseven": {"OK", "KS", "CO"},
    "keight": {"KS", "CO", "NE"},
    "knine": {"NE", "SD", "WY"},
    "kten": {"ND", "IA"},
    "keleven": {"MN", "MO", "AR"},
    "ktwelve": {"LA"},
    "kthirteen": {"MO", "AR"},
}



"""Selecciona estaciones vorazmente hasta cubrir todos los estados.

    En cada iteración elige la estación disponible que cubre más estados aún
    pendientes. No modifica los conjuntos ni el diccionario recibidos.

    Args:
        needed_states: Estados que deben quedar cubiertos.
        stations: Diccionario que relaciona cada estación con sus estados.

    Returns:
        Una tupla con las estaciones seleccionadas, los estados nuevos
        cubiertos en cada paso y el total acumulado de estados cubiertos.

    Raises:
        ValueError: Si las estaciones disponibles no pueden cubrir algún estado.
    """
def greedy_search_global(needed_states, stations):
    uncovered_states = set(needed_states)
    available_stations = dict(stations)

    # Guarda las estaciones elegidas, en el orden en que se seleccionan.
    stations_needed = []

    # Guarda cuántos estados nuevos aporta cada estación.
    gradients = []

    # Guarda el total acumulado de estados cubiertos tras cada elección.
    num_states_covered = []

    # Repite el proceso mientras todavía haya estados sin cubrir.
    while uncovered_states:

        # Aún no se ha encontrado una estación que mejore la cobertura.
        best_station = None

        # Empieza sin estados nuevos para comparar las estaciones candidatas.
        best_new_states = set()

        # Examina cada estación que todavía no se ha seleccionado.
        for station, states in available_stations.items():

            # Calcula qué estados de esta estación siguen pendientes de cobertura.
            new_states = states & uncovered_states

            # Si aporta más estados nuevos que la mejor candidata actual, la sustituye.
            if len(new_states) > len(best_new_states):

                # Recuerda el nombre de la estación con mayor aporte hasta ahora.
                best_station = station

                # Recuerda los estados pendientes que cubriría esa estación.
                best_new_states = new_states

        # Si no hay estación capaz de cubrir estados pendientes, no se puede completar la cobertura.
        if best_station is None:
            # Informa qué estados quedan imposibles de cubrir con las estaciones recibidas.
            raise ValueError(
                f"No hay estaciones que cubran estos estados: {uncovered_states}"
            )

        # Añade la estación elegida a la solución.
        stations_needed.append(best_station)

        # Registra cuántos estados nuevos cubre esta estación.
        gradients.append(len(best_new_states))

        # Marca como cubiertos los estados que aporta la estación elegida.
        uncovered_states -= best_new_states

        # Calcula y registra cuántos estados están cubiertos en total.
        num_states_covered.append(len(needed_states) - len(uncovered_states))
        
        # Quita la estación elegida para no volver a considerarla.
        del available_stations[best_station]

    # Devuelve estaciones elegidas, aportes individuales y cobertura acumulada.
    return stations_needed, gradients, num_states_covered




"""
    Muestra en una gráfica de barras la cobertura acumulada por estación.

    Args:
        stations_needed: Estaciones seleccionadas, en el orden de selección.
        num_states_covered: Total de estados cubiertos tras cada selección.
        total_states: Número total de estados requeridos, usado para ajustar
            el límite vertical de la gráfica.
"""
def plot_global_results(stations_needed, num_states_covered, total_states):
    plt.bar(stations_needed, num_states_covered)
    plt.xlabel("Estaciones seleccionadas")
    plt.ylabel("Estados cubiertos en total")
    plt.title("Cobertura de la búsqueda ávida global")
    plt.ylim(0, total_states + 1)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    stations_needed, gradients, num_states_covered = greedy_search_global(
        needed_states, stations
    )
    print("Estaciones seleccionadas:", stations_needed)
    print("Estados nuevos por estación:", gradients)
    print("Cobertura acumulada:", num_states_covered)

    plot_global_results(
        stations_needed,
        num_states_covered,
        len(needed_states),
    )