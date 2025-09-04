import random

nodes = ["Node1", "Node2", "Node3", "Node4", "Node5"]

# Each node proposes a value (0 or 1)
proposals = {node: random.choice([0, 1]) for node in nodes}
print("Proposals from nodes:", proposals)

# Majority vote for consensus
vote_count = {}
for val in proposals.values():
    vote_count[val] = vote_count.get(val, 0) + 1

consensus_value = max(vote_count, key=vote_count.get)
print("Consensus reached on value:", consensus_value)
