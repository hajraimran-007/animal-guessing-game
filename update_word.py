def update_word(animal, hidden_word, letter):

    if letter in animal:

        for i in range(len(animal)):
            if animal[i] == letter:
                hidden_word[i] = letter

        return True

    return False