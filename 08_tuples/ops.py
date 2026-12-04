# Tuple Operations / Methods: What Actions Can Be Done With Tuples 

# index(): Used To Get Index Position Of Value
data = (10,20,30,40,50)
print(data)
print(data.index(30))

# count(): Count Number Of Occurrences
data = (10,20,35,40,55,10,20,10,20)
print(data.count(10))

# Employee PAN ID's 
pan_ids = ["ABCDE1234A","ABCDE1234B","ABCDE1234C","ABCDE1234D"]
print(pan_ids)
# Test If ID can be changed or not 
pan_ids[0] = "ABCDE1234Z"
print(pan_ids) # 1st person id changed 

# Employee PAN ID's 
pan_ids = ("ABCDE1234A","ABCDE1234B","ABCDE1234C","ABCDE1234D")
print(pan_ids)
# Test If ID can be changed or not 
pan_ids[0] = "ABCDE1234Z" # TypeError: 'tuple' object does not support item assignment
print(pan_ids) # 1st person id changed 

