class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set:
            return 0

        front = {beginWord}
        back = {endWord}
        visited = {beginWord, endWord}
        steps = 1
        lower_alphabet = "abcdefghijklmnopqrstuvwxyz"

        while front and back:
            # Alternate so tthat the smaller frontier is chosen to minimize
            # branching
            if len(front) > len(back):
                front, back = back, front
            
            # the next level we are searching
            next_front = set()
            for word in front:
                for i in range(len(word)):
                    for ch in lower_alphabet:
                        if ch != word[i]:
                            neighbor = word[:i] + ch + word[i + 1:]
                            # Frontiers met in the middle, return the ans
                            if neighbor in back:
                                return steps + 1
                            # Otherwise, explore the neighbor if valid and not visited
                            if neighbor in word_set and neighbor not in visited:
                                visited.add(neighbor)
                                next_front.add(neighbor)

            front = next_front
            steps += 1

        return 0