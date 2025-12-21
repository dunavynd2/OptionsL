import numpy as np

def monte_carlo_distribution(spot, rate, vol, T, n_sim=10000, strike=None):
    Z = np.random.standard_normal(n_sim)
    ST = spot * np.exp((rate - 0.5 * vol**2) * T + vol * np.sqrt(T) * Z)
    
    if strike is not None:
        payoff = np.maximum(ST - strike, 0)
        prob_profit = np.mean(payoff > 0)
        premium = np.exp(-rate * T) * np.mean(payoff)
        return premium, prob_profit, ST
    else:
        return ST
