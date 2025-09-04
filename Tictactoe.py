#import random library
import random

class Tictactoe:
    #initilize a constructor 
    def __init__(self):
        #initilize field
        self.AI = 'X'
        self.Player = 'O'
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.row = 0
        self.col = 0
      
    #make function to display board
    def displayboard(self):
        for row in self.board:
            print(row)
   
    #resuable function check for empty spaces to see if valid move can me made
    def isValidMove(self, r, c):
        return self.board[r][c] == ""
    #Fuction for aimove that would allow for valid move
    def makeMove(self, r, c, player):
        if self.isValidMove(r,c):
            self.board[r][c] = player
            return True
        return False
    #win condition for the ai to check
    def winCondition(self, player):
        for row in self.board:
            if all(cell == player for cell in row):
                return True
        for col in range(3):
            if all(self.board[row][col] == player for row in range(3)):
                return True
        if all(self.board[i][i] == player for i in range(3)):
            return True
        if all(self.board[i][2-i] == player for i in range(3)):
            return True
    #a function that check if the game is full   
    def isDraw(self):
        return all(self.board[r][c] != "" for r in range(3) for c in range (3))
    #a function that give cpu tactics
    def AIMove(self, firstMove = False):
        #check for opponent is about to win
        for r in range(3):
            for c in range(3):
                if self.isValidMove(r,c):
                    self.board[r][c] = self.Player
                    if self.winCondition(self.Player):
                        self.board[r][c] = self.AI
                        return
                    self.board[r][c] = ""
        #check for if ai can win
        for  r in range(3):
            for c in range(3):
                if self.isValidMove(r,c):
                    self.board[r][c] = self.AI
                    if self.winCondition(self.AI):
                        return
                    self.board[r][c] = ""
        #target the center
        if self.isValidMove(1,1):
            self.makeMove(1,1,self.AI)
            return
        #target dialog square
        for(r,c) in[(0,0),(0,2),(2,0),(2,2)]:
            if self.isValidMove(r,c):
                self.makeMove(r,c,self.AI)
                return
        #target side square
        for (r,c) in [(0,1),(1,0),(1,2),(2,1)]:
            if self.isValidMove(r,c):
                self.makeMove(r,c,self.AI)
                return
    #function for player movement            
    def playerMove(self):
        
        #Continous loop to ensure that player
        while True:
            row = int(input("Enter row (0-2): "))
            col = int(input("Enter col (0-2): "))
            if self.board[row][col] == self.AI:
                print("Invalid move")
                return False
            else:
                self.board[row][col] = self.Player
                return row, col
            
    #Function that make the game run
    def playGame(self):
        print("Starting TicTacToe")
        first = random.randint(1,2)
    #Deternmine AI tactic whether first to make a move
        if first == 1:
            print("player goes first")
        else:
            print("AI goes first!")
            self.AIMove(firstMove = True)
          
        #loop to display board, alternate from player to ai, stop with game win condition
        while True:
            self.displayboard()
           
            # Player move
            self.playerMove()
            
            #display board
            self.displayboard()

            # check win condition player turn
            if self.winCondition(self.Player):
                print("Congulation You Won !!!")
                break
            # check if draw condition for player turn
            if self.isDraw():
                self.displayboard()
                print("You did well, it a draw")
                break
            # ai function
            self.AIMove()
            
            # check the win condition for ai turn
            if self.winCondition(self.AI):
              self.displayboard()
              print("Your weak, AI won")
              break
            #check the drae condition for ai turn
            if self.isDraw():
                self.displayboard()
                print("You did well, it a draw")
                break
#main driver
def main():
    game = Tictactoe()
    game.playGame()
    
if __name__ == "__main__":
    main()
    