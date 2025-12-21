import os
import sys
import logging
import yfinance as yf
import numpy as np
from datetime import datetime
from py_vollib.black_scholes.implied_volatility import implied_volatility
from py_vollib.black_scholes.greeks.analytical import vega
from py_vollib.black_scholes import black_scholes

# Logging setup
LOG_DIR = os.path.join(os.path.dirname(__file__), 'logs')
os.makedirs(LOG_DIR, exist_ok=True)
logging.basicConfig(
    filename=os.path.join(LOG_DIR, 'app.log'),
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s'
)

def fetch_spot(ticker):
    try:
        spot = yf.Ticker(ticker).history(period="1d")['Close'][-1]
        logging.info(f"Fetched spot price for {ticker}: {spot}")
        return spot
    except Exception as e:
        logging.error(f"Error fetching spot price for {ticker}: {e}")
        print(f"Error fetching spot price for {ticker}: {e}")
        sys.exit(1)

def fetch_expirations(ticker):
    try:
        expirations = yf.Ticker(ticker).options
        logging.info(f"Fetched expirations for {ticker}: {expirations}")
        return expirations
    except Exception as e:
        logging.error(f"Error fetching expirations for {ticker}: {e}")
        print(f"Error fetching expirations for {ticker}: {e}")
        sys.exit(1)

def fetch_option_chain(ticker, expiry):
    try:
        chain = yf.Ticker(ticker).option_chain(expiry)
        logging.info(f"Fetched option chain for {ticker} {expiry}")
        return chain.calls
    except Exception as e:
        logging.error(f"Error fetching option chain for {ticker} {expiry}: {e}")
        print(f"Error fetching option chain for {ticker} {expiry}: {e}")
        sys.exit(1)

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

def get_user_input():
    ticker = input("Enter ticker (e.g. SPY, BTC-USD): ").strip().upper()
    return ticker

def main():
    print("=== Enterprise Options Analysis CLI ===")
    ticker = get_user_input()
    spot = fetch_spot(ticker)
    expirations = fetch_expirations(ticker)
    
    print(f"\nSpot: {spot:.2f}")
    print("Next 3 Fridays:")
    
    # Filter for next 3 Fridays
    fridays = [exp for exp in expirations if datetime.strptime(exp, "%Y-%m-%d").weekday() == 4][:3]
    r = 0.01
    
    for expiry in fridays:
        calls = fetch_option_chain(ticker, expiry)
        strikes = sorted([strike for strike in calls['strike'].values if strike > spot])[:2]
        market_premiums = [calls[calls['strike'] == strike]['lastPrice'].values[0] for strike in strikes]
        
        dte = (datetime.strptime(expiry, "%Y-%m-%d") - datetime.today()).days
        T = dte / 252
        
        print(f"\nExpiration: {expiry} (DTE: {dte})")
        print("-"*95)
        print("| Strike | Model Premium | Market Premium | Prob. Profit | IV | Vega |")
        print("-"*95)
        
        for strike, market_premium in zip(strikes, market_premiums):
            vol = 0.2
            model_premium = black_scholes('c', spot, strike, T, vol, r)
            
            try:
                iv = implied_volatility(market_premium, 'c', spot, strike, T, r)
            except Exception:
                iv = np.nan
            
            vega_val = vega('c', spot, strike, T, iv if not np.isnan(iv) else vol, r)
            mc_premium, prob_profit, _ = monte_carlo_distribution(spot, r, iv if not np.isnan(iv) else vol, T, strike=strike)
            
            print(f"| {strike:6.2f} | {model_premium:13.2f} | {market_premium:14.2f} | {prob_profit*100:10.1f}% | {iv:6.2f} | {vega_val:5.2f} |")
        
        print("-"*95)

if __name__ == "__main__":
    main()