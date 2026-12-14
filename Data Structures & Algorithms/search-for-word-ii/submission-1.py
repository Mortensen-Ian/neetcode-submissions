class Try:
    def __init__(self):
        self.n = dict()
        self.word = False
    
    def insert(self, word):
        cur = self
        for let in word:
            if let not in cur.n:
                cur.n[let] = Try()
            cur = cur.n[let]
        cur.word = True

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # Put all the words into a trie.
        head = Try()
        for word in words:
            head.insert(word)
        # Dfs through the grid -- doesn't repeat duplicate prefixes.
        Result = set()
        curWord = []
        def dfs(cur, row, col):
            if (row < 0 or row == len(board) or
                col < 0 or col == len(board[0])
                or board[row][col] not in cur.n):
                return
            curWord.append(board[row][col])
            if cur.n[curWord[-1]].word:
                Result.add("".join(curWord))
            board[row][col] = "#"
            dfs(cur.n[curWord[-1]], row + 1, col)
            dfs(cur.n[curWord[-1]], row - 1, col)
            dfs(cur.n[curWord[-1]], row, col + 1)
            dfs(cur.n[curWord[-1]], row, col - 1)
            board[row][col] = curWord.pop()
        for i in range(len(board)):
            for j in range(len(board[0])):
                dfs(head, i, j)
        return list(Result)