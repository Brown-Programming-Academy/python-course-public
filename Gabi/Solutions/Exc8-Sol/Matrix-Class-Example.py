# Created for: Introduction to Programming, Ariel University
# Class example - Vector, Matrix, SquareMatrix
#
# We build it step by step:
#   Vector  ->  Matrix (uses Vector for multiplication)  ->  SquareMatrix (inherits Matrix, adds det)
# Each section ADDS to the previous ones, so run the file from the top.
# Lines starting with "# >>" crash on purpose.

############### 1 - Vector ############
# A vector is just a list of numbers - but with its own operations.

class Vector:
    def __init__(self, values):
        self.values = list(values)          # make a COPY - so changing the original list won't change us

    def __len__(self):
        return len(self.values)

    def get(self, i):
        return self.values[i]

    def __add__(self, other):
        if len(self) != len(other):
            raise ValueError("vectors must have the same length")
        result = []
        for i in range(len(self)):
            result.append(self.get(i) + other.get(i))
        return Vector(result)

    def __mul__(self, other):
        # v * 3  -> every value times 3       (returns a Vector)
        # v * u  -> dot product               (returns a number)
        if isinstance(other, Vector):
            if len(self) != len(other):
                raise ValueError("vectors must have the same length")
            total = 0
            for i in range(len(self)):
                total += self.get(i) * other.get(i)
            return total
        result = []
        for x in self.values:
            result.append(x * other)
        return Vector(result)

    def __str__(self):
        return str(self.values)


v = Vector([1, 2, 3])
u = Vector([4, 5, 6])
print(v + u)                                # [5, 7, 9]
print(v * 2)                                # [2, 4, 6]
print(v * u)                                # 32        (1*4 + 2*5 + 3*6)
# >> print(v + Vector([1, 2]))              # ValueError: vectors must have the same length


############### 2 - Matrix ############
# Inside, a matrix is a list of rows (a list of lists).
#     [[1, 2, 3],
#      [4, 5, 6]]       -> 2 rows, 3 columns

class Matrix:
    def __init__(self, rows):
        if len(rows) == 0:
            raise ValueError("matrix can't be empty")
        for row in rows:
            if len(row) != len(rows[0]):
                raise ValueError("all rows must have the same length")
        self.rows = []
        for row in rows:
            self.rows.append(list(row))     # copy every row

    def num_rows(self):
        return len(self.rows)

    def num_cols(self):
        return len(self.rows[0])

    def get(self, i, j):
        return self.rows[i][j]

    def get_rows(self):
        return self.rows

    def row(self, i):                       # row i as a Vector
        return Vector(self.rows[i])

    def col(self, j):                       # column j as a Vector
        values = []
        for row in self.rows:
            values.append(row[j])
        return Vector(values)

    def __add__(self, other):
        if self.num_rows() != other.num_rows() or self.num_cols() != other.num_cols():
            raise ValueError("matrices must have the same size")
        result = []
        for i in range(self.num_rows()):
            result.append((self.row(i) + other.row(i)).values)  # reuse Vector's + !
        return Matrix(result)

    def __mul__(self, other):
        # M * 3  -> every value times 3
        # A * B  -> matrix multiplication:  result[i][j] = (row i of A) dot (column j of B)
        if isinstance(other, Matrix):
            if self.num_cols() != other.num_rows():
                raise ValueError("A's columns must equal B's rows")
            result = []
            for i in range(self.num_rows()):
                new_row = []
                for j in range(other.num_cols()):
                    new_row.append(self.row(i) * other.col(j))   # Vector dot product
                result.append(new_row)
            return Matrix(result)
        result = []
        for i in range(self.num_rows()):
            result.append((self.row(i) * other).values)
        return Matrix(result)

    def transpose(self):
        result = []
        for j in range(self.num_cols()):
            result.append(self.col(j).values)       # column j becomes row j
        return Matrix(result)

    def __eq__(self, other):
        return self.rows == other.rows

    def __str__(self):
        # find the widest number so all columns line up
        width = 0
        for row in self.rows:
            for x in row:
                width = max(width, len(str(x)))
        lines = []
        for row in self.rows:
            line = ""
            for x in row:
                line += str(x).rjust(width) + " "
            lines.append("| " + line + "|")
        return "\n".join(lines)


A = Matrix([[1, 2, 3],
            [4, 5, 6]])
B = Matrix([[7, 8],
            [9, 10],
            [11, 12]])

