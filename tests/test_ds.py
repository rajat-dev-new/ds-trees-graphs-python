import unittest
from src.lru_cache import LRUCache
from src.segment_tree_dsu import DisjointSetUnion, SegmentTree
from src.trie import Trie


class TestDataStructures(unittest.TestCase):
    def test_lru_cache_eviction_and_promotion(self) -> None:
        cache: LRUCache[str, int] = LRUCache(2)
        cache.put("a", 1)
        cache.put("b", 2)
        self.assertEqual(cache.get("a"), 1)
        cache.put("c", 3)  # Evicts "b"
        self.assertIsNone(cache.get("b"))
        self.assertEqual(cache.get("c"), 3)

    def test_trie_exact_and_prefix(self) -> None:
        trie = Trie()
        trie.insert("stockholm")
        self.assertTrue(trie.search("stockholm"))
        self.assertFalse(trie.search("stock"))
        self.assertTrue(trie.starts_with("stock"))

    def test_segment_tree_range_sum_and_update(self) -> None:
        st = SegmentTree([1, 3, 5, 7, 9])
        self.assertEqual(st.range_sum(1, 3), 15)
        st.update(2, 10)
        self.assertEqual(st.range_sum(1, 3), 20)

    def test_dsu_union_and_find(self) -> None:
        dsu = DisjointSetUnion(5)
        self.assertTrue(dsu.union(0, 1))
        self.assertTrue(dsu.union(1, 2))
        self.assertFalse(dsu.union(0, 2))
        self.assertEqual(dsu.find(0), dsu.find(2))
        self.assertNotEqual(dsu.find(0), dsu.find(4))


if __name__ == "__main__":
    unittest.main()
