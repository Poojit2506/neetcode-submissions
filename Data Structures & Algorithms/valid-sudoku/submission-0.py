class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for r in range(9):
            check = set()
            for c in range(9):
                if board[r][c] in check:
                    return False
                elif (board[r][c] not in check and board[r][c] != "."):
                    check.add(board[r][c])
                  
            
        for c in range(9):
            check = set()
            for r in range(9):
                if board[r][c] in check:
                    return False
                elif (board[r][c] not in check and board[r][c] != "."):
                    check.add(board[r][c])
                    
        
        for box_r in range(0,9,3):
            for box_c in range(0,9,3):
                check = set()
                for r in range(box_r, box_r+3):
                    for c in range(box_c,box_c+3):
                        if board[r][c] in check:
                            return False
                        elif (board[r][c] not in check and board[r][c] != "."):
                            check.add(board[r][c])
                             
        
       
        return True