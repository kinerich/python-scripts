text = "the quick brown fox jumps over the lazy dog" * 3
words = text.split()
print(f"words: {len(words)}, unique: {len(set(words))}")
