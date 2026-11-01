def is_anagram(a, b):
    return sorted(a.lower().replace(" ", "")) == sorted(b.lower().replace(" ", ""))

print(is_anagram("listen", "silent"))
print(is_anagram("hello", "world"))
