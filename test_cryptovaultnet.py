# test_cryptovaultnet.py
"""
Tests for CryptoVaultNet module.
"""

import unittest
from cryptovaultnet import CryptoVaultNet

class TestCryptoVaultNet(unittest.TestCase):
    """Test cases for CryptoVaultNet class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoVaultNet()
        self.assertIsInstance(instance, CryptoVaultNet)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoVaultNet()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
