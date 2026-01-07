# Expert-level Python Comprehension Examples

# 3. Invert Dictionary with Collision Handling
grades = {"ali": 18, "sara": 20, "reza": 18}
inverted_grades = {
    g: [name for name, val in grades.items() if val == g]
    for g in set(grades.values())
}
