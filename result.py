from config import SCAM_SIGNS
from answer import final_title

def show_results(correct, score, lives, total):
    print("=============================================================")
    print(f"        ИТОГ:                                               ")
    print("=============================================================")
    print(f"Правильных ответов: {correct} из {total}")
    print(f"Итоговый счет:      {score} очков")
    print(f"Оставшиеся жизни:   {lives}")
    print()
    print(final_title(score, total))
    print()
    print("Главные признаки скама:")
    for sign in SCAM_SIGNS:
        print(f" - {sign}")
