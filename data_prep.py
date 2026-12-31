import emoji

def clean_review_text(review)

    # convert text to lowercase
    review = review.lower()

    # Remove digits from text

    review_text = emoji.demojize(review)

    return review_text

