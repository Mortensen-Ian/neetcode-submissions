class PrefixTree:

    def __init__(self):
        self.n = dict()

    def insert(self, word: str) -> None:
        cur = self.n
        for let in word:
            if let not in cur:
                cur[let] = dict()
            cur = cur[let]
        cur["#"] = ""

    def search(self, word: str) -> bool:
        cur = self.n
        for let in word:
            if let not in cur:
                return False
            cur = cur[let]
        return "#" in cur

    def startsWith(self, prefix: str) -> bool:
        cur = self.n
        for let in prefix:
            if let not in cur:
                return False
            cur = cur[let]
        return True
        