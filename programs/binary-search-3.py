def bsearch(a, key):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == key:
            return mid
        if a[mid] < key:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

a = [3, 7, 11, 19, 27, 33, 45, 58, 67, 79, 88, 94]
print("index:", bsearch(a, 45))
