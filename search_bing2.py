import time
import random
from nltk.corpus import words
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import nltk

# Download the words dataset if not already downloaded
nltk.download('words', quiet=True)

# Get a list of English words
english_word_list = words.words()

# Input: Number of searches to perform
num_searches = int(input("Enter the number of searches you want to perform: "))

# Setup Selenium to connect to the existing Chrome instance
chrome_options = Options()
chrome_options.add_argument("--remote-debugging-port=9222")
chrome_service = Service('C:/WebDriver/chromedriver.exe')  # Update to your ChromeDriver path
driver = webdriver.Chrome(service=chrome_service, options=chrome_options)

# Perform the first search
first_word = random.choice(english_word_list)
first_search_query = f'https://www.google.com/search?q={first_word}'
driver.get(first_search_query)
time.sleep(3)  # Delay after the initial search

# Perform subsequent searches in new tabs
for _ in range(num_searches - 1):
    # Open a new tab
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[-1])  # Switch to the new tab
    
    # Wait and then type a new random word
    time.sleep(3)
    random_word = random.choice(english_word_list)
    driver.get(f'https://www.bing.com/search?q={random_word}')  # Perform a search in Bing
    time.sleep(3)  # Delay after the search

# Close the Selenium driver
driver.quit()
