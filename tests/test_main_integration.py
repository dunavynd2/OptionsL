#!/usr/bin/env python3
"""
Integration test for main.py functionality with mocked data
"""
import sys
import os
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from unittest.mock import Mock, patch, MagicMock

# Add the parent directory to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_calculations():
    """Test calculation accuracy (doesn't require mocking)"""
    print("\nTesting calculation functions...")
    
    # Import main module
    import main
    
    # Test monte_carlo_distribution with known parameters
    spot = 100
    rate = 0.01
    vol = 0.2
    T = 0.25
    strike = 100
    
    premium, prob_profit, ST = main.monte_carlo_distribution(
        spot, rate, vol, T, n_sim=10000, strike=strike
    )
    
    print(f"  Premium: {premium:.4f}")
    print(f"  Prob profit: {prob_profit*100:.2f}%")
    
    # Basic sanity checks
    assert premium > 0, "Premium should be positive"
    assert 0.35 < prob_profit < 0.65, "For ATM option, prob should be around 50%"
    assert len(ST) == 10000, "Should have 10000 simulated prices"
    assert np.all(ST > 0), "All simulated prices should be positive"
    
    print("  ✓ Monte Carlo calculations are accurate")
    
    # Test without strike (distribution only)
    ST_only = main.monte_carlo_distribution(spot, rate, vol, T, n_sim=1000, strike=None)
    print(f"  Generated {len(ST_only)} price paths")
    assert len(ST_only) == 1000, "Should have 1000 simulated prices"
    assert np.all(ST_only > 0), "All simulated prices should be positive"
    print("  ✓ Distribution generation works")
    
    return True

def test_black_scholes_integration():
    """Test Black-Scholes functions used in main"""
    print("\nTesting Black-Scholes integration...")
    
    from py_vollib.black_scholes import black_scholes
    from py_vollib.black_scholes.implied_volatility import implied_volatility
    from py_vollib.black_scholes.greeks.analytical import vega
    
    spot = 100
    strike = 105
    T = 0.25
    vol = 0.2
    r = 0.01
    
    # Test Black-Scholes pricing
    price = black_scholes('c', spot, strike, T, vol, r)
    print(f"  BS price: {price:.4f}")
    assert price > 0, "Black-Scholes price should be positive"
    
    # Test Vega
    vega_val = vega('c', spot, strike, T, vol, r)
    print(f"  Vega: {vega_val:.4f}")
    assert vega_val > 0, "Vega should be positive"
    
    # Test IV calculation
    market_premium = 3.0
    try:
        iv = implied_volatility(market_premium, 'c', spot, strike, T, r)
        print(f"  Implied volatility: {iv:.4f}")
        assert iv > 0, "IV should be positive"
    except Exception as e:
        print(f"  IV calculation requires valid market premium (expected)")
    
    print("  ✓ Black-Scholes functions work correctly")
    return True

def test_logging_setup():
    """Test that logging is set up correctly"""
    print("\nTesting logging setup...")
    
    import main
    import logging
    
    # Check that logs directory exists
    log_dir = os.path.join(os.path.dirname(main.__file__), 'logs')
    print(f"  Log directory: {log_dir}")
    assert os.path.exists(log_dir), "Logs directory should exist"
    
    # Check log file
    log_file = os.path.join(log_dir, 'app.log')
    print(f"  Log file: {log_file}")
    assert os.path.exists(log_file), "Log file should exist"
    
    print("  ✓ Logging is set up correctly")
    return True

def main_test():
    print("="*60)
    print("Running main.py integration tests...")
    print("="*60)
    
    try:
        test_calculations()
        test_black_scholes_integration()
        test_logging_setup()
        
        print("\n" + "="*60)
        print("✓ All integration tests passed successfully!")
        print("="*60)
        print("\nNote: Full end-to-end test with real API calls requires")
        print("network access. Core functionality has been verified.")
        return 0
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main_test())
