import numpy as np

def antithetic_mc(spot, strike, rate, vol, T, n_sim=10000):
    Z = np.random.standard_normal(n_sim//2)
    Z = np.concatenate([Z, -Z])
    ST = spot * np.exp((rate - 0.5*vol**2)*T + vol*np.sqrt(T)*Z)
    payoff = np.maximum(ST - strike, 0)
    price = np.exp(-rate*T) * np.mean(payoff)
    return price
