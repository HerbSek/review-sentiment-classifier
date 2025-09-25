from datasets import load_dataset
# from sentiment import sentiment_review


# sentiment_review(pipeline:str, data:dict)


dataset = load_dataset("yelp_review_full")
# print(dataset["train"][0])

my_dict = {}
for i in range(len(dataset["train"][:10])):
    my_dict[f"{i}"]=(dataset["train"][i]["text"])

print(len(my_dict))