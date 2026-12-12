class WordDictionary:

    def __init__(self):
        self.n = dict()

    def addWord(self, word: str) -> None:
        cur = self.n
        for let in word:
            if let not in cur:
                cur[let] = dict()
            cur = cur[let]
        cur["#"] = ""

    def search(self, word: str) -> bool:
        def dfs(i, cur):
            if i == len(word):
                return "#" in cur
            elif word[i] == ".":
                for val in cur.values():
                    if dfs(i+1, val):
                        return True
                return False
            elif word[i] not in cur:
                return False
            else:
                # word[i] != ".":
                return dfs(i+1, cur[word[i]])        
        return dfs(0, self.n)
