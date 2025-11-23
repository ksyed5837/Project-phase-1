from data_structures import user_items, item_users, LRUCache, topk_push
import heapq

_cache = LRUCache(capacity=2048)

def get_recommendations(user_id, K=10):
    cached = _cache.get((user_id, K))
    if cached is not None:
        return cached

    seen = user_items[user_id]
    candidate_scores = {}

    for it in seen:
        for nbr in item_users[it]:
            if nbr == user_id:
                continue
            for it2 in user_items[nbr]:
                if it2 in seen:
                    continue
                candidate_scores[it2] = candidate_scores.get(it2, 0) + 1

    heap = []
    for it2, s in candidate_scores.items():
        topk_push(heap, K, s, it2)

    recs = [heapq.heappop(heap)[1] for _ in range(len(heap))]
    recs.reverse()
    _cache.set((user_id, K), recs)
    return recs
