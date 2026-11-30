class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        rows, cols = len(board), len(board[0])
        
        # Pass 1: Compute next state using temporary markers (-1 and 2)
        for r in range(rows):
            for c in range(cols):
                live_neighbors = 0
                for dr in (-1, 0, 1):
                    for dc in (-1, 0, 1):
                        if dr == 0 and dc == 0:
                            continue
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < rows and 0 <= nc < cols and abs(board[nr][nc]) == 1:
                            live_neighbors += 1
                            
                # Rule 1 & Rule 3: Live cell dies (< 2 or > 3 live neighbors)
                if board[r][c] == 1 and (live_neighbors < 2 or live_neighbors > 3):
                    board[r][c] = -1
                # Rule 4: Dead cell becomes live (exactly 3 live neighbors)
                elif board[r][c] == 0 and live_neighbors == 3:
                    board[r][c] = 2
                    
        # Pass 2: Finalize states (-1 -> 0, 2 -> 1)
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == -1:
                    board[r][c] = 0
                elif board[r][c] == 2:
                    board[r][c] = 1