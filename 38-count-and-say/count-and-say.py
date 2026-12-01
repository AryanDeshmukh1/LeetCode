class Solution(object):
    def countAndSay(self, n):

        # Step 1: Start with the first sequence
        result = "1"

        # Step 2: Generate the next sequence n-1 times
        for _ in range(n - 1):

            new_result = ""

            i = 0

            # Step 3: Traverse the current string
            while i < len(result):

                count = 1

                # Step 4: Count consecutive identical characters
                while i + 1 < len(result) and result[i] == result[i + 1]:
                    count += 1
                    i += 1

                # Step 5: Add count and character to new string
                new_result += str(count) + result[i]

                # Move to the next group
                i += 1

            # Step 6: Update result
            result = new_result

        return result