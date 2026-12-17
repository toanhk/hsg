# QUAYTHUOC: k quay thuoc, n khach den theo thu tu thoi gian t[1] <= t[2] <= ... ; khach i can d[i] phut.
# Khach den lan luot vao quay RANH SOM NHAT; neu moi quay deu ban thi cho. In:
#   dong 1: tong thoi gian cho cua moi khach;  dong 2: thoi diem quay thuoc phuc vu xong khach cuoi cung (ca ngay)
# n <= 2*10^5, k <= n, t <= 10^9, d <= 10^4
# Y tuong (buoi 2 - heapq): giu thoi diem ranh cua k quay trong mot heap.
#   khach i: r = heappop (quay ranh som nhat); bat dau = max(r, t[i]); cho += bat dau - t[i];
#            heappush(bat dau + d[i])
#   dap an dong 2 = max cua heap cuoi cung (KHONG phai thoi diem xong cua khach thu n!)
# Meo: dung heapreplace (pop roi push trong 1 lenh, nhanh gan gap doi).
# Do phuc tap O(n log k) ~ 2*10^5 * 18 -> ~0,15 s.
from heapq import heapreplace

def main():
    data = open('QUAYTHUOC.INP', 'rb').read().split()
    n, k = int(data[0]), int(data[1])
    t = list(map(int, data[2:2 + 2 * n:2]))
    d = list(map(int, data[3:3 + 2 * n:2]))
    quay = [0] * k                       # k quay deu ranh tu thoi diem 0 (danh sach toan so 0 da la heap)
    cho = 0
    for i in range(n):
        r = quay[0]                      # quay ranh som nhat
        bd = r if r > t[i] else t[i]
        cho += bd - t[i]
        heapreplace(quay, bd + d[i])
    with open('QUAYTHUOC.OUT', 'w') as f:
        f.write(f'{cho}\n{max(quay)}\n')

main()
