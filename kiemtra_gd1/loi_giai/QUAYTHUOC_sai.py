# QUAYTHUOC - ban SAI de chua bai: in thoi diem xong cua KHACH THU n lam dong 2.
# Sai khi co khach den som nhung phuc vu lau hon khach cuoi (nhieu quay). Dung khi k = 1.
from heapq import heapreplace

def main():
    data = open('QUAYTHUOC.INP', 'rb').read().split()
    n, k = int(data[0]), int(data[1])
    t = list(map(int, data[2:2 + 2 * n:2]))
    d = list(map(int, data[3:3 + 2 * n:2]))
    quay = [0] * k
    cho = 0
    xong = 0
    for i in range(n):
        r = quay[0]
        bd = r if r > t[i] else t[i]
        cho += bd - t[i]
        xong = bd + d[i]                 # SAI: chi nho khach vua roi
        heapreplace(quay, xong)
    with open('QUAYTHUOC.OUT', 'w') as f:
        f.write(f'{cho}\n{xong}\n')

main()
