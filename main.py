# main.py
import hangman_module


import random   


#the other way to solve the programm
file=open('C:/Users/arshia.naeem/Documents/words.txt')
new=list()
for line in file:
   # print(line) 
   word=line.split()
   #print(word) 
   for i in word:
      #print(i)
      if i not in new:
         new.append(i)
random_word = random.choice(new)
print(random_word)

# Define your words here
my_words = random_word#['python', 'logic', 'compiler', 'module']
print(my_words)

# Call the function from your module
hangman_module.play_hangman(my_words, total_guesses=8)