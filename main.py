from tkinter import *
import math
import winsound

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 1500
SHORT_BREAK_MIN = 300
LONG_BREAK_MIN = 1500
# ---------------------------- GLOBALS ------------------------------- #
REPS = 0
PAUSE = TRUE
COUNTDOWN_ACTIVE = FALSE #allows only one timer loop to be active 
timer = None
# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    global  COUNTDOWN_ACTIVE, PAUSE
    COUNTDOWN_ACTIVE = FALSE
    PAUSE = TRUE
    window.after_cancel(timer)
    l_check.config(text="")
    l_timer.config(text="Timer")
    canvas.itemconfig(timer_text, text="00:00")

# ---------------------------- TIMER MECHANISM ------------------------------- #


def start_timer():
    global REPS, COUNTDOWN_ACTIVE
    if (not COUNTDOWN_ACTIVE):
        REPS += 1
        #countdown(COUNTDOWN_LIST[REPS]*60)
        COUNTDOWN_ACTIVE = TRUE
        if REPS % 8 == 0:
            countdown(LONG_BREAK_MIN)
            l_timer.config(text="Break",foreground=RED)
        elif REPS % 2 == 0:
            countdown(SHORT_BREAK_MIN)
            l_timer.config(text="Break",foreground=PINK)
        else:
            countdown(WORK_MIN)
            l_timer.config(text="Work",foreground=GREEN)
# ---------------------------- PAUSE MECHANISM ------------------------------- #
def pause_timer():
    global PAUSE, COUNTDOWN_ACTIVE
    PAUSE = not PAUSE
    COUNTDOWN_ACTIVE = TRUE
    match PAUSE:
        case 0:button_pause.config(text="Resume")
        case 1:button_pause.config(text="Pause")
    

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #

def countdown(count):
    count_min = math.floor(count/60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"
    if count_min < 10:
        count_min = f"0{count_min}"
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    global timer, PAUSE
    if count > 0:
        timer = window.after(1000, countdown, count - int(PAUSE))
    else:
        global COUNTDOWN_ACTIVE
        COUNTDOWN_ACTIVE = FALSE
        for x in range(REPS):
            winsound.Beep(4500,5)
            winsound.Beep(1000,5)
        x = ""
        l_check.config(text=x + "✓" * math.floor(REPS / 2))
        start_timer()

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=50, pady=25, bg=YELLOW)

canvas = Canvas(width=200, height=224,bg=YELLOW,highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(102,115,image=tomato_img)
timer_text = canvas.create_text(102, 125, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1,row=1)

l_timer = Label()
l_timer.config(text="Timer",font=(FONT_NAME,35,"bold"),bg=YELLOW,foreground=GREEN)
l_timer.grid(column=1,row=0)

l_check = Label()
l_check.config(text="",font=(FONT_NAME,12,"bold"),bg=YELLOW,foreground=GREEN)
l_check.grid(column=1,row=3)

button_start = Button(text="Start",highlightthickness=0,command=start_timer)
button_start.grid(column=0,row=2)

button_pause = Button(text="Pause",highlightthickness=0,command=pause_timer)
button_pause.grid(column=1,row=2)

button_reset = Button(text="Reset",highlightthickness=0,command=reset_timer)
button_reset.grid(column=2,row=2)

window.mainloop()