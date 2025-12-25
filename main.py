n = int(input("Введите размер ромба (половина диагонали): "))

for i in range(2*n - 1):
    for j in range(2*n - 1):
        # Условие для границы ромба и диагоналей
        if abs(i - (n-1)) + abs(j - (n-1)) == n-1 or i == j or i + j == 2*(n-1):
            print('+', end='')
        else:
            print(' ', end='')
    print()