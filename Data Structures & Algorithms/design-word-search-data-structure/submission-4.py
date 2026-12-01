class WordDictionary:
    class _TrieNode:
        def __init__(self):
            self.children = {}
            self.eow = False

    def __init__(self):
        self.root = self._TrieNode()
        

    def addWord(self, word: str) -> None:
        cur = self.root
        for char in word:
            if char not in cur.children:
                cur.children[char] = self._TrieNode()
            cur = cur.children[char]
        cur.eow = True
        

    def search(self, word: str) -> bool:
        return self._search_helper(self.root, word, 0)

    def _search_helper(self, cur, word: str, ind):
        if ind == len(word):
            return cur.eow

        char = word[ind]
        if char == '.':
            for child in cur.children.values():
                if self._search_helper(child, word, ind + 1):
                    return True
            return False
        else:
            if char not in cur.children:
                return False
            return self._search_helper(cur.children[char], word, ind + 1)

        # cur = temp
        # # how to handle case of b...... this would be false sicne there are no more children
        # for i in range(start_ind, len(word)):
        #     char = word[i]
        #     if char == '.':
        #         # no children left so we will return False here
        #         if not temp.children:
        #             return False
        #         # recursive search all children if there are some
        #         for child in temp.children.values():
        #             return self.search_helper(child, word, i + 1)

        #     if char not in cur.children:
        #         return False
        #     else:
        #         cur = cur.children[char]

        # return cur.eow
        
