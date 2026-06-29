import tkinter

def btnBeenden_click():
   frmMain.destroy()
def btnBerechnenen():
   zahl1 = float(txtZahl1.get())
   zahl2 = float(txtZahl2.get())
   ergebnis = 0
   if auswahl.get() == "plus":
       ergebnis = zahl1 + zahl2
   if auswahl.get() == "minus":
       ergebnis = zahl1 - zahl2
   if auswahl.get() == "mal":
       ergebnis = zahl1 * zahl2
   if auswahl.get() == "geteilt":
       ergebnis = zahl1 / zahl2
   txtErgebnis.delete(0, "end")
   txtErgebnis.insert(0, ergebnis)



###########################
#         GUI             #
###########################



# Erzeugen des Hauptfensters
frmMain = tkinter.Tk()
frmMain.title("Taschenrechner")
frmMain.geometry("500x300")



#Buttons
btnBeenden = tkinter.Button(frmMain, text="Beenden", command = btnBeenden_click)
btnBeenden["height"] = 2
btnBeenden["width"] = 10
btnBeenden.place(x=350, y=200)
btnBerechnen = tkinter.Button(frmMain, text="Berechnen", command = btnBerechnenen)
btnBerechnen["height"] = 2
btnBerechnen["width"] = 10
btnBerechnen.place(x=150, y=200)



#Labels
lblZahl1 = tkinter.Label(frmMain, text="Zahl1")
lblZahl1["height"] = 2
lblZahl1["width"] = 10
lblZahl1.place(x=50, y=50)
lblZahl2 = tkinter.Label(frmMain, text="Zahl2")
lblZahl2["height"] = 2
lblZahl2["width"] = 10
lblZahl2.place(x=50, y=90)
lblErgebnis = tkinter.Label(frmMain, text="Ergebnis")
lblErgebnis["height"] = 2
lblErgebnis["width"] = 10
lblErgebnis.place(x=50, y=130)



#Eingabefelder
txtZahl1 = tkinter.Entry(frmMain)
txtZahl1.place(x=150, y=60)
txtZahl2 = tkinter.Entry(frmMain)
txtZahl2.place(x=150, y=100)
txtErgebnis = tkinter.Entry(frmMain)
txtErgebnis.place(x=150, y=140)



#Radiobuttons
auswahl = tkinter.StringVar()
auswahl.set("Plus")# umbennen
rbPlus = tkinter.Radiobutton(frmMain, text="+", variable=auswahl, value="plus")
rbPlus.place(x=350, y=60)
rbMinus = tkinter.Radiobutton(frmMain, text="-", variable=auswahl, value="minus")
rbMinus.place(x=350, y=80)
rbMal = tkinter.Radiobutton(frmMain, text="*", variable=auswahl, value="mal")
rbMal.place(x=350, y=100)
rbGeteilt = tkinter.Radiobutton(frmMain, text="/", variable=auswahl, value="geteilt")
rbGeteilt.place(x=350, y=120)



#Endlosschleife
frmMain.mainloop()