# List Operations / Methods: What Actions Can Be Done With Lists 

# append(): Adds Element To End Of List 
data = [10,20,30,40,50]
print(data)
data.append(60)
print(data)

# extend(): Adds Iterables To List 
data = [10,20,30,40,50]
print(data)
data.extend([60,70,80])
print(data)

# insert(): Adds Element At Specific Position i.e index 
data = [10,20,40,50]
print(data)
# data.append(30)
data.insert(2,30)
print(data)

# pop(): Remove An Element, By Default Last Element
# if index is provided, removes specific element
data = [10,20,30,40,50]
print(data)
data.pop()
print(data)

data = [10,20,30,40,50]
print(data)
data.pop(2)
print(data)

# remove(): Remove Element Based On Value 
data = [10,20,30,40,50]
print(data)
data.remove(10)
print(data)

# clear(): Empties List 
data = [10,20,30,40,50]
print(data)
data.clear()
print(data)

# index(): Used To Get Index Position Of Value
data = [10,20,30,40,50]
print(data)
print(data.index(30))

# count(): Count Number Of Occurrences
data = [10,20,35,40,55,10,20,10,20] 
print(data.count(10))

# reverse(): Reverses List
data = [10,20,30,40,50]
print(data)
data.reverse()
print(data)

# sort(): Sorts The List, By default ascending order
data = [10,30,20,50,40]
print(data)
data.sort()
print(data)

data = [10,30,20,50,40]
print(data)
data.sort(reverse=True) # descending order
print(data)

# copy(): Creates A Copy 
data = [10,20,30,40,50]
print(data)
backup = data.copy()
print(backup)


# Employee PAN ID's 
pan_ids = ["ABCDE1234A","ABCDE1234B","ABCDE1234C","ABCDE1234D"]
print(pan_ids)
# Test If ID can be changed or not 
pan_ids[0] = "ABCDE1234Z"
print(pan_ids) # 1st person id changed 

pan_ids = ["ABCDE1234A","ABCDE1234B","ABCDE1234C","ABCDE1234D","ABCDE1234Z","ABCDE1234Z","ABCDE1234Z"]
print(pan_ids)