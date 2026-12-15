#Linear Search
print("Linear Search")
def linearSearch(arr,target_number):
    for i in range(len(arr)):
        if arr[i] == target_number:
            print("found index",i)
            break
    else: # Here , else block should be in outside of for loop , not inside of for loop
            print("not found")
        
        
        
arr = [10,20,30,40,50]
target_number = 50
linearSearch(arr,target_number)

#Binary Search
print("Binary Search")
def binarySearch():
    arr = [1,2,3,4,5,6,7,8]
    target = 3
    start = 0;
    end = len(arr)-1;
    while start <=end:
        mid = end-start //2;
        if arr[mid]==target:
            print("Element Found at Inded :",mid);
            break
        elif arr[mid]<target:
            start=mid+1
        else:
            end = mid-1
    else:
        print("Not Found")
                
binarySearch();


#find min & max value using Builtin method
print("Find Minimum Maximum Value Using Builtin method");
def findMinMaxValueBuiltin():
    arr=[3,4,2,4,90,23,12,43]
    print("Maximum :",max(arr))
    print("Minimum :",min(arr))
    
findMinMaxValueBuiltin()


#find min & max value Without using Builtin method
print("Find Minimum Maximum Value Without Using Builtin method");

def findMinMaxWithoutUsingBuiltin():
    arr=[3,4,2,4,90,23,12,43]
    maximum = float('-inf')
    minimum = float('inf')
    for i in range(len(arr)):
        if arr[i]>maximum:
                   maximum = arr[i]
        elif arr[i]<minimum:
                   minimum = arr[i]
        
    print("Maximum :",maximum);
    print("Minumum :",minimum);
                   

findMinMaxWithoutUsingBuiltin()

#Find Second Largest
print("Find Second Largest")
def findSecondLargest(): #sort the array and display the second value from last
    arr = [3,4,1,5,2,90,12,34,21]
    print("original Array",arr)
    sortedArr = sorted(arr);
    print("Sorted Array : ",sortedArr)
    print("Second Largest :",sortedArr[-2])    
    
    
findSecondLargest()


#remove duplicate
print("Remove Duplicate")
def removeDuplicate():
    arr=[10,20,30,30,40,40,20,10,60,60,70]
    result = [] # empty list[array] for store the non duplicate or unique values
    #below is foreach loop
    for e in arr:
        if e not in result:
            result.append(e)
    print(result)
    
removeDuplicate()



#matrix or nested array

#the count of outer column is the row count
#the count of inner column is the column count

print("*************** MATRIX ********************")
matrix = [[1,2,3],
          [4,5,6],
          [7,8,9]]
print(matrix)
rowCount = len(matrix) # output is 3, because there are three array element inside matrix element
colCount = len(matrix[0]) # output is 3 ,because there are three element[1,2,3] in the 0th index array element which is first array element of the matrix array


print("Row Count : ",rowCount);
print("Column Count : ",colCount);