def latest_prices(updates):
    newest_day = {}
    prices = {}
    for update in updates:
        item = update["item"]
        day = update["day"]
        price = update["price"]
        if item not in newest_day or day > newest_day[item]:
            newest_day.setdefault(item, day)
            prices[item] = price
    return prices
