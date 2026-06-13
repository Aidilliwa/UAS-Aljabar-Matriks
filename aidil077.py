def perkalian_matriks_3x3(A, B):
    hasil = [[0 for j in range(3)] for i in range(3)]

    for i in range(3):
        for j in range(3):
            for k in range(3):
                hasil[i][j] += A[i][k] * B[k][j]

    return hasil


def transpose_matriks(A):
    baris = len(A)
    kolom = len(A[0])

    hasil = [[0 for i in range(baris)] for j in range(kolom)]

    for i in range(baris):
        for j in range(kolom):
            hasil[j][i] = A[i][j]

    return hasil


def invers_matriks_3x3(A):
    det = (
        A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
        - A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
        + A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0])
    )

    if det == 0:
        return "Matriks tidak memiliki invers"

    kofaktor = [
        [
            (A[1][1]*A[2][2]-A[1][2]*A[2][1]),
            -(A[1][0]*A[2][2]-A[1][2]*A[2][0]),
            (A[1][0]*A[2][1]-A[1][1]*A[2][0])
        ],
        [
            -(A[0][1]*A[2][2]-A[0][2]*A[2][1]),
            (A[0][0]*A[2][2]-A[0][2]*A[2][0]),
            -(A[0][0]*A[2][1]-A[0][1]*A[2][0])
        ],
        [
            (A[0][1]*A[1][2]-A[0][2]*A[1][1]),
            -(A[0][0]*A[1][2]-A[0][2]*A[1][0]),
            (A[0][0]*A[1][1]-A[0][1]*A[1][0])
        ]
    ]

    adjoint = transpose_matriks(kofaktor)

    invers = [[0 for j in range(3)] for i in range(3)]

    for i in range(3):
        for j in range(3):
            invers[i][j] = adjoint[i][j] / det

    return invers