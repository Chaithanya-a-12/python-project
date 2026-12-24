n = 25
p = []
for i in range(2, n + 1):
    if all(i % j != 0 for j in range(2, int(i ** 0.5) + 1)):
        p.append(i)
r = int(len(p) ** 0.5)     
w = len(str(p[-1])) + 1    

k = 0
for i in range(1, r + 1):
    print(" " * ((r - i) * w), end="")
    for j in range(2 * i - 1):
        print(f"{p[k]:^{w}}", end="")
        k += 1
    print()
