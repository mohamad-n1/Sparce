matrix = [
    [0,0,0,1,0],
    [1,0,0,0,0],
    [0,0,1,0,0],
    [0,0,0,0,0],
    [1,0,0,0,1]
]

def Insert(i, j, number):
    Sparce.append([i,j,number])
    

counter = 0
Sparce = []
col = 5
row = 5
for i in range(col):
    for j in range(row):
        if matrix[i][j] ==1:    
            Insert(i,j,matrix[i][j])
            counter +=1

#insert first row
Sparce.insert(0,[col,row,counter])
# print mat
for i in range(counter+1):
    for j in range(3):
        print(Sparce[i][j],end="")
    print(" ")

