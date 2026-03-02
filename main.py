set1={1,2,3}
print(set1)

set1={1.0,"hello", (1,2,3)}
print(set1)

set1={1,2,3,4,2,3}
print(set1)

set1=set([1,2,2,3])
print(set1,"\n")

set2=set([0,1,2,3,4,5])
print("Original Set: ")
print(set2)

set2.pop()
print("after removing the first number: ")
print(set2,"\n")