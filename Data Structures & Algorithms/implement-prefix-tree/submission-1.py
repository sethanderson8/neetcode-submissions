class PrefixTree:
    class _TrieNode:
        def __init__(self):
            self.children = {}
            self.eow = False

    def __init__(self):
        self.root = self._TrieNode()

    def insert(self, word: str) -> None:
        temp = self.root
        for char in word:
            if char not in temp.children:
                temp.children[char] = self._TrieNode()
            temp = temp.children[char]
        temp.eow = True

    def _find_node(self, prefix: str):
        temp = self.root
        for char in prefix:
            if char not in temp.children:
                return None
            temp = temp.children[char]
        return temp

    def search(self, word: str) -> bool:
        node = self._find_node(word)
        return node is not None and node.eow
        
    def startsWith(self, prefix: str) -> bool:
        return self._find_node(prefix) is not None
        