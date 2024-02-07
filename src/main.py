from tkinter import *
import math
import winsound

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#fcc0cb"
RED = "#ff0000"
GREEN = "#008000"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 1500
SHORT_BREAK_MIN = 300
LONG_BREAK_MIN = 1500
CHECKMARKSOUND = "checkmark.wav"
# ---------------------------- GLOBALS ------------------------------- #
REPS = 0
PAUSE = TRUE
BREAK = FALSE
COUNTDOWN_ACTIVE = FALSE #allows only one timer loop to be active 
timer = None
# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    global  COUNTDOWN_ACTIVE, PAUSE, BREAK
    COUNTDOWN_ACTIVE = FALSE
    PAUSE = TRUE
    BREAK = FALSE
    window.after_cancel(timer)
    
    canvas.itemconfig(l_check, text="")
    l_timer.config(text="Timer")
    canvas.itemconfig(timer_text, text="00:00")

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global REPS, COUNTDOWN_ACTIVE, BREAK
    
    #when COUNTDOWN_ACTIVE is false, the timer won't retick and duplicate itself
    if (not COUNTDOWN_ACTIVE):
        REPS += 1
        soundout()
        COUNTDOWN_ACTIVE = TRUE
        if REPS % 8 == 0:
            countdown(LONG_BREAK_MIN)
            BREAK = TRUE
            colorchange("RED","red","Break")
        elif REPS % 2 == 0:
            countdown(SHORT_BREAK_MIN)
            BREAK = TRUE
            colorchange("PINK","pink","Break")
        else:
            countdown(WORK_MIN)
            BREAK = FALSE
            colorchange("GREEN","green","Work")

# ---------------------------- PAUSE MECHANISM ------------------------------- #
def pause_timer():
    global PAUSE, COUNTDOWN_ACTIVE
    if (COUNTDOWN_ACTIVE):
        PAUSE = not PAUSE
        match PAUSE:
            case 0:button_pause.config(text="Resume")
            case 1:button_pause.config(text="Pause")
            
    elif (not COUNTDOWN_ACTIVE):
        start_timer()

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #

def countdown(count):
    global timer, COUNTDOWN_ACTIVE
    count_min = math.floor(count/60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"
    if count_min < 10:
        count_min = f"0{count_min}"
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    
    if count > 0:
        if ((count % 300 == 0) and (not BREAK)):
            soundout()
        change_ticker(count)
        timer = window.after(1000, countdown, count - int(PAUSE))
    else:
        COUNTDOWN_ACTIVE = FALSE
        soundout()
        x = math.floor(REPS / 2)
        if (x > 7):
            newtext = f'✓ {x}'
        else:
            newtext = "✓" * x
        canvas.itemconfig(l_check, text = newtext)
        
        start_timer()

# ---------------------------- SHIFT CHANGE SOUND ALERT MECHANISM ------------------------------- #

def soundout():
    winsound.PlaySound(CHECKMARKSOUND, winsound.SND_FILENAME)
    for x in range(2):
        winsound.PlaySound(CHECKMARKSOUND, winsound.SND_FILENAME)
        winsound.Beep(1000+REPS*200,5)


# ---------------------------- TICKER MECHANISM ------------------------------- #

def change_ticker(count):
    bool_count = (count % 4)
    clocks = ["◵", "◶", "◷", "◴"]
    canvas.itemconfig(l_ticker, text =clocks[bool_count])
  
  # ---------------------------- TEXT & COLOR CHANGE MECHANISM ------------------------------- #

def colorchange(color1, color2, name):
    l_timer.config(text=name,foreground=color1)
    canvas.itemconfig(timer_text, fill = color2)
    canvas.itemconfig(l_ticker, fill = color2)
    canvas.itemconfig(l_check, fill = color2)

# ---------------------------- UI SETUP ------------------------------- #



window = Tk()
window.title("Pomodoro")
window.iconbitmap("temptation.ico")
window.config(padx=10, pady=10, bg=YELLOW)

canvas = Canvas(width=150, height=100,bg=YELLOW,highlightthickness=0)
timer_text = canvas.create_text(75, 30, text="00:00", fill="green", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1,row=1)

l_ticker = canvas.create_text(75,80, text = "◴", fill = "green",font=(FONT_NAME,20,"bold"))
l_check = canvas.create_text(75,8, text = "", fill = "green",font=(FONT_NAME,15,"bold"))

l_timer = Label()
l_timer.config(text="Timer",font=(FONT_NAME,35,"bold"),bg=YELLOW,foreground=GREEN)
l_timer.grid(column=1,row=0)


button_start = Button(text="Start",highlightthickness=0,command=start_timer)
button_start.grid(column=0,row=2)

button_pause = Button(text="Pause",highlightthickness=0,command=pause_timer)
button_pause.grid(column=1,row=2)

button_reset = Button(text="Reset",highlightthickness=0,command=reset_timer)
button_reset.grid(column=2,row=2)

window.mainloop()