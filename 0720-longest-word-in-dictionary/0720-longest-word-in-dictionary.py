class Solution:
    def __init__(self):
        self.child={}
        self.pre=0
        self.end=0
    def longestWord(self, words: list[str]) -> str:
        
        for word in words:
            root=self
            for ch in word:
                if ch not in root.child:
                    root.child[ch]=Solution()
                root=root.child[ch]
                root.pre+=1
            root.end+=1
        ans=""
        for word in words:
            root=self
            flg=1
            for ch in word:
                if root.child[ch].end==0:
                    flg=0
                    break
                root=root.child[ch]
            if flg and len(ans)==len(word):
                ans=min(ans,word)
            if flg and len(ans)<len(word):
                ans=word
        return ans


        