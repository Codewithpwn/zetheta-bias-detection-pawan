import random

def generate_market():

    price = random.randint(80,120)

    news = random.choice(["positive","negative"])

    sentiment = random.choice(["bullish","bearish"])

    majority_choice = random.choice(["buy","sell"])

    return {
        "price":price,
        "news":news,
        "sentiment":sentiment,
        "majority_choice":majority_choice
    }