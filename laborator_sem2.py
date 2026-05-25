# AUTOCOMPLETE + CORECTOR ORTOGRAFIC

import tkinter as tk
from tkinter import ttk
from difflib import get_close_matches

# BAZA DE CUVINTE
words = [
    "python", "program", "programare", "proiect",
    "proces", "procesor", "profesor", "problema",
    "algoritm", "aplicatie", "artificial",
    "banana", "calculator", "corector",
    "completare", "computer", "informatie",
    "internet", "inteligenta", "sistem",
    "student", "stiinta", "tehnologie",
    "tema", "universitate", "vector",
    "variabila", "functie", "fisier",
    "date", "dezvoltare", "debug",
    "cod", "compilator", "memorie"
]

# FUNCTIE AUTOCOMPLETE
def autocomplete(prefix):
    prefix = prefix.lower()

    suggestions = []

    for word in words:
        if word.startswith(prefix):
            suggestions.append(word)

    return suggestions[:10]


# FUNCTIE CORECTOR ORTOGRAFIC
def spell_check(word):
    matches = get_close_matches(word, words, n=5, cutoff=0.5)
    return matches


# EVENIMENT LA SCRIERE

def on_key_release(event):

    text = entry.get().lower()

    suggestion_box.delete(0, tk.END)

    if text == "":
        return

    auto_results = autocomplete(text)

    if auto_results:
        suggestion_box.insert(tk.END, "=== AUTOCOMPLETE ===")

        for item in auto_results:
            suggestion_box.insert(tk.END, item)

    correction_results = spell_check(text)

    if correction_results:
        suggestion_box.insert(tk.END, "")
        suggestion_box.insert(tk.END, "=== CORECTOR ===")

        for item in correction_results:
            suggestion_box.insert(tk.END, item)


# SELECTARE DIN LISTA

def select_suggestion(event):

    selection = suggestion_box.curselection()

    if selection:

        value = suggestion_box.get(selection([0]))

        if "===" not in value and value != "":
            entry.delete(0, tk.END)
            entry.insert(0, value)


# INTERFATA GRAFICA

root = tk.Tk()

root.title("Autocomplete + Corector Ortografic")
root.geometry("600x450")
root.configure(bg="#f0f0f0")

# TITLU
title_label = tk.Label(
    root,
    text="Motor de Autocomplete și Corector",
    font=("Arial", 18, "bold"),
    bg="#f0f0f0"
)

title_label.pack(pady=15)

# INSTRUCTIUNI
info_label = tk.Label(
    root,
    text="Scrie un cuvânt:",
    font=("Arial", 12),
    bg="#f0f0f0"
)

info_label.pack()

# INPUT
entry = ttk.Entry(root, font=("Arial", 16), width=40)
entry.pack(pady=10)

# LISTA SUGESTII
suggestion_box = tk.Listbox(
    root,
    width=50,
    height=15,
    font=("Arial", 12)
)

suggestion_box.pack(pady=10)

# EVENIMENTE
entry.bind("<KeyRelease>", on_key_release)
suggestion_box.bind("<<ListboxSelect>>", select_suggestion)

# FOOTER
footer = tk.Label(
    root,
    text="Proiect Python - Algoritmi și Structuri de Date",
    font=("Arial", 10),
    bg="#f0f0f0"
)

footer.pack(side="bottom", pady=10)

# START
root.mainloop()