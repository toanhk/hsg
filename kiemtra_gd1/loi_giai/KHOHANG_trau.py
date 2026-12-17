# KHOHANG - ban vet can (subtask 1: n, q <= 1000): moi cau hoi duyet het n kho. O(n*q)
def main():
    data = open('KHOHANG.INP', 'rb').read().split()
    n, q = int(data[0]), int(data[1])
    x = list(map(int, data[2:2 + 2 * n:2]))
    a = list(map(int, data[3:3 + 2 * n:2]))
    pos = 2 + 2 * n
    out = []
    for _ in range(q):
        L, R = int(data[pos]), int(data[pos + 1]); pos += 2
        t = 0
        for i in range(n):
            if L <= x[i] <= R:
                t += a[i]
        out.append(str(t))
    with open('KHOHANG.OUT', 'w') as f:
        f.write('\n'.join(out) + '\n')

main()
