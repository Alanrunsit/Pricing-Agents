import numpy as np


a = 2
a0 = 0
mu = 0.25

def demand(price, rival_price):
    firm = np.exp((a-price)/mu)
    rival = np.exp((a-rival_price)/mu)
    nothing = np.exp(a0/mu)
    total = firm + rival + nothing
    return firm / total

if __name__ == "__main__":
    price = 2
    rival_price = 2
    print(demand(price, rival_price))

