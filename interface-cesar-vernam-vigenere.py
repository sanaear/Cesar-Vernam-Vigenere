import tkinter as tk
from tkinter import ttk

# ---------- CESAR ----------
def chiffrer_chaine_cesar(chaine, clef):
    resultat = ""
    for car in chaine:
        code = ((ord(car) - 65 + int(clef)) % 26) + 65
        resultat += chr(code)
    return resultat


def dechiffrer_chaine_cesar(chaine, clef):
    resultat = ""
    for car in chaine:
        code = ((ord(car) - 65 - int(clef)) % 26) + 65
        resultat += chr(code)
    return resultat


# ---------- VERNAM ----------
def vernam_chiffrement(texte, cle):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    resultat = ""

    for i in range(len(texte)):
        index_texte = alphabet.index(texte[i])
        index_cle = alphabet.index(cle[i])
        resultat += alphabet[(index_texte + index_cle) % 26]

    return resultat


def vernam_dechiffrement(texte, cle):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    resultat = ""

    for i in range(len(texte)):
        index_texte = alphabet.index(texte[i])
        index_cle = alphabet.index(cle[i])
        resultat += alphabet[(index_texte - index_cle) % 26]

    return resultat

# ---------- Vigenère ----------

def vigenere_chiffrement(texte, cle):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    resultat = ""

    for i in range(len(texte)):
        t = alphabet.index(texte[i])
        k = alphabet.index(cle[i % len(cle)])
        resultat += alphabet[(t + k) % 26]

    return resultat


def vigenere_dechiffrement(texte, cle):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    resultat = ""

    for i in range(len(texte)):
        t = alphabet.index(texte[i])
        k = alphabet.index(cle[i % len(cle)])
        resultat += alphabet[(t - k) % 26]

    return resultat

# ---------- EXECUTION ----------
def executer():

    algo = algo_var.get()
    operation = op_var.get()
    texte = texte_entry.get().upper()
    cle = cle_entry.get().upper()

    try:

        if algo == "Cesar":

            if operation == "Chiffrer":
                res = chiffrer_chaine_cesar(texte, cle)
            else:
                res = dechiffrer_chaine_cesar(texte, cle)


        elif algo == "Vernam":

            if len(cle) != len(texte):
                result_label.config(text="Erreur : clé = longueur texte")
                return

            if operation == "Chiffrer":
                res = vernam_chiffrement(texte, cle)
            else:
                res = vernam_dechiffrement(texte, cle)


        elif algo == "Vigenere":

            if operation == "Chiffrer":
                res = vigenere_chiffrement(texte, cle)
            else:
                res = vigenere_dechiffrement(texte, cle)


        result_label.config(text="Résultat : " + res)

    except:
        result_label.config(text="Erreur dans les données")


# ---------- INTERFACE ----------
fenetre = tk.Tk()
fenetre.title("Chiffrement César / Vernam / Vigenère")
fenetre.geometry("400x300")

# Choix algorithme
tk.Label(fenetre, text="Algorithme").pack()
algo_var = ttk.Combobox(fenetre, values=["Cesar", "Vernam", "Vigenere"])
algo_var.current(0)
algo_var.pack()

# Choix opération
tk.Label(fenetre, text="Operation").pack()
op_var = ttk.Combobox(fenetre, values=["Chiffrer", "Dechiffrer"])
op_var.current(0)
op_var.pack()

# Texte
tk.Label(fenetre, text="Texte").pack()
texte_entry = tk.Entry(fenetre, width=30)
texte_entry.pack()

# Cle
tk.Label(fenetre, text="Cle").pack()
cle_entry = tk.Entry(fenetre, width=30)
cle_entry.pack()

# Bouton
tk.Button(fenetre, text="Executer", command=executer).pack(pady=10)

# Resultat
result_label = tk.Label(fenetre, text="Résultat : ")
result_label.pack()

fenetre.mainloop()