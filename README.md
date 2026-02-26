```
Basic microservice that counts the number of items, words, and characters
from the countRecieve.txt file and writes the results to itemCount.txt, 
wordCount.txt, and characterCount.txt, for testing purposes or if wanted a 
supplied txt file can be used instead of writing to the countRecieve.txt file.
```

```bash
To use 
1. run countMicro.py
2. write text to countRecieve.txt 
(note: each line is a an item, each word in the whole text file and each 
character in the whole text file will be counted)
3. the microservice auto checks the file every few seconds and does a count and clears the file.

To recieve
1. once count is done they will be stored in seperate txt files you can read from
item count is in itemCount.txt
word count is in wordCount.txt
character count is in characterCount.txt
```

```
An example Ui program is included to see use and for testing purposes,
this file is countUI.py and isn't needed to run the microservice.
to use test UI start microservice then start UI and use as needed.
CountTest.txt included for a test file txt for UI program testing.
```

This is a UML diagram
![Count Microservice UML sequence diagram](countMicroUML.png)
