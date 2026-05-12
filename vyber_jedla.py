import tkinter as tk

win = tk.Tk()
win.title("Vyber jedla")
canvas = tk.Canvas(win, width=400, height=400, bg="beige")
canvas.pack()

with open("vyber_jedla.txt", "x") as f:
    f.write("")

canvas.create_rectangle(0, 100, 100, 200, fill="green", outline="black")
canvas.create_rectangle(100, 100, 200, 200, fill="red", outline="black")
canvas.create_rectangle(200, 100, 300, 200, fill="blue", outline="black")
canvas.create_rectangle(300, 100, 400, 200, fill="orange", outline="black")

canvas.create_text(200,50,text="Vyber jedla", fill="red", font="Times 30")

def kliknutie(event):
    kod = entry_kod.get()
    
    if not kod.strip():
        return

    x, y = event.x, event.y
    
    vyber = ""
    if 100 <= y <= 200:
        if 0 <= x <= 100:
            vyber = "z"  # zelená
        elif 100 < x <= 200:
            vyber = "c"  # červená
        elif 200 < x <= 300:
            vyber = "m"  # modrá
        elif 300 < x <= 400:
            vyber = "o"  # oranžová

    with open("vyber_jedla.txt", "a", encoding="utf-8") as f:
        f.write(f"{kod} {vyber}\n")

label_kod = tk.Label(win, text="kód študenta:")
label_kod.pack()

entry_kod = tk.Entry(win)
entry_kod.pack()

canvas.bind("<Button-1>", kliknutie)

win.mainloop()