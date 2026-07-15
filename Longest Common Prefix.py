class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        prefix=strs[0]
        for i in range(len(prefix)):
            for string in strs:
                if i==len(string) or prefix[i]!=string[i]:
                    return prefix[:i]
        return prefix
        
