# KHOHANG - loi giai subtask 2 (0 <= x <= 10^6): cong don thang tren truc toa do, khong can sap xep.
#   C[v] = tong hang cac kho co toa do <= v - 1   -> tong tren [L, R] = C[R+1] - C[L] (cat L, R vao [0, 10^6])
# Sai/qua bo nho khi x len toi 10^9 (mang 10^9 phan tu) -> phai dung sap xep + bisect.
def main():
    data = open('KHOHANG.INP', 'rb').read().split()
    n, q = int(data[0]), int(data[1])
    M = 10**6 + 1
    C = [0] * (M + 1)
    for i in range(n):
        C[int(data[2 + 2 * i]) + 1] += int(data[3 + 2 * i])
    for v in range(1, M + 1):
        C[v] += C[v - 1]
    pos = 2 + 2 * n
    out = []
    for _ in range(q):
        L = max(int(data[pos]), 0); R = min(int(data[pos + 1]), M - 1); pos += 2
        out.append(C[R + 1] - C[L] if L <= R else 0)
    with open('KHOHANG.OUT', 'w') as f:
        f.write('\n'.join(map(str, out)) + '\n')

main()
