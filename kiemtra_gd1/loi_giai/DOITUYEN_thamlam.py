# DOITUYEN - ban SAI de chua bai (tham lam): lan luot lay nguoi diem cao nhat khong ky ai da chon.
# Sai: lay 1 nguoi diem cao co the chan 2 nguoi kha cao khac. Cung khong dem duoc so cach (in 1).
def main():
    data = open('DOITUYEN.INP', 'rb').read().split()
    n, k, m = int(data[0]), int(data[1]), int(data[2])
    p = list(map(int, data[3:3 + n]))
    ky = [set() for _ in range(n)]
    for e in range(m):
        u, v = int(data[3 + n + 2 * e]) - 1, int(data[4 + n + 2 * e]) - 1
        ky[u].add(v); ky[v].add(u)
    chon = []
    for i in sorted(range(n), key=lambda i: -p[i]):
        if len(chon) < k and not any(j in ky[i] for j in chon):
            chon.append(i)
    with open('DOITUYEN.OUT', 'w') as f:
        f.write('-1\n' if len(chon) < k else f'{sum(p[i] for i in chon)}\n1\n')

main()
