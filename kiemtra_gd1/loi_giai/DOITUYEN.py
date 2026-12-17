# DOITUYEN: chon DUNG k trong n hoc sinh (hoc sinh i co diem p[i]) vao doi tuyen sao cho khong co
# 2 nguoi "ky nhau" (m cap cho truoc) cung duoc chon. In tong diem lon nhat va so cach chon dat
# tong do (modulo 10^9+7); khong chon duoc thi in -1.
#   Subtask 1: n <= 10.  Subtask 2: m = 0, n <= 10^5.  Subtask 3: n <= 40, k <= 5.
# Y tuong:
#   m = 0 (buoi 2 + buoi 3): tong lon nhat = tong k diem cao nhat. Goi v = diem cua nguoi thu k sau khi
#     sap giam dan, c = so nguoi co diem v, r = so nguoi diem v nam trong top k. Moi cach toi uu lay
#     het nguoi diem > v va r nguoi bat ky trong c nguoi diem v  -> so cach = C(c, r).
#   n <= 40, k <= 5 (buoi 3 - quay lui TO HOP, khong phai tap con): moi loi goi chon nguoi tiep theo
#     j > nguoi vua chon -> chi sinh C(n, k) to hop thay vi 2^n tap con (2^40 ~ 10^12: vet can chet).
#     Mat na bit ky[j] = tap nguoi ky j; da chon tap 'mask' thi chon duoc j khi ky[j] & mask == 0.
#     Cat nhanh 1: con thieu 'can' nguoi thi j chi chay den n - can (du nguoi phia sau).
#     Cat nhanh 2: sap giam dan theo diem; tu vi tri j, 'can' nguoi con lai cung chi duoc toi da
#       a[j] + ... + a[j+can-1] -> neu tong + chan tren < best thi dung (giu '<' vi con phai DEM cach = best).
#   Te nhat (moi diem bang nhau, cat nhanh 2 vo dung): C(40,5) = 658 008 la -> do duoc ~0,2 s.
from math import comb

MOD = 10**9 + 7

def main():
    data = open('DOITUYEN.INP', 'rb').read().split()
    n, k, m = int(data[0]), int(data[1]), int(data[2])
    p = list(map(int, data[3:3 + n]))
    if m == 0:
        q = sorted(p, reverse=True)
        v = q[k - 1]
        c = q.count(v)
        r = q[:k].count(v)
        res = f'{sum(q[:k])}\n{comb(c, r) % MOD}\n'
    else:
        thu_tu = sorted(range(n), key=lambda i: -p[i])     # vi tri moi -> chi so cu
        moi = [0] * n
        for j, i in enumerate(thu_tu):
            moi[i] = j
        a = [p[i] for i in thu_tu]                         # diem da sap giam dan
        ky = [0] * n
        pos = 3 + n
        for _ in range(m):
            u, w = moi[int(data[pos]) - 1], moi[int(data[pos + 1]) - 1]; pos += 2
            ky[u] |= 1 << w
            ky[w] |= 1 << u
        tien = [0] * (n + 1)                               # tien[i] = a[0] + ... + a[i-1]
        for i in range(n):
            tien[i + 1] = tien[i] + a[i]
        best = -1
        dem = 0

        def thu(i, mask, can, tong):     # da chon mask, con 'can' nguoi, xet tu vi tri i
            nonlocal best, dem
            if can == 0:
                if tong > best:
                    best, dem = tong, 1
                elif tong == best:
                    dem += 1
                return
            for j in range(i, n - can + 1):                # con du nguoi phia sau
                if tong + tien[j + can] - tien[j] < best:  # chan tren tu vi tri j tro di
                    return                                 # j sau con nho hon -> dung han
                if not ky[j] & mask:
                    thu(j + 1, mask | (1 << j), can - 1, tong + a[j])

        thu(0, 0, k, 0)
        res = '-1\n' if best < 0 else f'{best}\n{dem % MOD}\n'
    with open('DOITUYEN.OUT', 'w') as f:
        f.write(res)

main()
