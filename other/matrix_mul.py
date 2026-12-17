def add(A, B):
    size = len(A)
    result = []
    for i in range(size):
        row = []
        for j in range(size):
            row.append(A[i][j] + B[i][j])
        result.append(row)
    return result


def sub(A, B):
    size = len(A)
    result = []
    for i in range(size):
        row = []
        for j in range(size):
            row.append(A[i][j] - B[i][j])
        result.append(row)
    return result


def get_quadrant(matrix, start_row, start_col, half):
    quadrant = []
    for i in range(half):
        row = []
        for j in range(half):
            row.append(matrix[start_row + i][start_col + j])
        quadrant.append(row)
    return quadrant


def combine_quadrants(c11, c12, c21, c22):
    half = len(c11)
    size = half * 2
    result = []

    for i in range(size):
        row = []
        for j in range(size):
            if i < half and j < half:
                row.append(c11[i][j])
            elif i < half and j >= half:
                row.append(c12[i][j - half])
            elif i >= half and j < half:
                row.append(c21[i - half][j])
            else:
                row.append(c22[i - half][j - half])
        result.append(row)

    return result


def strassen(A, B):
    n = len(A)
    if n == 1:
        return [[A[0][0] * B[0][0]]]

    half = n // 2

    a11 = get_quadrant(A, 0, 0, half)
    a12 = get_quadrant(A, 0, half, half)
    a21 = get_quadrant(A, half, 0, half)
    a22 = get_quadrant(A, half, half, half)

    b11 = get_quadrant(B, 0, 0, half)
    b12 = get_quadrant(B, 0, half, half)
    b21 = get_quadrant(B, half, 0, half)
    b22 = get_quadrant(B, half, half, half)

    m1 = strassen(add(a11, a22), add(b11, b22))
    m2 = strassen(add(a21, a22), b11)
    m3 = strassen(a11, sub(b12, b22))
    m4 = strassen(a22, sub(b21, b11))
    m5 = strassen(add(a11, a12), b22)
    m6 = strassen(sub(a21, a11), add(b11, b12))
    m7 = strassen(sub(a12, a22), add(b21, b22))

    c11 = add(sub(add(m1, m4), m5), m7)
    c12 = add(m3, m5)
    c21 = add(m2, m4)
    c22 = add(sub(add(m1, m3), m2), m6)

    return combine_quadrants(c11, c12, c21, c22)


A = [[1, 2, 3], [3, 4, 4], [5, 4, 7]]
B = [[5, 6, 1], [7, 8, 4], [3, 5, 4]]
print(strassen(A, B))
