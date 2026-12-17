# CUASO (bai on buoi 2 - deque): in max cua moi doan k phan tu lien tiep. n <= 3*10^5
# Hang doi hai dau giu CHI SO, gia tri giam dan tu dau den cuoi:
#   - them i: bo cac chi so cuoi co a <= a[i] (chung khong bao gio la max nua)
#   - bo chi so dau neu da ra khoi cua so (dq[0] <= i - k)
#   - a[dq[0]] la max cua cua so ket thuc tai i
# Moi chi so vao/ra hang doi 1 lan -> O(n).
from collections import deque

def main():
    data = open('CUASO.INP', 'rb').read().split()
    n, k = int(data[0]), int(data[1])
    a = list(map(int, data[2:2 + n]))
    dq = deque()
    out = []
    for i in range(n):
        x = a[i]
        while dq and a[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(a[dq[0]])
    with open('CUASO.OUT', 'w') as f:
        f.write(' '.join(map(str, out)) + '\n')

main()
