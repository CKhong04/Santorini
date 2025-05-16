import tkinter as tk
from tkmacosx import Button as B

class Timer():

    def __init__(self):
        self.window = tk.Tk()
        self.window.title("2 Player Timers")
        self.window.geometry('400x200')
        self.current_player = 1
        self.length_time = 120 #Set default length of timer to 2 minutes
        self.p1_time_left = self.length_time
        self.p2_time_left = self.length_time
        
        #Default values to start
        self.p1_remain_time = self.length_time
        self.p2_remain_time = self.length_time

        #Button to start player 1's timer at the start
        self.btn_start_timer = B(self.window, command=self.start_timer, text = "Click to start the game.")
        self.btn_start_timer.grid(row=0, column=0)

        #Button for changing to start the other's timer
        self.btn_change_timer = B(self.window, command=self.change_timer, text = "Click for other player's timer.")

        #Create labels to store the remaining time left for each player.
        self.lbl_p1_timer = tk.Label(self.window, text = f"Player 1 has {self.p1_time_left//60} minutes, {self.p1_time_left%60} seconds left!", height=2)
        self.lbl_p2_timer = tk.Label(self.window, text = f"Player 2 has {self.p2_time_left//60} minutes, {self.p2_time_left%60} seconds left!")

        self.window.mainloop()

    def start_timer(self):
        #Destroy the start timer button
        self.btn_start_timer.destroy()

        #Add the button to press to go between timers
        self.btn_change_timer.grid(row=0, column = 0)

        #Add the timers' labels in the UI
        self.lbl_p1_timer.grid(row = 1, column = 0)
        self.lbl_p2_timer.grid(row = 2, column = 0)

        #Call the update timer function
        self.update_timer()

    def update_timer(self):
        if self.current_player == 1 and self.p1_time_left > 0:
            self.p1_time_left -= 1
            self.lbl_p1_timer.configure(text=f"Player 1 has {self.p1_time_left//60} minutes, {self.p1_time_left%60} seconds left!")
            #Call this function again in 1000 ms (1 second)
            self.window.after(1000, self.update_timer) 
        elif self.current_player == 2:
            self.p2_time_left -= 1
            self.lbl_p2_timer.configure(text=f"Player 2 has {self.p2_time_left//60} minutes, {self.p2_time_left%60} seconds left!")
            #Call this function again in 1000 ms (1 second)
            self.window.after(1000, self.update_timer) 
        else:
            self.window.destroy()
        
    
    def change_timer(self):
        #Change the current player to the other.
        if self.current_player == 1:
            self.current_player = 2
        else:
            self.current_player = 1
        #Do not need extra call to update_timer, as it will continue 


if __name__ == "__main__":
    Timer()