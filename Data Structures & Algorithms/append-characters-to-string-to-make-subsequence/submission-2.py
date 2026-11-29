class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        '''
        parameters: string s, string t, all lowercase
        returns: MINIMUM # of chars.
        Really asking: Loop until not valid then return # of chars left.
        Constraints: 
        '''
        i, j = 0, 0

        while i < len(s) and j < len(t):
            if t[j] != s[i]:
                i += 1
            else:
                i += 1
                j += 1
        if j == len(t):
            return 0
        else:
            return len(t)-j