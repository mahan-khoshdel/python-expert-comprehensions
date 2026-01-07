# Expert-level Python Comprehension Examples

# 10. Dependency Graph (Adjacency List)
edges = [("A","B"), ("A","C"), ("B","D"), ("C","D")]
dependency_graph = {
    node: [v for u, v in edges if u == node]
    for node in set(u for u, v in edges)
}
