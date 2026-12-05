
class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """

        cleaned = ""

        # Step 1: Keep only letters and numbers
        for char in s:
            if char.isalnum():
                cleaned += char.lower()

        # Step 2: Check if string reads the same backwards
        return cleaned == cleaned[::-1]
