def pit_strategy(stops, total_laps):
    if stops == 1:
        return [total_laps // 2]
    if stops == 2:
        return [total_laps // 3, 2 * total_laps // 3]
    return []