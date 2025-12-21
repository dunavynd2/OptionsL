from py_vollib.black_scholes import black_scholes
from py_vollib.black_scholes.implied_volatility import implied_volatility
from py_vollib.black_scholes.greeks.analytical import vega

def price_black_scholes(spot, strike, T, r, vol):
    price = black_scholes('c', spot, strike, T, vol, r)
    return price

def get_iv(market_premium, spot, strike, T, r):
    return implied_volatility(market_premium, 'c', spot, strike, T, r)

def get_vega(spot, strike, T, vol, r):
    return vega('c', spot, strike, T, vol, r)
