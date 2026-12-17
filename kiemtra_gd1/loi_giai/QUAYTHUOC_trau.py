# QUAYTHUOC - ban vet can (subtask 1-2): moi khach quet ca k quay tim quay ranh som nhat. O(n*k)
# Dung voi n, k <= 2000; voi n = k = 2*10^5 thi 4*10^10 phep -> qua thoi gian.
def main():
    data = open('QUAYTHUOC.INP', 'rb').read().split()
    n, k = int(data[0]), int(data[1])
    quay = [0] * k
    cho = 0
    for i in range(n):
        t, d = int(data[2 + 2 * i]), int(data[3 + 2 * i])
        j = quay.index(min(quay))
        bd = max(quay[j], t)
        cho += bd - t
        quay[j] = bd + d
    with open('QUAYTHUOC.OUT', 'w') as f:
        f.write(f'{cho}\n{max(quay)}\n')

main()
