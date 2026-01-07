# Expert-level Python Comprehension Examples

# 9. Deep Flatten Dict Values
nested_dict = {"a": [1,2], "b": [3,4], "c": [5]}
flat_values = [x for values in nested_dict.values() for x in values]

