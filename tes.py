import aidil077

A = [
    [2, 1, 1],
    [1, 3, 2],
    [1, 0, 1]
]

B = [
    [5, 2, 1],
    [0, 1, 3],
    [2, 5, 1]
]

print("Perkalian Matriks A x B")
for baris in aidil077.perkalian_matriks_3x3(A, B):
    print(baris)

print("\nTranspose Matriks A")
for baris in aidil077.transpose_matriks(A):
    print(baris)

print("\nInvers Matriks A")
for baris in aidil077.invers_matriks_3x3(A):
    print(baris)