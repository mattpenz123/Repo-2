import tkinter as t
from tkinter.ttk import Combobox

r = {"Euro":1, "Yen":160, "SEK":11.2, "USD":1.08, "GBP":0.86}

lang = "de"
txt = {
    "de": {"title":"Währungsrechner", "btn":"Umrechnen", "switch":"Sprache wechseln", "err":"Ungültige Eingabe"},
    "en": {"title":"Currency Converter", "btn":"Convert", "switch":"Switch language", "err":"Invalid input"}
}

def c():
    try:
        a = float(e.get())
        l.config(text=f"{a/r[f.get()]*r[to.get()]:.2f} {to.get()}")
    except:
        l.config(text=txt[lang]["err"])

def switch_lang():
    global lang
    lang = "en" if lang == "de" else "de"
    w.title(txt[lang]["title"])
    b.config(text=txt[lang]["btn"])
    s.config(text=txt[lang]["switch"])

w = t.Tk()
w.geometry("270x230")

e = t.Entry(w); e.pack(pady=5)
f = Combobox(w, values=list(r), state="readonly"); f.set("Euro"); f.pack()
to = Combobox(w, values=list(r), state="readonly"); to.set("Yen"); to.pack()

b = t.Button(w, command=c); b.pack(pady=5)
s = t.Button(w, command=switch_lang); s.pack(pady=5)
l = t.Label(w); l.pack()

switch_lang()
w.mainloop()
