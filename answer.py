from config import POINTS


def process_answer(player, case, lives, score, correct):
    if player == case["is_scam"]:
        correct += 1
        score += POINTS
        print("ПРАВИЛЬНО")
        print(case["explanation"])
    else:
        lives -= 1
        print("НЕПРАВИЛЬНО")
        print(case["explanation"])
    return (lives, score, correct)


def final_title(score, total):
    if score / (total * POINTS) >= 0.8:
        return "КИБЕРДЕТЕКТИВ — отличный результат!"
    elif score / (total * POINTS) >= 0.5 and score / (total * POINTS) <= 0.79:
        return "ОСТОРОЖНЫЙ ПОЛЬЗОВАТЕЛЬ — неплохо, но есть куда расти."
    elif score / (total * POINTS) <= 0.5:
        return "НОВИЧОК — не расстраивайся, теперь ты знаешь больше!"



