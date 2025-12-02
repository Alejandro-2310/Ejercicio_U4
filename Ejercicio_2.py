from pyDatalog import pyDatalog

pyDatalog.clear()
pyDatalog.create_terms('valor, divisor_de, primo, A, B')

numeros = [2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]

for n in numeros:
    +valor(n)

for a in numeros:
    for b in range(2, a):
        if a % b == 0:
            +divisor_de(a, b)

primo(A) <= valor(A) & (A > 1) & ~divisor_de(A, B)

print("\nPrimos:")
for r in primo(A):
    print(r[0])

print("\nNo primos:")
for n in numeros:
    if not primo(n):
        print(n)
