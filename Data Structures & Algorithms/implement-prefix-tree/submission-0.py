class PrefixTree:
    class _TrieNode:
        def __init__(self):
            self.children = {}
            self.eow = ""

    def __init__(self):
        self.root = self._TrieNode()

    def insert(self, word: str) -> None:
        temp = self.root
        for i in range(len(word)):
            char = word[i]
            if char not in temp.children:
                temp.children[char] = self._TrieNode()
            temp = temp.children[char]
            if i == len(word) - 1:
                temp.eow = word

    def search(self, word: str) -> bool:
        temp = self.root
        for i in range(len(word)):
            char = word[i]
            if char not in temp.children:
                return False
            else:
                temp = temp.children[char]
            if i == len(word) - 1 and temp.eow == word:
                return True
        return False
        
    def startsWith(self, prefix: str) -> bool:
        temp = self.root
        for i in range(len(prefix)):
            char = prefix[i]
            if char not in temp.children:
                return False
            else:
                temp = temp.children[char]
        return True
        