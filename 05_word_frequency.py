# Expert-level Python Comprehension Examples

# 5. Word Frequency
text = "to be or not to be that is the question".split()
word_freq = {w: text.count(w) for w in set(text)}