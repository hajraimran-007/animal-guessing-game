from select_animal import select_animal
from get_hint import get_hint
from create_hidden_word import create_hidden_word
from display_status import display_status
from update_word import update_word


animal = select_animal()
hint = get_hint(animal)
hidden_word = create_hidden_word(animal)

wrong_attempts = 5
guessed_letters = []

print("===== ANIMAL GUESSER GAME =====")
print("Hint:", hint)

while wrong_attempts > 0 and "❌" in hidden_word:

    display_status(hidden_word, wrong_attempts)

    letter = input("Enter a letter: ").lower()

    if letter in guessed_letters:
        print("You already entered this letter!")
        continue

    guessed_letters.append(letter)

    if update_word(animal, hidden_word, letter):
        print("Correct!")

    else:
        wrong_attempts -= 1
        print("Wrong!")

if "❌" not in hidden_word:
    print("\nCongratulations!")
    print("You guessed:", animal)

else:
    print("\nGame Over!")
    print("The animal was:", animal)