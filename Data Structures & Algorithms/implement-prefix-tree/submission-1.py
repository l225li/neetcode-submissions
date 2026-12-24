class TrieNode:
    def __init__(self):
        self.isword = False
        self.children = [None] * 26
class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        cur = self.root
        for c in word:
            index = ord(c) - ord('a')
            if not cur.children[index]:
                cur.children[index] = TrieNode()
            cur = cur.children[index]
        cur.isword = True

    def search(self, word: str) -> bool:
        if not word:
            return False
        cur = self.root
        for c in word:
            index = ord(c) - ord('a')
            cur = cur.children[index]
            if not cur:
                return False
        return cur.isword

    def startsWith(self, prefix: str) -> bool:
        if not prefix:
            return False
        cur = self.root
        for c in prefix:
            index = ord(c) - ord('a')
            cur = cur.children[index]
            if not cur:
                return False
        return True
        