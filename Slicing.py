#---------Slicing----------
#it is used to extract a part of a sequence (string, list, tuple, etc.).
#Sequence[start:stop:step]
#For Example : Manojkumar

text="Manojkumar"            #here M=0, a=1, n=2, o=3, j=4, k=5, u=6, m=7, a=8, r=9
                             #here r=-1, a=-2, m=-3, u=-4, k=-5, j=-6, o=-7, n=-8, a=-9, M=-10

print(text[0:5])             #starts from 0 to stops with 5 ---> Output : Manoj

print(text[:3])              #No start index given, so it starts from 0 ---> Output : Man

print(text[5:])              #No stop index given, so it goes to the end ---> Output : kumar

print(text[:])               #No start index, No stop index ---> Output : Manojkumar

print(text[::2])             #start from beginning, go to end, step=2  ---> Output : Mnjua  (take every second character)

print(text[::-1])            #no start and stop , step=-1 --->Output : ramukjonaM (Reverses the row order)





#----for example Take 4*4 matrix values

matrix=[
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],          
    [13,14,15,16]
    ]                          #here take rows = 0,1,2,3  and colums = 0,1,2,3

print(matrix[0:1])             #Takes rows from index 0 to 1 ---> Output : [[1, 2, 3, 4]]

print(matrix[:3])              #Takes first 3 rows ---> Output : [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]

print(matrix[1:])              #Starts from row index 1 to the end ---> Output : [[5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]

print(matrix[:])               #Returns all rows ---> Output : [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]

print(matrix[::2])             #Takes every 2nd row , step=2  ---> Output : [[1, 2, 3, 4], [9, 10, 11, 12]]

print(matrix[::-1])            #Reverses the row order , step=-1 --->Output : [[13, 14, 15, 16], [9, 10, 11, 12], [5, 6, 7, 8], [1, 2, 3, 4]]



#---selecting rows and columns in (Numpy) ---> [rows,columns]
import numpy as np
matrix=np.array([
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12],          
    [13,14,15,16]
    ])
print(matrix[1:3, 1:3])      #Take rows 1:3, Then take columns 1:3 again from that result          #output : [[ 6  7]
                                                                                                   #          [10 11]]

print(matrix[1:3][1:3])      #Take rows 1:3, Then take rows 1:3 again from that result --->Output : [[ 9 10 11 12]]


#interview Question----
## matrix=[[[[]]]]   #-->[]=0, [1[0]]=1,0 , [1[1[0]]]=1,1,0 , [1[1[1[0]]]]=1,1,1,0
            
