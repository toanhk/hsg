# DOITUYEN - ban vet can (subtask 1, n <= 10): duyet moi tap con 2^n.
# n = 40 -> 2^40 ~ 10^12 tap con: qua thoi gian. Phai duyet TO HOP C(n, k) (xem DOITUYEN.py).
def main():
    data = open('DOITUYEN.INP', 'rb').read().split()
    n, k, m = int(data[0]), int(data[1]), int(data[2])
    p = list(map(int, data[3:3 + n]))
    canh = [(int(data[3 + n + 2 * e]) - 1, int(data[4 + n + 2 * e]) - 1) for e in range(m)]
    best, dem = -1, 0
    for mask in range(1 << n):
        if bin(mask).count('1') != k:
            continue
        if any(mask >> u & 1 and mask >> v & 1 for u, v in canh):
            continue
        t = sum(p[i] for i in range(n) if mask >> i & 1)
        if t > best:
            best, dem = t, 1
        elif t == best:
            dem += 1
    with open('DOITUYEN.OUT', 'w') as f:
        f.write('-1\n' if best < 0 else f'{best}\n{dem % (10**9 + 7)}\n')

main()
