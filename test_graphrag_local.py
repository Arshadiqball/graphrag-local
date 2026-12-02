import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import graphrag_local as m
class T(unittest.TestCase):
    def test_neighbors(self):
        graph = m.GraphRAG()
        graph.add_sentence("Ada built the Engine.", ["Ada", "Engine"])
        self.assertEqual(graph.neighbors("Ada")["neighbors"], ["Engine"])
    def test_missing_entity_text(self):
        with self.assertRaises(ValueError):
            m.GraphRAG().add_sentence("Ada built it.", ["Ada", "Engine"])
    def test_unknown(self):
        graph = m.GraphRAG()
        graph.add_sentence("Ada built the Engine.", ["Ada", "Engine"])
        with self.assertRaises(KeyError):
            graph.neighbors("Grace")
