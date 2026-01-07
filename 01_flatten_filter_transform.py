# Expert-level Python Comprehension Examples

# 1. Flatten + Filter + Transform
matrix = [[-3, 4, 7], [0, -1, 8], [2, 9, -6]]
positive_squares = [x**2 for row in matrix for x in row if x > 0]