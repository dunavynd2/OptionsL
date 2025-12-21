import unittest
from models.black_scholes import price_black_scholes

class TestBlackScholes(unittest.TestCase):
    def test_price(self):
        price = price_black_scholes(100, 100, 0.1, 0.01, 0.2)
        self.assertTrue(price > 0)

if __name__ == '__main__':
    unittest.main()
