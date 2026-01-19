import random

error = [
    # 0
    """
      _____
      |   |
          |
          |
          |
          |
    =========
    """,
    # 1
    """
      _____
      |   |
      O   |
          |
          |
          |
    =========
    """,
    # 2
    """
      _____
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    # 3
    """
      _____
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    # 4
    """
      _____
      |   |
      O   |
     /|\  |R
          |
          |
    =========
    """,
    # 5
    """
      _____
      |   |
      O   |
     /|\  |
      /   |
          |
    =========
    """,
    # 6
    """
      _____
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========
    """
]


def load_words(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    words = []
    for line in lines:
        words.append(line.strip())
    return words


def update_mask(word, letter, mask):
    """Открывает все позиции буквы в маске слова"""
    for i in range(len(word)):
        if word[i] == letter:
            mask[i] = letter
    return mask


def draw_hangman(errors_count):
    """Возвращает ASCII виселицу по количеству ошибок"""
    return error[errors_count]


def is_win(mask):
    """Проверяет победу - нет ли подчёркиваний"""
    return '_' not in mask


def is_lose(errors_count):
    """Проверяет поражение - достигнут максимум ошибок"""
    return errors_count >= len(error) - 1


def get_valid_letter():
    """Получает валидную русскую букву"""
    while True:
        letter = input("Введите букву: ").lower()
        print(f"Вы ввели: {letter}")
        if len(letter) == 1 and letter.isalpha() and 'а' <= letter <= 'я':
            print("Отлично!")
            return letter
        else:
            print("Введите одну букву кириллицы (а-я)!")


def print_game_state(mask, errors_count, guessed_letters):
    """Выводит текущее состояние игры"""
    print(draw_hangman(errors_count))
    print(' '.join(mask))
    print(f"Ошибок: {errors_count}/{len(error) - 1}")
    print(f"Буквы: {', '.join(guessed_letters)}")


def show_result(won, word, mask):
    """Показывает результат игры"""
    if won:
        print("🎉 ПОБЕДА! Слово:", ''.join(mask))
    else:
        print("💀 Проиграл!")
        print(draw_hangman(len(error) - 1))
        print("Слово было:", word)


def play_game():
    """Основная игровая логика"""
    words = load_words("words.txt")
    word = random.choice(words)
    word_length = len(word)
    mask = ['_'] * word_length
    errors_count = 0
    guessed_letters = []

    print_game_state(mask, errors_count, guessed_letters)

    while not is_win(mask) and not is_lose(errors_count):
        letter = get_valid_letter()

        if letter in guessed_letters:
            print("Буква уже вводилась!")
            continue

        guessed_letters.append(letter)

        if letter in word:
            print("Угадал!")
            mask = update_mask(word, letter, mask)
        else:
            errors_count += 1
            print("Не угадал!")

        print_game_state(mask, errors_count, guessed_letters)

    show_result(is_win(mask), word, mask)


def main():
    while True:
        print("\n1. Новая игра")
        print("2. Выход")
        choice = input("Выберите пункт меню: ")

        if choice == "1":
            play_game()
        elif choice == "2":
            print("Выход из игры. Пока!")
            break
        else:
            print("Неверный пункт меню, попробуйте еще раз.")


if __name__ == "__main__":
    main()