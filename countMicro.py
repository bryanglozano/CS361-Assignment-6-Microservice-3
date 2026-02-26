"""
Code written by Kevin Sylvia (2/25/26)
Basic microservice that counts the number of items, words, and characters
from the countRecieve.txt file and writes the results to itemCount.txt, 
wordCount.txt, and characterCount.txt, for testing purposes or if wanted a 
supplied txt file can be used instead of writing to the countRecieve.txt file.
"""
import time

def get_item_count(input_text):
	"""
	Counts the number of non-empty lines in the input text.
	"""
	items = [line.strip() for line in input_text.splitlines() if line.strip()]
	return len(items)

def get_character_count(input_text):
	"""
	Counts the number of characters in the input text, even special characters
	"""
	character_total = 0
	for character in input_text:
		if character != "\n" and character != "\r":
			character_total += 1
	return character_total

while True:
	time.sleep(1)
	with open('countRecieve.txt', 'r+') as file:
		input_text = file.read()

		if input_text.strip():
			time.sleep(2)

			item_count = str(get_item_count(input_text))
			word_count = str(len(input_text.split()))
			character_count = str(get_character_count(input_text))

			file.seek(0)
			file.truncate()

			with open('itemCount.txt', 'w') as item_file:
				item_file.write(item_count)

			with open('wordCount.txt', 'w') as word_file:
				word_file.write(word_count)

			with open('characterCount.txt', 'w') as char_file:
				char_file.write(character_count)
