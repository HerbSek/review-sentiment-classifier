from transformers import pipeline 


def sentiment_review(pipeline1:str, data:dict):
    sentiment_analyzer = pipeline(pipeline1)

    reviews_dict = data
    sentiment_outputs = []  # List to store all outputs

    review_list = [
        "positive experience", "negative experience", "staff issues", "doctor quality", "recommendation"
    ]

    for i, value in reviews_dict.items():
        sentiment_output = sentiment_analyzer(
            value,
            candidate_labels = review_list
        )
        sentiment_outputs.append(sentiment_output)  # Append each output

    return sentiment_outputs  # Return the list of outputs