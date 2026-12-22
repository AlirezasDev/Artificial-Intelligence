class FruitShop:
    def __init__(self, name, fruitPrices):
        self.fruitPrices = fruitPrices
        self.name = name

    def getCostPerPound(self, fruit):
        return self.fruitPrices.get(fruit, None)

    def getPriceOfOrder(self, orderList):
        totalCost = 0.0
        for fruit, numPounds in orderList:
            costPerPound = self.getCostPerPound(fruit)
            if costPerPound is not None:
                totalCost += numPounds * costPerPound
        return totalCost

    def getName(self):
        return self.name
