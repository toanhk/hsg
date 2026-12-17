# CUASO - ban vet can O(n*k): max cua tung lat cat
def main():
    data = open('CUASO.INP', 'rb').read().split()
    n, k = int(data[0]), int(data[1])
    a = list(map(int, data[2:2 + n]))
    out = [max(a[i:i + k]) for i in range(n - k + 1)]
    with open('CUASO.OUT', 'w') as f:
        f.write(' '.join(map(str, out)) + '\n')

main()
