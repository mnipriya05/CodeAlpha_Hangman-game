import random 
#step 1:predefined list
words=["apple","mango","peach","orange","grapes"]

#step 2:choose a random 
word=random.choice(words)

#step 3:create a display
display=["_"]*len(word)

#step 4:track the attempt
attempt=6

#step 5:store the guessed letter
guessed_letters=[]

print("welcome to hangman game")
print("let's start the game")

#step 6 :game loop
while attempt > 0 and "_" in display:
    print("/n:", " ".join(display) )
    print("attempt left:",attempt)
     
    guess=input("enter the letter: ")

    #check if the guessed letter is already exist
    if guess in guessed_letters:
        print("you already guessed that letter")
        continue
    guessed_letters.append(guess)
        

     #step 7:check the guessed letter
    if guess in word:
        print("correct")
    #replace the blanks
        for i in range(len(word)):
            if word[i]==guess:
                display[i]=guess
    else:
        print("wrong")
        attempt-=1

#step 8:result
if "_" not in display:
    print("😎you won,the word was: ",word)
else:
    print("😯you lost,try again")

