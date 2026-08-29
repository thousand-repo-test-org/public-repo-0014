"""Streaming deduplication using a bloom filter with an exact fallback."""

from .filter import BloomFilter


class Deduplicator:
    """Yields only first-seen items. Bloom pre-filter keeps the exact set small:
    items the filter has definitely not seen skip the exact-set lookup."""

    def __init__(self, expected_items: int = 100_000):
        self._bloom = BloomFilter(expected_items)
        self._exact: set[str] = set()

    def is_new(self, item: str) -> bool:
        if item not in self._bloom:
            self._bloom.add(item)
            self._exact.add(item)
            return True
        if item in self._exact:
            return False
        self._bloom.add(item)
        self._exact.add(item)
        return True

    def filter_stream(self, items):
        for item in items:
            if self.is_new(item):
                yield item
