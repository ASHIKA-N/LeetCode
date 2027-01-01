class Trie:
    def __init__(self):
        self.child={}
        self.end=False
    def insert(self, word: str) -> None:
        root=self
        for ch in word:
            if ch not in root.child:
                root.child[ch]=Trie()
            root=root.child[ch]
        root.end=True

    def search(self, word: str) -> bool:
        root=self
        for ch in word:
            if ch not in root.child:
                return False
            root=root.child[ch]
        return root.end
        
    def startsWith(self, prefix: str) -> bool:
        root=self
        for ch in prefix:
            if ch not in root.child:
                return False
            root=root.child[ch]
        return True
        

# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)