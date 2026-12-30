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

def nash_price(start):
    x = start
    while True:
        new_x = best_reply(x)
        if abs(new_x - x) < 1e-6:
            break
        x = new_x
    return x

def monopoly_price():
    prices = np.linspace(1, 3, 2001)
    team_profits = 2 * profit(prices, prices)
    return prices[np.argmax(team_profits)]

if __name__ == "__main__":
    price = 2
    rival_price = 2

    print("Nash price starting from 2:", nash_price(2))
    print("Nash price starting from 1.1:", nash_price(1.1))
    print("Combined profit at 1.473:", 2 * profit(1.473, 1.473))
    print("Combined profit at 1.7:", 2 * profit(1.7, 1.7))
    print("Team price:", monopoly_price())
    cheat_price = best_reply(1.925)
    print("Profit for cheat price against 1.925:", profit(cheat_price,1.925))
    print("Profit for 1.925 against cheat price:", profit(1.925,cheat_price))
