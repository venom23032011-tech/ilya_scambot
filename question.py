def show_question(question_num, case, total, lives, score):
    print("==========================================================================")
    print(f"Вопрос: {question_num}/{total}   |   Жизни: {lives}   |   Счет: {score}")
    print("==========================================================================")

    print("\nСообщение:")
    print(case['text'])

def get_choice():
    while True:
        user_input = input("Введите '1' (скам) или '2' (безопасно): ").strip()
        if user_input == "1":
            return True
        elif user_input == "2":
            return False
        else:
            print("Некорректный ввод. Введите 1 или 2.")
