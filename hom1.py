import random
 
x = "apple"  
y = []
z = 0
m = 5

h = [
    """
   
  

    
    
    """,
    """
      O
     /|\\
        
    """,
    """
      O
     /|\\
     / \\
   
    """
]

print("Hangman game. You have 5 wrong tries.")

while z < m:
    s = ""
    for c in x:
        if c in y:
            s += c + " "
        else:
            s += "_ "
    print("\nWord: ", s)

    print(h[z])
    g = input("Guess a letter: ")

    if g in y:
        print("You guessed this letter before.")
        continue

    y.append(g)

    if g in x:
        print("Correct!")
    else:
        z += 1
        print("Wrong! Try number:", z)

    if all(c in y for c in x):
        print("You won! The word was:", x)
        break

if z == m:
    print(h[z])
    print("You lost! The word was:", x)