def calculate_score(biases):

    score = 100

    for bias in biases:

        if bias:
            score -= 20

    if score < 0:
        score = 0

    return score