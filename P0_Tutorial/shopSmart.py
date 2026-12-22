def shopSmart(orderList, fruitShops):
    return min(fruitShops, key=lambda shop: shop.getPriceOfOrder(orderList))
