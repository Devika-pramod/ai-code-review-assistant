#Break
"""
Break is written only inside the loop
When it is executed the entire loop is existed
"""
l=[1,3,5,7,8]
names=['Devika','Ram','Gopi']
for i in l:
    for name in names:
        print(i,name)
        if i==2 and name=='Ram':
            break
    print("Exit inner loop")
print("Exit outer loop")
    
#Continue
"""
The part of the code after continue statement is skipped
"""
for i in range(10):

    if i==3:
        continue
    print(i)

#Pass-null operation(place holder)

for i in range(5):
    pass
