def wrongness(forecast, actual):
    total = 0

    for i in range(len(forecast)):
        miss = forecast[i] - actual[i]
        total = total + miss ** 2

    return total / len(forecast)