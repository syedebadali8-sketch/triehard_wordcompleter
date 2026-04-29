import csv
from main import insert, delete, isWord, allWordsWithPrefix

FILE_NAME = "data.csv"

word_frequency = {}
word_status = {}
history = []


# ---------------- LOAD ---------------- #

def load_data(trie):
    try:
        f = open(FILE_NAME, "r") # Open the CSV file in read mode
        reader = csv.reader(f) # Create a CSV reader object to read file row by row
        next(reader)           # Skip the first row (header: word, frequency, status)

        for row in reader:
            word = row[0]
            freq = int(row[1])
            status = row[2]

            word_frequency[word] = freq            # Store freq in dictionary
            word_status[word] = status             # Store status in dictionary 

            if status == "active":
                insert(trie, word)

        f.close()

    except:
        pass

# ---------------- SAVE ---------------- #

def save_data():
    f = open(FILE_NAME, "w", newline="")
    writer = csv.writer(f)

    writer.writerow(["word", "frequency", "status"])

    for w in word_status:
        # Write each word, its frequency, and status to the CSV file
        writer.writerow([w, word_frequency.get(w, 0), word_status[w]])

    f.close()

# ---------------- HISTORY ---------------- #

def add_to_history(word):
    word = word.lower()
    # Add the word to history if it's not empty and not already in the history list
    if word and word not in history:
        history.append(word)

def get_history():
    # Return the last 10 words from history, or all if there are less than 10
    return history[-10:]

# ---------------- UPDATE ---------------- #

def update_frequency(word):
    word = word.lower()
    # Increment the frequency count for the given word and mark it as active
    word_frequency[word] = word_frequency.get(word, 0) + 1
    word_status[word] = "active"

    add_to_history(word)
    save_data()

# ---------------- SUGGESTIONS ---------------- #

def get_top_suggestions(trie, prefix):
    words = allWordsWithPrefix(trie, prefix)
    # Sort the words based on their frequency in descending order and return the top 15 suggestions
    words.sort(key=lambda w: word_frequency.get(w, 0), reverse=True)
    return words[:15]

# ---------------- ADD / DELETE ---------------- #

def add_word_persistent(trie, word):
    word = word.lower()

    if not isWord(trie, word):
        insert(trie, word)
        word_status[word] = "active"
        word_frequency[word] = word_frequency.get(word, 1)
        save_data()
        return True

    return False

def delete_word_persistent(trie, word):
    word = word.lower()

    if isWord(trie, word):
        delete(trie, word)
        word_status[word] = "deleted"
        word_frequency[word] = 0
        save_data()
        return True

    return False

# ---------------- CURRENT WORD ---------------- #

def get_current_word(text):
    parts = text.split()
    # Return the last word (current word being typed)
    # If text is empty, return empty string instead of error
    return parts[-1].lower() if parts else ""