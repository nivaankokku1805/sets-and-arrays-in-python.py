import array

arr = array.array('i', [10,20,30,40,50])

arr.append(60)

arr.insert(2,25)

arr.remove(40)

last = arr.pop()

print("Final array:",arr)
print("Popped element:",last)