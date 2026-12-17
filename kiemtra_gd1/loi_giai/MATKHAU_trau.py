# MATKHAU - ban vet can: sinh moi xau bang itertools.product (c^n xau) roi loc
from itertools import product

def main():
    data = open('MATKHAU.INP', 'rb').read().split()
    n = int(data[0])
    chu = sorted(data[1].decode())
    out = [''.join(s) for s in product(chu, repeat=n)
           if all(s[i] != s[i + 1] for i in range(n - 1))]
    with open('MATKHAU.OUT', 'w') as f:
        f.write(str(len(out)) + '\n' + '\n'.join(out) + '\n')

main()
