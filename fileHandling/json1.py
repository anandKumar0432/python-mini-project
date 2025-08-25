import json

x = '{"name": "anand", "lName":"kumar", "age": 21}'

# y = json.dumps(x);
y = json.loads(x);
# print(x)
print(y["name"]);