import webbrowser
import time
import random
import pyautogui
from nltk.corpus import words

# Download the words dataset if not already downloaded
import nltk
nltk.download('words')

# Get a list of English words
english_word_list = words.words()

# Number of tabs to open
num_tabs = int(input("Enter the number of tabs to open: "))

# Iterate over the specified number of tabs
for tab_number in range(num_tabs):
    # Get a random word from the list
    random_word = random.choice(english_word_list)

    # Construct a Google search query using the random word
    search_query = f'https://www.google.com/search?q={random_word}'

    # Open the browser and perform the initial 
    webbrowser.open(search_query)
    time.sleep(2)  # Adjust the delay if needed

    # Simulate pressing Ctrl + t to open a new tab
    pyautogui.hotkey('ctrl', 't')
    time.sleep(2)  # Adjust the delay if needed

    # Type the random word in the new tab's search bar
    pyautogui.typewrite(random_word)
    pyautogui.press('enter')

    # Introduce a delay of 10 seconds before opening the next tab
    time.sleep(10)
