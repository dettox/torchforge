# test_torchforge.py
"""
Tests for torchforge module.
"""

import unittest
from torchforge import torchforge

class Testtorchforge(unittest.TestCase):
    """Test cases for torchforge class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = torchforge()
        self.assertIsInstance(instance, torchforge)
        
    def test_run_method(self):
        """Test the run method."""
        instance = torchforge()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
