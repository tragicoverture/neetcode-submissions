class Solution:
    def isPalindrome(self, s: str) -> bool:
        # have 2 pointers start from opposite sides
        # compare both pointers chars, if they match move left up by 1 and right down by 1 until pointers are equal
        # if at any point they are not equal, return false
        # if loop finishes return true
        new_s = "".join([char.lower() for char in s if char.isalnum()])
        print(new_s)
        n = len(new_s)
        left = 0
        right = n - 1
        while left <= right:
            if new_s[left] != new_s[right]:
                print(f"{left}: {new_s[left]}")
                print(f"{right}: {new_s[right]}")
                return False
            left += 1
            right -=1
        return True
        