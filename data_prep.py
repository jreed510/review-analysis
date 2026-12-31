import emoji

def clean_review_text(review)

    # convert text to lowercase
    review = review.lower()

    # Remove digits from text
    reviews = emoji.demojize(review)

    return reviews