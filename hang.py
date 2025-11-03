import random

print(r'''
 _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/     ''')


HANGMANPICS = [r'''
  +---+
  |   |
      |
      |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']


#spitting the words from the file
with open("words.txt", 'r') as file:
    words = file.read().splitlines()

#choose a random word from the file
chosen_word = random.choice(words)
print(chosen_word)

#creating the dashes
dash_arr = []
for i in range(len(chosen_word)):
    dash_arr.append("_")
dash_string = " ".join(dash_arr)  #convert the array to a string for cleaner output
print(dash_string)




lives_left = True
n = 0 
lives = 7



#game logic
while lives_left:

    guess = input("Guess a letter: ").lower()
    #replace dashesh with letters
    chosen_word_length = len(chosen_word)
    if guess in chosen_word:
        for i in range(chosen_word_length):
            if chosen_word[i] == guess:
                dash_arr[i] = guess
    
    else:   
        lives -= 1
        
        print(HANGMANPICS[n]) 
        n += 1 #increments so that we go to the next index in HANGMANPICS array everytime the user is wrong
        if lives < 1 :
            print("You have lost!")
            print(f"The word was {chosen_word}")
            lives_left = False
    
    print(" ".join(dash_arr))

    #winning logic
    if chosen_word == "".join(dash_arr):
        print("You won!")
        print(f"The word is {chosen_word}")
        break



