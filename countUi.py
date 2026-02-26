"""
Code written by Kevin Sylvia (2/25/26)
"""
import time
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
END_MARKER = "END"

def send_to_microservice(input_text):
	"""
	Sends input text to the microservice for counting items, words, and characters.
	"""
	with open("countRecieve.txt", "w") as file:
		file.write(input_text)

	time.sleep(5)

	with open("itemCount.txt", "r") as file:
		item_count = file.read().strip()

	with open("wordCount.txt", "r") as file:
		word_count = file.read().strip()

	with open("characterCount.txt", "r") as file:
		character_count = file.read().strip()

	print(f"Item count: {item_count}")
	print(f"Word count: {word_count}")
	print(f"Character count: {character_count}\n")

def test_txt_file_count():
	"""
	Tests the microservice with a .txt file input.
	"""
	file_path = input("Enter a .txt file name to test (needs to be in same directory): ").strip()

	if not file_path.lower().endswith(".txt"):
		print("File must be a .txt file.\n")
		return

	if not os.path.isabs(file_path):
		file_path = os.path.join(BASE_DIR, file_path)

	try:
		with open(file_path, "r") as file:
			input_text = file.read()
	except FileNotFoundError:
		print("File not found.\n")
		return

	if not input_text.strip():
		print("Text file is empty.\n")
		return

	send_to_microservice(input_text)

while True:
	"""
	Loop for user input. Allows the user to enter text, quit, or test a .txt file.
	"""
	print("Enter text to count. Type END on its own line to submit, q to quit, or file to test a .txt file.")
	first_line = input()
	first_line_clean = first_line.strip()

	if first_line_clean.lower() == "q":
		exit()

	if first_line_clean.lower() == "file":
		test_txt_file_count()
		continue

	if first_line_clean.upper() == END_MARKER:
		print("Not a valid option:\n")
		continue

	lines = [first_line]
	while True:
		next_line = input()
		if next_line.strip().upper() == END_MARKER:
			break
		lines.append(next_line)

	user_input = "\n".join(lines)

	if not user_input.strip():
		print("Not a valid option:\n")
		continue

	send_to_microservice(user_input)
