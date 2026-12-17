# SINH TEST cho de kiem tra cuoi giai doan 1 (buoi 1-3: I/O nhanh, CTDL san co, quay lui)
#   De kiem tra: KHOHANG, QUAYTHUOC, DOITUYEN  (moi bai 10 test: Test01-04 subtask 1 = 40%,
#                Test05-07 subtask 2 = 30%, Test08-10 subtask 3 = 30%)
#   Bai on tap : GHEPSO, CUASO, MATKHAU (moi bai 6 test)
# Cau truc thu muc theo Themis: test/KHOHANG/Test01/KHOHANG.INP + KHOHANG.OUT
# Dap an tinh bang ham "dap_an_..." viet theo cach KHAC loi giai mau de kiem cheo:
#   KHOHANG quet su kien offline (khong bisect), QUAYTHUOC vet can O(n*k) khi nho va heappush/heappop
#   rieng re khi lon, DOITUYEN itertools.combinations khi n <= 40 va giai thua + nghich dao modulo khi m = 0.
# Chay: python sinh_test.py              -> sinh ca 6 bai (~12 giay)
#       python sinh_test.py DOITUYEN     -> chi sinh bai ke ten
import os, random, sys
from heapq import heappush, heappop
from itertools import combinations, product

random.seed(2026_12)
GOC = 'test'
MOD = 10**9 + 7

def ghi(bai, so, inp, out):
    d = os.path.join(GOC, bai, f'Test{so:02d}')
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, bai + '.INP'), 'w') as f:
        f.write(inp)
    with open(os.path.join(d, bai + '.OUT'), 'w') as f:
        f.write(out)

# ---------------- KHOHANG ----------------
def dap_an_khohang(kho, cau):
    # quet su kien: moi cau hoi (L, R) = tong(x <= R) - tong(x <= L-1); sap ca kho lan diem hoi
    ev = [(x, 0, a) for x, a in kho]                         # loai 0 (kho) dung truoc loai 1 (hoi) khi bang toa do
    for i, (L, R) in enumerate(cau):
        ev.append((R, 1, (i, 1)))
        ev.append((L - 1, 1, (i, -1)))
    ev.sort(key=lambda e: (e[0], e[1]))
    kq = [0] * len(cau)
    tong = 0
    for x, loai, v in ev:
        if loai == 0:
            tong += v
        else:
            kq[v[0]] += v[1] * tong
    return kq

def sinh_khohang():
    CO = [(5, 3), (1, 1), (1000, 1000), (1000, 1000),
          (10**5, 10**5), (10**5, 10**5), (10**5, 10**5),
          (10**5, 10**5), (10**5, 10**5), (10**5, 10**5)]
    for so, (n, q) in enumerate(CO, 1):
        if so == 1:                                          # vi du trong de
            kho = [(3, 10), (-2, 5), (7, 4), (3, 6), (10, 1)]
            cau = [(0, 7), (-5, 2), (8, 9)]
        else:
            if so <= 4:
                lo, hi = (-10**9, 10**9) if so == 4 else (0, 2000)
            elif so <= 7:
                lo, hi = 0, 10**6 if so != 6 else 1000       # test 6: rat nhieu kho trung toa do
            else:
                lo, hi = -10**9, 10**9
            kho = [(random.randint(lo, hi), random.randint(1, 10**9)) for _ in range(n)]
            cau = []
            for _ in range(q):
                L, R = sorted((random.randint(lo, hi), random.randint(lo, hi)))
                if random.random() < 0.2:                    # doan rat ngan / dung bang toa do mot kho
                    x = random.choice(kho)[0]
                    L, R = x, x + random.randint(0, 3)
                cau.append((L, R))
            if so == 10:                                     # doan phu ca truc -> tong ~2*10^14
                cau[:1000] = [(-10**9, 10**9)] * 1000
        inp = f'{n} {q}\n' + '\n'.join(f'{x} {a}' for x, a in kho) + '\n' + '\n'.join(f'{L} {R}' for L, R in cau) + '\n'
        ghi('KHOHANG', so, inp, '\n'.join(map(str, dap_an_khohang(kho, cau))) + '\n')

# ---------------- QUAYTHUOC ----------------
def quay_trau(k, kh):
    quay = [0] * k
    cho = 0
    for t, d in kh:
        j = quay.index(min(quay))
        bd = max(quay[j], t)
        cho += bd - t
        quay[j] = bd + d
    return cho, max(quay)

