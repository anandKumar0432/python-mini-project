

# READING A FILE
# file = open("file.txt", "r")
# x = file.read()
# print(x)

# WRITING INTO THE FILE
# x = ["1","2","3","4"];
# file = open("test.txt", "w") # It deletes all the previous data of the file so we careful

# for item in x:
#     file.write(item + "\n");
# file.close();

# # Appending data into the file without deleting the previous value

# file = open("test.txt", "a")
# file.write("\n new appended data")
# file.close()

#importing the module cal.py

from cal import add
from cal import sub
from cal import x

y = add(2,3)
print(y)

# for i in x:
#     print(i)

for i in range(len(x)):
    print(x[i])

