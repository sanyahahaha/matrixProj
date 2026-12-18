
A = [[1,2], [3,4]]
B = [[1,0], [0, 1]]



#matrix multiply 

def mult(A, B):


    return None
    

#matrix addition 

def add(A, B):
    rowA = len(A)
    colA = len(A[0])
    rowB = len(B)
    colB = len(B[0])

    if not (rowA == rowB and colA == colB): #not valid size 
        print("Size not valid for matrix addition")
        return None 

    result = []
    for i in range(rowA):
        row = []
        for j in range(colA):
            row.append(A[i][j] + B[i][j])
        result.append(row)

    return result



#scalar multiplication

def scalarm(A, k):
    rowA = len(A)
    colA = len(A[0])

    result = []

    for i in range(rowA):
        row = []
        for j in range(colA):
            row.append(A[i][j] * k)
        result.append(row)
    return result


#transpose 

#determinate ?? 


#indentitymatrix 

#shape
def shapeM(A):
    row = len(A)
    col = len(A[0])
    return ("(" + row + ", " + col + ")")
    