def quay_heap(k, kh):
    h = [0] * k
    cho = 0
    xong = 0
    for t, d in kh:
        r = heappop(h)
        bd = max(r, t)
        cho += bd - t
        heappush(h, bd + d)
        xong = max(xong, bd + d)
    return cho, xong

def sinh_quaythuoc():
    CO = [(5, 2), (1, 1), (2 * 10**5, 1), (2 * 10**5, 1),
          (2000, 2000), (2000, 37), (2000, 1),
          (10**5, 10**5), (2 * 10**5, 500), (2 * 10**5, 3)]
    for so, (n, k) in enumerate(CO, 1):
        if so == 1:                                          # vi du trong de
            kh = [(1, 5), (2, 3), (3, 10), (4, 1), (9, 2)]
        else:
            # buoc nhay trung binh giua 2 khach ~ d / k * he so: >1 thi it cho, <1 thi hang dai dan
            he_so = random.choice([0.5, 0.9, 1.1, 3.0]) if so not in (4, 9) else 0.8
            buoc = max(1, int(5000 / k * he_so))
            t = random.randint(1, 1000)
            kh = []
            for _ in range(n):
                t += random.randint(0, 2 * buoc)
                kh.append((min(t, 10**9), random.randint(1, 10**4)))
            if so == 8:                                      # k = n: khong ai phai cho
                pass
        if n * k <= 4 * 10**6:
            kq = quay_trau(k, kh)
            assert kq == quay_heap(k, kh), 'heap lech vet can!'
        else:
            kq = quay_heap(k, kh)
        inp = f'{n} {k}\n' + '\n'.join(f'{t} {d}' for t, d in kh) + '\n'
        ghi('QUAYTHUOC', so, inp, f'{kq[0]}\n{kq[1]}\n')

# ---------------- DOITUYEN ----------------
def doi_nho(n, k, p, canh):                                  # n <= 40, k <= 5: duyet moi to hop k phan tu, khong cat nhanh
    ky = [0] * n
    for u, v in canh:
        ky[u] |= 1 << v; ky[v] |= 1 << u
    best, dem = -1, 0
    for ch in combinations(range(n), k):
        mask = 0
        ok = True
        for i in ch:
            if ky[i] & mask:
                ok = False; break
            mask |= 1 << i
        if ok:
            t = sum(p[i] for i in ch)
            if t > best: best, dem = t, 1
            elif t == best: dem += 1
    return '-1\n' if best < 0 else f'{best}\n{dem % MOD}\n'

def doi_m0(n, k, p):                                         # m = 0: C(c, r) bang giai thua modulo
    q = sorted(p, reverse=True)
    v = q[k - 1]
    c = sum(1 for x in p if x == v)
    r = sum(1 for x in q[:k] if x == v)
    gt = [1] * (c + 1)
    for i in range(1, c + 1):
        gt[i] = gt[i - 1] * i % MOD
    cach = gt[c] * pow(gt[r], MOD - 2, MOD) % MOD * pow(gt[c - r], MOD - 2, MOD) % MOD
    return f'{sum(q[:k])}\n{cach}\n'

def canh_ngau_nhien(n, m):
    tat_ca = [(u, v) for u in range(n) for v in range(u + 1, n)]
    return random.sample(tat_ca, m)

