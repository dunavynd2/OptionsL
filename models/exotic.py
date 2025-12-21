import numpy as np

def price_asian_mc(spot, strike, rate, vol, T, n_sim=10000, n_steps=252):
    dt = T / n_steps
    paths = np.zeros((n_sim, n_steps+1))
    paths[:,0] = spot
    
    for t in range(1, n_steps+1):
        Z = np.random.standard_normal(n_sim)
        paths[:,t] = paths[:,t-1] * np.exp((rate - 0.5*vol**2)*dt + vol*np.sqrt(dt)*Z)
    
    avg_price = np.mean(paths, axis=1)
    payoff = np.maximum(avg_price - strike, 0)
    price = np.exp(-rate*T) * np.mean(payoff)
    return price

def price_barrier_mc(spot, strike, rate, vol, T, barrier, n_sim=10000, n_steps=252):
    dt = T / n_steps
    paths = np.zeros((n_sim, n_steps+1))
    paths[:,0] = spot
    knocked_out = np.zeros(n_sim, dtype=bool)
    
    for t in range(1, n_steps+1):
        Z = np.random.standard_normal(n_sim)
        paths[:,t] = paths[:,t-1] * np.exp((rate - 0.5*vol**2)*dt + vol*np.sqrt(dt)*Z)
        knocked_out |= (paths[:,t] >= barrier)
    
    payoff = np.maximum(paths[:,-1] - strike, 0)
    payoff[knocked_out] = 0
    price = np.exp(-rate*T) * np.mean(payoff)
    return price

def price_lookback_mc(spot, strike, rate, vol, T, n_sim=10000, n_steps=252):
    dt = T / n_steps
    paths = np.zeros((n_sim, n_steps+1))
    paths[:,0] = spot
    
    for t in range(1, n_steps+1):
        Z = np.random.standard_normal(n_sim)
        paths[:,t] = paths[:,t-1] * np.exp((rate - 0.5*vol**2)*dt + vol*np.sqrt(dt)*Z)
    
    min_price = np.min(paths, axis=1)
    payoff = np.maximum(spot - min_price, 0)
    price = np.exp(-rate*T) * np.mean(payoff)
    return price
