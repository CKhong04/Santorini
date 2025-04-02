"""
This prototype aims to replicate the basic functionality of having a player click a position of the grid game board to build a level
Created by: De-arne Baker, 33106797
Date last updated: 2/04/2025

"""


######## ATTMPT 1 #########
# import tkinter as tk
# from tkinter import messagebox


# class BuildingGUI:
#     def __init__ (self, board_size=3):
#         self.board_size = board_size
#         self.window = tk.Tk()
#         self.window.title('Building Prototype')
#         self.board = [[ 0 for _ in range(self.board_size)] for _ in range(self.board_size)]
#         self.position_level = 0 # Integer value for the level number 
#         self.position = [1, 1]
#         self.levels =  {
#             1: "#D3D3D3",
#             2: "#A9A9A9",
#             3: "#696969",
#             4: "#D3D3D3"
#         }
#         self.create_board_buttons()

#     def create_board_buttons(self):
#         self.buttons = [[tk.Button(self.window, text=' ', font=('Arial', 24), width=3, height=3, 
#                                 command=lambda row=row, col=col: self.build_on_position(row, col)) for col in range(self.board_size)]
#                                     for row in range (self.board_size)]
        
#         for row in range(self.board_size):
#             for col in range(self.board_size):
#                     self.buttons[row][col].grid(row=row, column=col)


#     def build_on_position(self, row, col):
#         if self.board[row][col] < 4:
#             self.position = [row, col]
#             self.board[row][col] += 1
#             click_count = self.board[row][col]  
#             # self.buttons[row][0].config(bg="green") self.levels[click_count]
#             self.buttons[row][col].config(bg="green")

    
#         else:
#             messagebox.showerror(
#                 "Invalid Move", "Tower already built. Try again."
#             )

#     def run(self):
#         self.window.mainloop()

# if __name__ == '__main__':
    # board_size = 3
    # movement_game = BuildingGUI(board_size)
    # movement_game.run()

##### ATTEMPT 2 ######


# from tkinter import *
# import random

# def next_turn(row, column):

#     global player

#     if buttons[row][column]['text'] == "" and check_winner() is False:

#         if player == players[0]:

#             buttons[row][column]['text'] = player

#             if check_winner() is False:
#                 player = players[1]
#                 label.config(text=(players[1]+" turn"))

#             elif check_winner() is True:
#                 label.config(text=(players[0]+" wins"))

#             elif check_winner() == "Tie":
#                 label.config(text="Tie!")

#         else:

#             buttons[row][column]['text'] = player

#             if check_winner() is False:
#                 player = players[0]
#                 label.config(text=(players[0]+" turn"))

#             elif check_winner() is True:
#                 label.config(text=(players[1]+" wins"))

#             elif check_winner() == "Tie":
#                 label.config(text="Tie!")

# def check_winner():

#     for row in range(3):
#         if buttons[row][0]['text'] == buttons[row][1]['text'] == buttons[row][2]['text'] != "":
#             buttons[row][0].config(bg="green")
#             buttons[row][1].config(bg="green")
#             buttons[row][2].config(bg="green")
#             return True

#     for column in range(3):
#         if buttons[0][column]['text'] == buttons[1][column]['text'] == buttons[2][column]['text'] != "":
#             buttons[0][column].config(bg="green")
#             buttons[1][column].config(bg="green")
#             buttons[2][column].config(bg="green")
#             return True

#     if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != "":
#         buttons[0][0].config(bg="green")
#         buttons[1][1].config(bg="green")
#         buttons[2][2].config(bg="green")
#         return True

#     elif buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != "":
#         buttons[0][2].config(bg="green")
#         buttons[1][1].config(bg="green")
#         buttons[2][0].config(bg="green")
#         return True

#     elif empty_spaces() is False:

#         for row in range(3):
#             for column in range(3):
#                 buttons[row][column].config(bg="yellow")
#         return "Tie"

#     else:
#         return False


# def empty_spaces():

#     spaces = 9

#     for row in range(3):
#         for column in range(3):
#             if buttons[row][column]['text'] != "":
#                 spaces -= 1

#     if spaces == 0:
#         return False
#     else:
#         return True

# def new_game():

#     global player

#     player = random.choice(players)

#     label.config(text=player+" turn")

#     for row in range(3):
#         for column in range(3):
#             buttons[row][column].config(text="",bg="#F0F0F0")


# window = Tk()
# window.title("Tic-Tac-Toe")
# players = ["x","o"]
# player = random.choice(players)
# buttons = [[0,0,0],
#            [0,0,0],
#            [0,0,0]]

# label = Label(text=player + " turn", font=('consolas',40))
# label.pack(side="top")

# reset_button = Button(text="restart", font=('consolas',20), command=new_game)
# reset_button.pack(side="top")

# frame = Frame(window)
# frame.pack()

# for row in range(3):
#     for column in range(3):
#         buttons[row][column] = Button(frame, text="",font=('consolas',40), width=5, height=2,
#                                       command= lambda row=row, column=column: next_turn(row,column))
#         buttons[row][column].grid(row=row,column=column)

# window.mainloop()


######### ATTEMPT 3 #########

import tkinter as tk
from tkinter import messagebox

class BuildingGUI:
    def __init__(self, board_size=4):
        self.board_size = board_size
        self.window = tk.Tk()
        self.window.title('Building Prototype')

        self.board = [[0 for _ in range(self.board_size)] for _ in range(self.board_size)]

        self.levels = {
            1: "#D3D3D3",  # Light Gray
            2: "#A9A9A9",  # Dark Gray
            3: "#696969",  # Dim Gray
            4: "white"   # Reset color to light gray after 4 clicks
        }

        self.create_board_buttons()

    def create_board_buttons(self):
        self.buttons = [[tk.Button(self.window, 
                                   text=' ', 
                                   font=('Arial', 24), 
                                   width=6, 
                                   height=3,
                                   bg="white",
                                   command=lambda row=row, col=col: self.build_on_position(row, col))
                         for col in range(self.board_size)] for row in range(self.board_size)]

        for row in range(self.board_size):
            for col in range(self.board_size):
                self.buttons[row][col].grid(row=row, column=col)

    def build_on_position(self, row, col):
        click_count = self.board[row][col]
        click_count += 1
        self.board[row][col] = click_count

        if click_count < 4: 
            if click_count in self.levels:
                visual_rep = "* " * click_count 
                self.buttons[row][col].config(bg=self.levels[click_count], text=visual_rep) 
        elif click_count == 4:
                visual_rep = ""
                self.buttons[row][col].config(bg=self.levels[click_count], text=visual_rep)
                
                canvas = tk.Canvas(self.buttons[row][col], width=60, height=60, bg=self.levels[click_count], highlightthickness=0)
                canvas.place(relx=0.5, rely=0.5, anchor="center")
                canvas.create_oval(10, 10, 50, 50, fill="lightblue", outline="lightblue")
                
        else:
            messagebox.showerror("Invalid Move", "Max clicks reached for this position. Try again.")

    def run(self):
        self.window.mainloop()

if __name__ == '__main__':
    board_size = 1  
    game = BuildingGUI(board_size)
    game.run()
