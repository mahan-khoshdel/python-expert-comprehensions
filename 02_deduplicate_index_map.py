# Expert-level Python Comprehension Examples

# 2. Deduplicate + Index Map (PURE Dict Comprehension)
data = [3, 5, 3, 7, 5, 9]
index_map = {x: data.index(x) for x in data}