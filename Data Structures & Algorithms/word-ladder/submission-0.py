class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        
        queue = deque([(beginWord, 1)])
        visited = {beginWord}
        lower_alphabet = "abcdefghijklmnopqrstuvwxyz"

        while queue:
            cur_word, steps = queue.popleft()
            if cur_word == endWord:
                # we return tthe first time right away when cur_word is endWord since we know that is the min path
                # since we are using BFS
                return steps
            
            for i in range(len(cur_word)):
                for char in lower_alphabet:
                    if cur_word[i] != char:
                        neighbor = cur_word[:i] + char + cur_word[i + 1:]
                        # if neighbor in word set and has not been visited, then we visit it, and add steps + 1
                        if neighbor in word_set and neighbor not in visited:
                            visited.add(neighbor)
                            queue.append((neighbor, steps + 1))

        return 0
        