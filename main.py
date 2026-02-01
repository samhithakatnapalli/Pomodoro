import math
from tkinter import *

# ------------------------------------------- CONSTANTS --------------------------------------#
PINK = "#cb4f94"
GREEN = "#598b6d"
RED = "#c88484"
ORANGE = "#fce7ce"
FONT = "Courier"
WORK_MINUTES = 25
SHORT_BREAK = 5
LONG_BREAK = 20
cycle = 0
timer_running = None

# ----------------------------------------- TIMER RESET ---------------------------------------#
def reset_timer():
    window.after_cancel(timer_running)
    canvas.itemconfig(timer_text, text = "00:00")
    task_done.config(text = "")
    title.config(text = "Timer")
    global cycle
    cycle = 0

# ----------------------------------------TIMER MECHANISM --------------------------------------#
def start_timer():
    global cycle
    cycle += 1

    if cycle in [1, 3, 5, 7]:
        counting_timer(WORK_MINUTES * 60)
        title.config(text="Work")
    elif cycle in [2, 4, 6]:
        counting_timer(SHORT_BREAK * 60)
        title.config(text="Short Break", fg = GREEN)
    elif cycle == 8:
        counting_timer(LONG_BREAK * 60)
        title.config(text="Long Break", fg = GREEN)

# ------------------------------------------ COUNTDOWN -----------------------------------------#
def counting_timer(timer):
    minutes = math.floor(timer/60)
    seconds = timer % 60
    # "CANVAS.ITEMCONFIGURE" same as ".CONFIGURE BUT FOR CANVAS"
    canvas.itemconfig(timer_text, text= f"{minutes:02}:{seconds:02}")
    if timer > 0:
        global timer_running
        timer_running = window.after(1000, counting_timer, timer - 1)
    else:
        start_timer()
        marks = ""
        for _ in range(math.floor(cycle/2)):
            marks += "✔"
        task_done.config(text = marks)


# ---------------------------------------------- UI --------------------------------------------#
window = Tk()
window.title("Pomodoro")
window.minsize(width = 400, height = 450)
window.config(padx = 100, pady = 50, bg = ORANGE)

#TITLE
title = Label(text = "Timer", font = (FONT, 24,"bold"), fg=RED, bg=ORANGE, highlightthickness = 0)
title.grid(row = 0, column = 1)

# ---------------------------------------- TOMATO AND TIMER ------------------------------------#
canvas = Canvas(width=200, height=223, bg=ORANGE, highlightthickness = 0)
tomato = PhotoImage(file="tomato.png")
canvas.create_image(100, 111, image=tomato)
timer_text = canvas.create_text(102, 130, text="00:00", fill="white", font=(FONT, 30,"bold"))
canvas.grid(row = 2, column = 1)

# ------------------------------------------ BUTTONS -------------------------------------------#
start_button = Button(window, text= "Start", font= (FONT, 12, "bold"), fg=GREEN, command= start_timer)
start_button.grid(row = 3, column = 0)

reset_button = Button(window, text= "Reset", font= (FONT, 12 ,"bold"), fg=RED, command= reset_timer)
reset_button.grid(row = 3, column = 2)

# ---------------------------------------- CHECK-MARK -----------------------------------------#
task_done = Label(font=(FONT,10,"bold"), fg= GREEN, bg= ORANGE, highlightthickness = 0)
task_done.grid(row = 4, column = 1)


window.mainloop()