# test_blockagent.py
"""
Tests for BlockAgent module.
"""

import unittest
from blockagent import BlockAgent

class TestBlockAgent(unittest.TestCase):
    """Test cases for BlockAgent class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockAgent()
        self.assertIsInstance(instance, BlockAgent)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockAgent()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
