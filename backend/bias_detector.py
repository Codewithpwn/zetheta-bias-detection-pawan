def detect_anchoring(estimate, reference_price):

    difference = abs(estimate - reference_price)

    if difference < reference_price * 0.1:
        return True
    return False


def detect_herding(player_choice, majority_choice):

    if player_choice == majority_choice:
        return True
    return False


def detect_confirmation(selected_news):

    positive = selected_news.count("positive")
    negative = selected_news.count("negative")

    if positive > negative * 2:
        return True
    return False