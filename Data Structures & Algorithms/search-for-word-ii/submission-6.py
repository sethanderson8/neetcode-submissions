class Solution:
    class _TrieNode:
        def __init__(self):
            self.children = {}
            self.eow = ""

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # Approaches
        # Store all the words in a PrefixTrie
        # iterate over all cells in the gird
        # As soon as you see a cell that is the start of a word, search (up, down, left, right) bounded
        # and not going backwardto see if that leads to a complete
            # only explore paths that are in the tree's children as you keep searching
            # once we run into a word that is complete, then add to the ans list
        root_node = self._TrieNode()
        for word in words:
            cur = root_node
            for char in word:
                if char not in cur.children:
                    cur.children[char] = self._TrieNode()
                cur = cur.children[char]
            cur.eow = word

        found_words = set()

        for y in range(len(board)):
            for x in range(len(board[0])):
                if board[y][x] in root_node.children:
                    searched = set()
                    cur_node = root_node
                    self._explore_board(board, cur_node.children[board[y][x]], searched, found_words, y, x)

        return list(found_words)

    def _explore_board(self, board, cur_node, searched, found_words, y, x):
        searched.add((y, x))
        if cur_node.eow and cur_node.eow not in found_words:
            found_words.add(cur_node.eow)
        next_to_search = [(y-1, x), (y+1, x), (y, x-1), (y, x+1)]
        for next_y, next_x in next_to_search:
            # if it has not been searched already, within board bounds, and the char is present in the cur_node.children
            # then we will search it
            if ((next_y, next_x) not in searched and next_y >= 0 and next_x >= 0 and
             next_y < len(board) and next_x < len(board[0]) and board[next_y][next_x] in cur_node.children):
                self._explore_board(board, cur_node.children[board[next_y][next_x]], searched, found_words, next_y, next_x)

        searched.remove((y, x))
            


    #    board=[
    #    ["o","a","a","n"],
    #    ["e","t","a","e"],
    #    ["i","h","k","r"],
    #    ["i","f","l","v"]]
        # searched: o, a, t, 
