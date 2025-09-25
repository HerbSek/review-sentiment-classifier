import json 
from sentiment import sentiment_review


with open("extract_data.json","r") as data:
    my_json = json.load(data)

# print(my_json)

output = sentiment_review("zero-shot-classification", my_json)

print(output)