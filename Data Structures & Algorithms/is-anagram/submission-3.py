class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

    # check if both are the same length
        if (len(s) != len(t)):
            return False

    #convert the first word into a map and store char as number of times they are there 
        first_word = {}
        second_word = {}

    #using the second word search for that into the set
        for char in s:
            if char in first_word:
                first_word[char] += 1
            else:
                first_word[char] = 1

        for char in t:
            if char in second_word:
                second_word[char] += 1
            else:
                second_word[char] = 1
        
        if (first_word == second_word):
            return True
        else:
            return False
    



