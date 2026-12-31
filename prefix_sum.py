n = int(input('input the size of array : '))
arr = list(map(int, input('input the array : ').split()))
q = int(input('input the number of queries : '))

# Build Prefix Sum
prefix = [0] * (n + 1)

for i in range(1, n + 1):
    prefix[i] = prefix[i - 1] + arr[i - 1]

# Answer range sum queries
for _ in range(q):
    l, r = map(int, input('input the range : ').split())
    print(prefix[r] - prefix[l - 1])
