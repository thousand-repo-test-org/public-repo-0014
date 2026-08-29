"""Bloom filter with double hashing over sha256 halves."""

import hashlib
import math


class BloomFilter:
    def __init__(self, expected_items: int, false_positive_rate: float = 0.01):
        if expected_items <= 0:
            raise ValueError("expected_items must be positive")
        if not 0 < false_positive_rate < 1:
            raise ValueError("false_positive_rate must be in (0, 1)")
        self.size = max(8, int(-expected_items * math.log(false_positive_rate) / (math.log(2) ** 2)))
        self.num_hashes = max(1, round(self.size / expected_items * math.log(2)))
        self._bits = bytearray((self.size + 7) // 8)
        self.count = 0

    def _indexes(self, item: str):
        digest = hashlib.sha256(item.encode()).digest()
        h1 = int.from_bytes(digest[:16], "big")
        h2 = int.from_bytes(digest[16:], "big") | 1
        for i in range(self.num_hashes):
            yield (h1 + i * h2) % self.size

    def add(self, item: str) -> None:
        for idx in self._indexes(item):
            self._bits[idx // 8] |= 1 << (idx % 8)
        self.count += 1

    def __contains__(self, item: str) -> bool:
        return all(self._bits[i // 8] & (1 << (i % 8)) for i in self._indexes(item))

    def estimated_false_positive_rate(self) -> float:
        if self.count == 0:
            return 0.0
        fill = 1 - math.exp(-self.num_hashes * self.count / self.size)
        return fill ** self.num_hashes
