import json
from difflib import get_close_matches

data = json.load(open("data.json"));

word = input("Enter the word you want to search : ")
word = word.lower()



def translate(word):
    word = word.lower();
    if word in data:
        return data[word]
    elif word.title() in data:
        return data[word.title()]
    elif word.upper() in data:
        return data[word.upper()]
    elif(len(get_close_matches(word, data.keys())) > 0):
        print("Did you mean %s instead?" % get_close_matches(word, data.keys())[0])
        decide = input("press y if yes or n if no : ")
        if decide == 'y':
            return data[get_close_matches(word, data.keys())[0]]
        elif decide == 'n':
            return "The word doesn't exist. Please double check it."
        else:
            return "We didn't understand your entry. Please try again."
    else:
        print("The word doesn't exist. Please double check it.")



result = translate(word)

if type(result) == list:
    for item in result:
        print(item)
else:
    print(result)
