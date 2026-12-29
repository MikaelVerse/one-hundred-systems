"""TF-IDF retrieval that only ever scores documents the caller may read."""
import math, re
from collections import Counter

def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())

class Index:
    def __init__(self):
        self.docs = []

    def add(self, doc_id, text, groups):
        self.docs.append((doc_id, Counter(tokens(text)), frozenset(groups)))

    def search(self, query, user_groups, k=3):
        visible = [d for d in self.docs if d[2] & set(user_groups)]
        n = len(visible)
        scores = []
        for doc_id, tf, _ in visible:
            score = 0.0
            for term in set(tokens(query)):
                df = sum(1 for _, other, _ in visible if term in other)
                if tf[term]:
                    score += (tf[term] / sum(tf.values())) * (math.log((1 + n) / (1 + df)) + 1)
            if score:
                scores.append((score, doc_id))
        return [d for _, d in sorted(scores, reverse=True)[:k]]

if __name__ == "__main__":
    ix = Index()
    ix.add("handbook", "vacation policy and benefits", {"all"})
    ix.add("salaries", "salary bands and benefits", {"hr"})
    print("staff:", ix.search("benefits", {"all"}))
    print("hr   :", ix.search("benefits", {"all", "hr"}))
