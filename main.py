def main():
    word = "drama"
    lives = 5
    current = ["_"] * len(word)

    stages = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
    ] 

    while lives != 0:
        display(lives, current, stages)
        if "".join(current) == word:
            print("You got it correct! Your word was", word)
            return
        attempt = guess(word)
        if attempt in word:
            current = transform(word, current, attempt)
            print(current)
        else:
            lives -= 1

def guess(word):
    attempt = input("Char: ")
    return attempt

def transform(word, current, attempt):
    for i in range(len(word)):
        if attempt == word[i]:
            current[i] = attempt
    return current

def display(lives, current, stages):
    print(stages[5 - lives]) 
    print(" ".join(current))

main()
    
