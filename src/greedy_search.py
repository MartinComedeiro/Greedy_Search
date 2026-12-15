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


def greedy_search_global(needed_states, stations):
    uncovered_states = set(needed_states)
    available_stations = dict(stations)

    stations_needed = []
    gradients = []
    num_states_covered = []

    while uncovered_states:
        best_station = None
        best_new_states = set()

        for station, states in available_stations.items():
            new_states = states & uncovered_states
            if len(new_states) > len(best_new_states):
                best_station = station
                best_new_states = new_states

        if best_station is None:
            raise ValueError(
                f"No hay estaciones que cubran estos estados: {uncovered_states}"
            )

        stations_needed.append(best_station)
        gradients.append(len(best_new_states))
        uncovered_states -= best_new_states
        num_states_covered.append(len(needed_states) - len(uncovered_states))
        del available_stations[best_station]

    return stations_needed, gradients, num_states_covered