print(A)
# | 1 2 3 |
# | 4 5 6 |
print(A.num_rows(), A.num_cols())           # 2 3
print(A.transpose())
# | 1 4 |
# | 2 5 |
# | 3 6 |
print(A * 10)
# | 10 20 30 |
# | 40 50 60 |
print(A + A)
# |  2  4  6 |
# |  8 10 12 |
print(A * B)                                # (2x3) * (3x2) = 2x2
# |  58  64 |
# | 139 154 |
#   58 = row 0 of A  dot  col 0 of B = 1*7 + 2*9 + 3*11

# >> print(A * A)                           # ValueError: A's columns must equal B's rows
# >> Matrix([[1, 2], [3]])                  # ValueError: all rows must have the same length


############### 3 - SquareMatrix: inheritance ############
# A square matrix IS A matrix - everything above works for it.
# But only square matrices have a determinant, a trace, an identity...
# So these go in the CHILD class, not in Matrix.

class SquareMatrix(Matrix):
    def __init__(self, rows):
        Matrix.__init__(self, rows)         # let Matrix check and save the rows
        if self.num_rows() != self.num_cols():
            raise ValueError("a square matrix must have rows == columns")

    def size(self):
        return self.num_rows()

    def trace(self):                        # sum of the main diagonal
        total = 0
        for i in range(self.size()):
            total += self.get(i, i)
        return total

    def minor(self, i, j):
        """The matrix without row i and column j - one size smaller."""
        result = []
        for r in range(self.size()):
            if r != i:
                new_row = []
                for c in range(self.size()):
                    if c != j:
                        new_row.append(self.get(r, c))
                result.append(new_row)
        return SquareMatrix(result)

    def det(self):
        # Base case: 2x2 matrix -> the formula we know: ad - bc
        #   | a b |
        #   | c d |
        if self.size() == 2:
            return self.get(0, 0) * self.get(1, 1) - self.get(0, 1) * self.get(1, 0)
        if self.size() == 1:                # a 1x1 matrix is just a number (so det won't break on it)
            return self.get(0, 0)
        # Recursive case: expand along row 0
        #   det = a00*det(M00) - a01*det(M01) + a02*det(M02) - ...
        total = 0
        for j in range(self.size()):
            sign = (-1) ** j
            total += sign * self.get(0, j) * self.minor(0, j).det()   # det of a SMALLER matrix
        return total

    def is_symmetric(self):
        return self == self.transpose()     # uses __eq__ and transpose from Matrix!


def identity(n):
    rows = []
    for i in range(n):
        row = []
        for j in range(n):
            if i == j:
                row.append(1)
            else:
                row.append(0)
        rows.append(row)
    return SquareMatrix(rows)


M = SquareMatrix([[2, 0, 1],
                  [1, 3, 2],
                  [1, 1, 2]])
print(M)
# | 2 0 1 |
# | 1 3 2 |
# | 1 1 2 |
print(M.trace())                            # 7
print(M.minor(0, 0))
# | 3 2 |
# | 1 2 |
print(M.det())                              # 6     = 2*(3*2-2*1) - 0*(1*2-2*1) + 1*(1*1-3*1)
print(SquareMatrix([[1, 2], [3, 4]]).det()) # -2    = 1*4 - 2*3
print(M.is_symmetric())                     # False
print(SquareMatrix([[1, 7], [7, 5]]).is_symmetric())   # True

# Inherited from Matrix - we never wrote these in SquareMatrix:
print(M.transpose())
print(M * identity(3) == M)                 # True
print(isinstance(M, Matrix))                # True
print(isinstance(A, SquareMatrix))          # False

# >> SquareMatrix([[1, 2, 3], [4, 5, 6]])   # ValueError: a square matrix must have rows == columns
# >> print(A.det())                         # AttributeError: 'Matrix' object has no attribute 'det'


############### 4 - A question for the class ############
# M is a SquareMatrix. What type is  M * M ?

P = M * M
print(type(P))                              # <class '__main__.Matrix'>   - not SquareMatrix!
# >> print(P.det())                         # AttributeError

# Why? Because __mul__ is written in Matrix, and it does  return Matrix(result).
# One simple fix - turn it back into a SquareMatrix:
P = SquareMatrix(P.get_rows())
print(P.det())                              # 36    (det(M*M) = det(M) * det(M) = 6*6)

# Discussion:
#   - Could we override __mul__ in SquareMatrix so it returns a SquareMatrix?
#     (hint: call Matrix.__mul__(self, other) and wrap the result)
#   - Should a 2x3 times 3x2 give a SquareMatrix? (it IS square! 2x2)
