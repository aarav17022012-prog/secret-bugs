def heater(temperatures):
    result = []
    running = False
    for temperature in temperatures:
        if temperature < 18:
            running = True
        elif temperature > 22:
            running = False
        if running:
            result.append("on")
        else:
            result.append("off")
    return result
