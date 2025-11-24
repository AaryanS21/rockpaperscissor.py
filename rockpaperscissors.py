from tkinter import*
import tkinter.font as font
import random
player_score = 0
computer_score = 0
options = [('rock',0),('paper,1'),('scissors',2)]

def computer_wins():
    global player_score,computer_score
    computer_score = computer_score+1
    






#GUI creating main window
game_window = Tk()
game_window.title('Rock Paper Scissors Game')
game_window.config(background='black')
app_font = font.Font(size = 12)
game_title = Label(game_window,text='Rock Paper Scissor',bg = 'black',
                fg = 'yellow',font = font.Font(size=20))
game_title.pack()

winner_label = Label(text="Let's start the game...",bg='Black',fg='White',
                     font =font.Font(size =20),pady=8)
winner_label.pack()























game_window.mainloop()
    