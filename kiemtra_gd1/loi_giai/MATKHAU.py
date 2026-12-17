# MATKHAU (bai on buoi 3 - quay lui): cho xau c chu cai khac nhau va n. Liet ke theo thu tu tu dien moi
# xau do dai n chi gom cac chu cai do, khong co 2 ky tu KE NHAU giong nhau. Dong dau in so xau.
# Bao dam c * (c-1)^(n-1) <= 10^5, n <= 12.
# Quay lui: vi tri thu i thu lan luot moi chu cai (da sap xep) khac chu cai vua dat.
# Do sau de quy chi n <= 12 -> dung de quy an toan.
def main():
    data = open('MATKHAU.INP', 'rb').read().split()
    n = int(data[0])
    chu = sorted(data[1].decode())
    xau = [''] * n
    out = []

    def thu(i):
        if i == n:
            out.append(''.join(xau))
            return
        for ch in chu:
            if i == 0 or ch != xau[i - 1]:
                xau[i] = ch
                thu(i + 1)

    thu(0)
    with open('MATKHAU.OUT', 'w') as f:
        f.write(str(len(out)) + '\n' + '\n'.join(out) + '\n')

main()
