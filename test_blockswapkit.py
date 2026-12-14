# test_blockswapkit.py
"""
Tests for BlockSwapKit module.
"""

import unittest
from blockswapkit import BlockSwapKit

class TestBlockSwapKit(unittest.TestCase):
    """Test cases for BlockSwapKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockSwapKit()
        self.assertIsInstance(instance, BlockSwapKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockSwapKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
