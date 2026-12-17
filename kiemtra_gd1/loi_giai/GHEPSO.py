# GHEPSO (bai on buoi 2): dem so cap (i < j) co a[i] + a[j] <= K. n <= 2*10^5, a <= 10^9
# Sap xep roi hai con tro: voi i tu trai, j lui tu phai den khi a[i] + a[j] <= K;
# khi do moi chi so trong (i, j] ghep voi i deu dat -> cong j - i. O(n log n).
def main():
    data = open('GHEPSO.INP', 'rb').read().split()
    n, K = int(data[0]), int(data[1])
    a = sorted(map(int, data[2:2 + n]))
    dem = 0
    j = n - 1
    for i in range(n):
        while j > i and a[i] + a[j] > K:
            j -= 1
        if j <= i:
            break                        # i lon hon thi j con lui them -> het cap
        dem += j - i
    with open('GHEPSO.OUT', 'w') as f:
        f.write(str(dem) + '\n')

main()
