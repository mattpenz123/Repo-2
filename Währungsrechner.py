import tkinter as t
from tkinter.ttk import Combobox

r = {"Euro":1, "Yen":160, "Schwedische Kronen":11.2, "USD":1.08}

def c():
    try:
        a = float(e.get())
        l.config(text=f"{a/r[f.get()]*r[to.get()]:.2f} {to.get()}")
    except:
        l.config(text="Fehler")

w = t.Tk(); w.title("Währungsrechner"); w.geometry("250x200")

e = t.Entry(w); e.pack()
f = Combobox(w, values=list(r), state="readonly"); f.set("Euro"); f.pack()
to = Combobox(w, values=list(r), state="readonly"); to.set("Yen"); to.pack()
t.Button(w, text="Umrechnen", command=c).pack()
l = t.Label(w); l.pack()

w.mainloop()