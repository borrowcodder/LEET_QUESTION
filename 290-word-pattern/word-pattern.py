class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:

        words = s.split()

        if len(pattern) != len(words):
            return False

        dictionary = {}
        reverse_dictionary = {}

        for char, word in zip(pattern, words):

            if char in dictionary:
                if dictionary[char] != word:
                    return False
            else:
                dictionary[char] = word

            if word in reverse_dictionary:
                if reverse_dictionary[word] != char:
                    return False
            else:
                reverse_dictionary[word] = char

        return True