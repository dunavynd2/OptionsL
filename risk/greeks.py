from models.exotic import price_asian_mc

def delta_mc(spot, strike, rate, vol, T, n_sim=10000, epsilon=1e-2):
    price_up = price_asian_mc(spot+epsilon, strike, rate, vol, T, n_sim)
    price_down = price_asian_mc(spot-epsilon, strike, rate, vol, T, n_sim)
    return (price_up - price_down) / (2*epsilon)
