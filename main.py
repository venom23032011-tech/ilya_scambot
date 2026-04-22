import random
from config import LIVES
import data
from rules import show_rules
from question import show_question, get_choice
from answer import process_answer
from result import show_results


def game_loop():
    shuffled = data.cases[:]
    random.shuffle(shuffled)


    total = len(shuffled)
    lives = LIVES
    score = 0
    correct = 0
    question_num = 0


    for case in shuffled:
        question_num += 1

        show_question(question_num, case, total, lives, score)
        player_choice = get_choice()
        lives, score, correct = process_answer(player_choice, case, lives, score, correct)

        if lives == 0:
            print("\n💔 У вас закончились жизни! Игра окончена.")
            break
        else:
            input("Нажмите Enter для перехода к следующему вопросу...")


    return correct, score, lives, total


def play():
    show_rules()
    correct, score, lives, total = game_loop()
    show_results(correct, score, lives, total)


play()