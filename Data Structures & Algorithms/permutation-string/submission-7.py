from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_len = len(s1)
        if s1_len > len(s2):
            return False

        s1_map = Counter(s1)
        s2_map = {}
        left = 0

        for right in range(len(s2)):
            # 1. Add the new character on the right
            right_char = s2[right]
            s2_map[right_char] = s2_map.get(right_char, 0) + 1

            # 2. Once window exceeds s1_len, shrink from the left
            if right - left + 1 > s1_len:
                left_char = s2[left]
                s2_map[left_char] -= 1
                if s2_map[left_char] == 0:
                    del s2_map[left_char]  # Delete 0-count keys so == works properly
                left += 1

            # 3. Check match at every valid window position
            if s1_map == s2_map:
                return True
        return False