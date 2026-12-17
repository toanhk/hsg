# KHOHANG: n kho tren mot truc so, kho i o toa do x[i] chua a[i] tan hang (co the nhieu kho cung toa do).
# q cau hoi (L, R): tong hang cua cac kho co L <= x <= R. n, q <= 10^5; |x|, |L|, |R| <= 10^9
# Y tuong (buoi 1 + buoi 2):
#   - Doc mot lan bang read().split(), ghi mot lan bang '\n'.join   (buoi 1)
#   - Sap xep kho theo toa do, lap mang cong don S[i] = tong a cua i kho dau   (buoi 2)
#   - Kho co toa do trong [L, R] la mot DOAN LIEN TIEP trong mang da sap xep:
#       trai = bisect_left(xs, L)  (kho dau tien co x >= L)
#       phai = bisect_right(xs, R) (kho dau tien co x >  R)
#     dap an = S[phai] - S[trai]
# Do phuc tap: O((n + q) log n). Do tren may cloud: n = q = 2*10^5 mat ~0,55 s (bisect ngau nhien tren
# mang lon ~0,5 micro giay moi lan vi truy cap bo nho rai rac) -> gioi han n, q <= 10^5 (~0,3 s).
from bisect import bisect_left, bisect_right

def main():
    data = open('KHOHANG.INP', 'rb').read().split()
    n, q = int(data[0]), int(data[1])
    x = list(map(int, data[2:2 + 2 * n:2]))
    a = list(map(int, data[3:3 + 2 * n:2]))
    thu_tu = sorted(range(n), key=x.__getitem__)    # chi so kho theo toa do tang dan
    xs = [x[i] for i in thu_tu]
    S = [0] * (n + 1)
    t = 0
    for j, i in enumerate(thu_tu, 1):
        t += a[i]
        S[j] = t
    pos = 2 + 2 * n
    Ls = map(int, data[pos::2])                      # doc ca cot L, ca cot R mot lan (nhanh hon int tung so)
    Rs = map(int, data[pos + 1::2])
    out = [S[bisect_right(xs, R)] - S[bisect_left(xs, L)] for L, R in zip(Ls, Rs)]
    with open('KHOHANG.OUT', 'w') as f:
        f.write('\n'.join(map(str, out)) + '\n')

main()
