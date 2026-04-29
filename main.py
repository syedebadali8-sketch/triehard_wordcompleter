from words_dataset import words   

# Creates and returns an empty trie (root node)
def trie() -> dict:
    return {}

# Creates a trie node
# eow = "end of word" flag → True if this node marks completion of a word
def node(eow=False) -> dict:
    return {
        "eow" : eow
    }

# ---------------- INSERT ---------------- #

# Inserts a word into the trie
# addWord=True means mark last character as end-of-word
# If False, node exists but won't be treated as complete word
def insert(trie:dict, word:str, addWord=True) -> None:
    word = word.lower()   
    iter = len(word)      
    
    for idx in range(iter):
        ch = word[idx]

        if not (ch.isalnum()):
            continue

        # If character node doesn't exist → create it
        if ch not in trie:
            trie[ch] = node()
        
        # If last character of word → mark end-of-word
        if idx == (iter-1):
            trie[ch]["eow"] = addWord
            
        trie = trie[ch]

# ---------------- DELETE ---------------- #

# Deletes a word from trie
# Returns True if deletion successful
def delete(trie: dict, word: str) -> bool:
    word = word.lower()

    # Recursive helper function
    def delete_helper(node, word, depth):

        # Base case: reached end of word
        if depth == len(word):

            # If word doesn't exist → return False
            if not node.get("eow", False):
                return False

            # Unmark end-of-word
            node["eow"] = False

            # If node has no children → safe to delete
            return len(node) == 1  # only "eow" exists

        ch = word[depth]

        # If character not found → word doesn't exist
        if ch not in node:
            return False

        # Recursively check deeper node
        should_delete_child = delete_helper(node[ch], word, depth + 1)

        # If child node should be deleted → remove it
        if should_delete_child:
            del node[ch]

            # Return True if current node becomes useless too
            return len(node) == 1 and not node["eow"]

        return False

    # Start recursive deletion from root
    return delete_helper(trie, word, 0)

# ---------------- UPDATE ---------------- #

# Updates a word in trie
def update(trie:dict, word:str) -> None:
    insert(trie, word)

# ---------------- SEARCH ---------------- #

# Checks whether a word exists in trie
# Returns True if exact word found
def isWord(trie:dict, word:str) -> bool:
    word = word.lower()
    iter = len(word)
        
    # Traverse character-by-character
    for idx in range(iter):
        ch = word[idx]

        # If character path missing → word doesn't exist
        if ch not in trie:
            return False

        # If last character reached → check end-of-word flag
        if idx == (iter-1):
            return trie[ch]["eow"]

        # Move deeper into trie
        trie = trie[ch]
        
    return False

# ---------------- PREFIX ---------------- #

# Returns list of all words starting with given prefix
def allWordsWithPrefix(trie:dict, prefix:str) -> list:
    prefix = prefix.lower()

    if not prefix:
        return []

    for ch in prefix:
        
        if ch not in trie:
            return []             
        trie = trie[ch]

    posWords = []

    # Recursive helper function to collect words
    def getWordsHelper(node: dict, postfix: str):

        # Base case:
        # If node marks end-of-word → add full word to results
        if node["eow"]:
            posWords.append(prefix[:-1] + postfix)  

        # Recursive case:
        # Explore all children nodes
        for ch, child in node.items(): 
            if ch != "eow" and isinstance(child, dict):
                getWordsHelper(child, postfix + ch)

    # Start recursion from last prefix node
    getWordsHelper(trie, prefix[-1] if prefix else "")

    return posWords