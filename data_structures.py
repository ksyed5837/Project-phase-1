from collections import defaultdict, OrderedDict
import heapq

user_items = defaultdict(set)
item_users = defaultdict(set)

def add_interaction(user_id, item_id):
    user_items[user_id].add(item_id)
    item_users[item_id].add(user_id)

class LRUCache:
    def __init__(self, capacity=1024):
        self.cap = capacity
        self.od = OrderedDict()

    def get(self, key):
        if key not in self.od:
            return None
        val = self.od.pop(key)
        self.od[key] = val
        return val

    def set(self, key, value):
        if key in self.od:
            self.od.pop(key)
        elif len(self.od) >= self.cap:
            self.od.popitem(last=False)
        self.od[key] = value

def topk_push(heap, k, score, item):
    if len(heap) < k:
        heapq.heappush(heap, (score, item))
    elif score > heap[0][0]:
        heapq.heapreplace(heap, (score, item))
