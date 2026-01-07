# Expert-level Python Comprehension Examples

# 8. Transpose Matrix
matrix_2 = [[1,2,3],[4,5,6],[7,8,9]]
transpose_matrix = [[row[i] for row in matrix_2] for i in range(len(matrix_2[0]))]
