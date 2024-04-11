text = "to be or not to be that is the question"
from collections import Counter
for ch, n in Counter(c for c in text if c.isalpha()).most_common():
    print(f"{ch}: {'#' * n}")
