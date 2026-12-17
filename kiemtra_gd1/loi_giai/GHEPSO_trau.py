# GHEPSO - ban vet can O(n^2), dung cho n <= 3000
def main():
    data = open('GHEPSO.INP', 'rb').read().split()
    n, K = int(data[0]), int(data[1])
    a = list(map(int, data[2:2 + n]))
    dem = 0
    for i in range(n):
        for j in range(i + 1, n):
            if a[i] + a[j] <= K:
                dem += 1
    with open('GHEPSO.OUT', 'w') as f:
        f.write(str(dem) + '\n')

main()
