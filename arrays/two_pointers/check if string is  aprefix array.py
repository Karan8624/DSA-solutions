class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        check = ""
        for w in words:
            check += w
            if check not in s:
                return False
            if check == s:
                break

        if check != s:
            return False
        else:
            return True
            

       