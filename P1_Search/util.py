import heapq
from collections import deque


class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop()

    def isEmpty(self):
        return len(self._items) == 0


class Queue:
    def __init__(self):
        self._items = deque()

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.popleft()

    def isEmpty(self):
        return len(self._items) == 0


class PriorityQueue:
    def __init__(self):
        self._heap = []
        self._count = 0

    def push(self, item, priority):
        heapq.heappush(self._heap, (priority, self._count, item))
        self._count += 1

    def pop(self):
        _, _, item = heapq.heappop(self._heap)
        return item

    def isEmpty(self):
        return len(self._heap) == 0

    def update(self, item, priority):
        for idx, (p, c, i) in enumerate(self._heap):
            if i == item:
                if p <= priority:
                    return
                del self._heap[idx]
                self._heap.append((priority, c, item))
                heapq.heapify(self._heap)
                return
        self.push(item, priority)


def manhattanDistance(xy1, xy2):
    return abs(xy1[0] - xy2[0]) + abs(xy1[1] - xy2[1])
