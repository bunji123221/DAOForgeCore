# test_daoforgecore.py
"""
Tests for DAOForgeCore module.
"""

import unittest
from daoforgecore import DAOForgeCore

class TestDAOForgeCore(unittest.TestCase):
    """Test cases for DAOForgeCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DAOForgeCore()
        self.assertIsInstance(instance, DAOForgeCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DAOForgeCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
