"""Segment Tree & Disjoint Set Union (Union-Find) implementations."""


class SegmentTree:
    """Supports O(log N) point updates and O(log N) range sum queries."""

    def __init__(self, nums: list[int]) -> None:
        self._n = len(nums)
        self._tree = [0] * (4 * max(1, self._n))
        if self._n > 0:
            self._build(nums, 1, 0, self._n - 1)

    def _build(self, nums: list[int], idx: int, left: int, right: int) -> None:
        if left == right:
            self._tree[idx] = nums[left]
            return
        mid = (left + right) // 2
        self._build(nums, 2 * idx, left, mid)
        self._build(nums, 2 * idx + 1, mid + 1, right)
        self._tree[idx] = self._tree[2 * idx] + self._tree[2 * idx + 1]

    def update(self, pos: int, value: int) -> None:
        self._update(1, 0, self._n - 1, pos, value)

    def _update(self, idx: int, left: int, right: int, pos: int, value: int) -> None:
        if left == right:
            self._tree[idx] = value
            return
        mid = (left + right) // 2
        if pos <= mid:
            self._update(2 * idx, left, mid, pos, value)
        else:
            self._update(2 * idx + 1, mid + 1, right, pos, value)
        self._tree[idx] = self._tree[2 * idx] + self._tree[2 * idx + 1]

    def range_sum(self, ql: int, qr: int) -> int:
        if self._n == 0 or ql > qr:
            return 0
        return self._query(1, 0, self._n - 1, ql, qr)

    def _query(self, idx: int, left: int, right: int, ql: int, qr: int) -> int:
        if ql <= left and right <= qr:
            return self._tree[idx]
        if qr < left or ql > right:
            return 0
        mid = (left + right) // 2
        return self._query(2 * idx, left, mid, ql, qr) + self._query(2 * idx + 1, mid + 1, right, ql, qr)


class DisjointSetUnion:
    """Union-Find with path compression and union by rank."""

    def __init__(self, size: int) -> None:
        self.parent = list(range(size))
        self.rank = [0] * size

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True