def sinh_doituyen():
    for so in range(1, 11):
        if so == 1:                                          # vi du trong de
            n, k, p, canh = 5, 2, [5, 4, 4, 3, 1], [(0, 1), (0, 2)]
        elif so == 2:                                        # khong chon duoc -> -1
            n, k = 6, 3
            p = [random.randint(1, 10) for _ in range(n)]
            canh = [(u, v) for u in range(n) for v in range(u + 1, n) if (u + v) % 3]
        elif so == 3:                                        # tham lam sai: nguoi diem cao nhat chan 2 nguoi kha
            n, k = 10, 4
            p = [100, 60, 60, 60, 60, 20, 20, 20, 20, 20]
            canh = [(0, 1), (0, 2), (0, 3), (0, 4)] + [(5, 6), (7, 8)]
        elif so == 4:
            n, k = 10, 5
            p = [random.randint(1, 5) for _ in range(n)]
            canh = canh_ngau_nhien(n, 8)
        elif so <= 7:                                        # subtask 2: m = 0, n lon, nhieu diem bang nhau
            n = 10**5
            k = [50000, 77777, 99999][so - 5]
            p = [random.randint(1, [3, 1000, 10**6][so - 5]) for _ in range(n)]
            canh = []
        else:                                                # subtask 3: n <= 40, k <= 5
            n, k = 40, 5
            if so == 8:                                      # tat ca bang diem, 1 cap ky -> phai dem ~C(40,5)
                p = [7] * n
                canh = [(0, 1)]
            elif so == 9:                                    # it muc diem, nhieu cap ky
                p = [random.randint(1, 4) for _ in range(n)]
                canh = canh_ngau_nhien(n, 150)
            else:                                            # 4 nhom 10 nguoi ky nhau tung doi -> khong chon du 5: -1
                p = [random.randint(1, 10**6) for _ in range(n)]
                canh = [(u, v) for u in range(n) for v in range(u + 1, n) if u // 10 == v // 10]
        m = len(canh)
        kq = doi_nho(n, k, p, canh) if n <= 40 else doi_m0(n, k, p)
        if m == 0 and n <= 40:
            assert kq == doi_m0(n, k, p)
        inp = f'{n} {k} {m}\n' + ' '.join(map(str, p)) + '\n' + ''.join(f'{u + 1} {v + 1}\n' for u, v in canh)
        ghi('DOITUYEN', so, inp, kq)

# ---------------- BAI ON: GHEPSO, CUASO, MATKHAU ----------------
def sinh_ghepso():
    CO = [6, 1, 3000, 2 * 10**5, 2 * 10**5, 2 * 10**5]
    for so, n in enumerate(CO, 1):
        if so == 1:
            a, K = [4, 1, 7, 3, 5, 2], 7                     # vi du
        else:
            a = [random.randint(1, 10**9) for _ in range(n)]
            K = random.choice([10**9, 2 * 10**9, 3 * 10**8])
            if so == 5: a = [random.randint(1, 10) for _ in range(n)]; K = 10
        if n <= 3000:
            kq = sum(1 for i in range(n) for j in range(i + 1, n) if a[i] + a[j] <= K)
        else:                                                # dem bang mang cong don sau khi sap (khac hai con tro)
            from bisect import bisect_right
            b = sorted(a)
            kq = sum(min(bisect_right(b, K - b[i]), i) for i in range(n))
        ghi('GHEPSO', so, f'{n} {K}\n' + ' '.join(map(str, a)) + '\n', f'{kq}\n')

def sinh_cuaso():
    CO = [(8, 3), (1, 1), (2000, 50), (3 * 10**5, 1), (3 * 10**5, 1000), (3 * 10**5, 3 * 10**5)]
    for so, (n, k) in enumerate(CO, 1):
        if so == 1:
            a = [1, 3, -1, -3, 5, 3, 6, 7]                   # vi du
        elif so == 5:
            a = list(range(n, 0, -1))                        # giam dan: hang doi day nhat
        else:
            a = [random.randint(-10**9, 10**9) for _ in range(n)]
        if n * k <= 10**7:
            kq = [max(a[i:i + k]) for i in range(n - k + 1)]
        else:                                                # bang thua (sparse table) de kiem cheo
            T = [a[:]]
            j = 1
            while 2 * j <= k:
                c = T[-1]
                T.append([max(c[i], c[i + j]) for i in range(len(c) - j)])
                j *= 2
            c = T[-1]
            kq = [max(c[i], c[i + k - j]) for i in range(n - k + 1)]
        ghi('CUASO', so, f'{n} {k}\n' + ' '.join(map(str, a)) + '\n', ' '.join(map(str, kq)) + '\n')

def sinh_matkhau():
    CO = [(3, 'ab'), (1, 'z'), (4, 'z'), (8, 'dcab'), (12, 'qa'), (9, 'xyz')]
    for so, (n, s) in enumerate(CO, 1):
        chu = sorted(s)
        ds = [''.join(x) for x in product(chu, repeat=n) if all(x[i] != x[i + 1] for i in range(n - 1))]
        ghi('MATKHAU', so, f'{n} {s}\n', str(len(ds)) + '\n' + '\n'.join(ds) + '\n')

SINH = {'KHOHANG': sinh_khohang, 'QUAYTHUOC': sinh_quaythuoc, 'DOITUYEN': sinh_doituyen,
        'GHEPSO': sinh_ghepso, 'CUASO': sinh_cuaso, 'MATKHAU': sinh_matkhau}

def main():
    ds = sys.argv[1:] or list(SINH)
    for bai in ds:
        SINH[bai]()
        print('Da sinh', bai)

main()
