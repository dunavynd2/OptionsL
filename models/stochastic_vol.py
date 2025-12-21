import numpy as np

def heston_mc(spot, strike, rate, v0, kappa, theta, xi, rho, T, n_sim=10000, n_steps=252):
    dt = T / n_steps
    S = np.full(n_sim, spot)
    v = np.full(n_sim, v0)
    
    for t in range(n_steps):
        Z1 = np.random.standard_normal(n_sim)
        Z2 = rho * Z1 + np.sqrt(1 - rho**2) * np.random.standard_normal(n_sim)
        # Use maximum to ensure non-negative variance (Feller condition handling)
        # Prevent negative values in sqrt by ensuring v*dt is non-negative
        v = np.maximum(v + kappa*(theta-v)*dt + xi*np.sqrt(np.maximum(v*dt, 0.0))*Z2, 0.0)
        S = S * np.exp((rate - 0.5*v)*dt + np.sqrt(np.maximum(v*dt, 0.0))*Z1)
    
    payoff = np.maximum(S - strike, 0)
    price = np.exp(-rate*T) * np.mean(payoff)
    return price
