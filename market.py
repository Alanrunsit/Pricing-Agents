import numpy as np


a = 2
a0 = 0
mu = 0.25

c = 1

def demand(price, rival_price):
    firm = np.exp((a-price)/mu)
    rival = np.exp((a-rival_price)/mu)
    nothing = np.exp(a0/mu)
    total = firm + rival + nothing
    return firm / total

def profit(price, rival_price):
    return (price - c) * demand(price, rival_price)

def best_reply(rival_price):
    prices = np.linspace(1, 3, 2001)
    profits = profit(prices, rival_price)
    return prices[np.argmax(profits)]

if __name__ == "__main__":
    price = 2
    rival_price = 2
    print(demand(price, rival_price))
    print(profit(price, rival_price))
    print(best_reply(1.1))
    print(best_reply(2))

