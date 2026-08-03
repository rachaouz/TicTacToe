import random
import tkinter as tk #la bib pour les window et label et frames

def next_turn(row, column):
    global player # jutilise la variable player au lieu de directement x et o dans le cas ou je voudrais changer de vars

    if buttons[row][column]['text'] == "" and check_winner() is False: #si vide et tjr pas de winner

        buttons[row][column]['text'] = player #un player joue

        result = check_winner() #je check si il a gagner

        if result is False: #si non je change de player aka passe a un autre tour
            player = players[1] if player == players[0] else players[0]
            label.config(text=(player + " turn")) #mets a jour l'affichage
        elif result is True:
            label.config(text=(player + " wins"))#si gagnant jaffiche ça
        elif result == "Tie":
            label.config(text="Tie!")# egaux jaffiche tie



    if empty_spaces() is False:
        for row in range(3):
            for column in range(3):
                buttons[row][column].config(bg="yellow")
        return "Tie"

    return False

def check_winner():
    for row in range(3):
        if buttons[row][0]['text'] == buttons[row][1]['text'] == buttons[row][2]['text'] != "":
            buttons[row][0].config(bg="green")
            buttons[row][1].config(bg="green")
            buttons[row][2].config(bg="green")
            return True

    for column in range(3):
        if buttons[0][column]['text'] == buttons[1][column]['text'] == buttons[2][column]['text'] != "":
            buttons[0][column].config(bg="green")
            buttons[1][column].config(bg="green")
            buttons[2][column].config(bg="green")
            return True

    if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != "":
        buttons[0][0].config(bg="green")
        buttons[1][1].config(bg="green")
        buttons[2][2].config(bg="green")
        return True

    if buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != "":
        buttons[0][2].config(bg="green")
        buttons[1][1].config(bg="green")
        buttons[2][0].config(bg="green")
        return True

    if empty_spaces() is False:
        for row in range(3):
            for column in range(3):
                buttons[row][column].config(bg="yellow")
        return "Tie"

    return False  

def empty_spaces():
    spaces = 9
    for row in range(3):
        for column in range(3):
            if buttons[row][column]['text'] != "":
                spaces -= 1
    return spaces != 0


def reset_board():
    global player
    player = random.choice(players)
    label.config(text=player + " turn")

    for row in range(3):
        for column in range(3):
            buttons[row][column].config(text="", bg="#F0F0F0")


def new_game():
    global welcome_frame
    welcome_frame.destroy()
    label.pack(side="top")
    restart_button.pack(pady=5)
    frame.pack()
    reset_board()


window = tk.Tk()
window.title("Tic Tac Toe")

players = ["x", "o"]
player = random.choice(players)

buttons = [[0, 0, 0],
           [0, 0, 0],
           [0, 0, 0]]

# Label créé directement dans window 
label = tk.Label(window, text="Cliquez pour commencer le jeu", font=('consolas', 12))
label.pack(side="top")

welcome_frame = tk.Frame(window)
welcome_frame.pack()

button1 = tk.Button(welcome_frame, text="Commencer", font=('consolas', 12), command=new_game)
button1.pack(padx=10, pady=5)

frame = tk.Frame(window)

for row in range(3):
    for column in range(3):
        buttons[row][column] = tk.Button(frame, text="", font=('consolas', 40), width=5, height=2,
                                          command=lambda row=row, column=column: next_turn(row, column))
        buttons[row][column].grid(row=row, column=column)

# Restart créé mais pas encore affiché et apparaît seulement au clic sur "Commencer"
restart_button = tk.Button(window, text="Restart", font=('consolas', 12), command=reset_board)

window.mainloop()