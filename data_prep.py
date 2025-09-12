import emoji

def clean_review_text(review):

    # convert text to lowercase
    review = review.lower()

    # Replace emojis with text
    review = emoji.demojize(review)

    return review