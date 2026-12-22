fruitPrices = {
    "apples": 2.00,
    "oranges": 1.50,
    "pears": 1.75,
    "limes": 0.75,
    "strawberries": 1.00,
}


def buyLotsOfFruit(orderList):
    totalCost = 0.0
    for fruit, numPounds in orderList:
        if fruit not in fruitPrices:
            print(f"Error: {fruit} not found in fruitPrices.")
            return None
        totalCost += fruitPrices[fruit] * numPounds
    return totalCost
