import tkinter as tk  #pozivamo tkinter biblioteku
import re #treba nam regex za proveru email formata

window = tk.Tk()  #pravimo novi prozor (formu)
window.geometry("1000x500")  #definisemo sirinu i visinu prozora u pikselima(px)
window.title("moj program")   #dajemo naslov prozoru
tk.Label(window, text="Hello World!",
         font=("Arial",14),
         fg="darkred",bg="lightblue").pack()  #upisujemo tekst u prozor, sa velicinom,tipom fonta,bojom
                                                            #i podvucenom bojom iza teksta(kao marker)
window.configure(bg="black")  #pozadina prozora je crna
#window.configure(bg="white")  #pozadina prozora je bela

dark_mode=True #za promenu crne i bele pozadine preko dugmeta
def click():
    global dark_mode
    if dark_mode:
        dark_mode = False
        window.configure(background="white")
    else:
        dark_mode = True
        window.configure(bg="black")

def on_click():  #pravimo "call back" funkciju za dugme(Button)
    #print("Hello")
    #print(password_entry.get())
#ovde vrsimo proveru ispravnog formata unetog emaila:
    pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if re.match(pattern,email_entry.get()) is None:
        print("Email not in right format")
    if email_entry.get() == "admin@admin.com" and password_entry.get() == "123456":
        print("Welcome")
    else:
        print("Wrong email or password")
# ako zelimo da ispisemo neki tekst u prozoru preko klika na dugme, onda umesto print("hello") pisemo:
    tk.Label(window, text="You clicked",font=("Arial",14),
         fg="darkred",bg="lightblue").pack()

tk.Button(window, text="Sign up", font=("Arial",12), #pravimo dugme(Button,taster)
          bg="darkblue", fg="white", command=on_click).pack(pady=10) #vezemo dugme za metodu "on_click"
                                                                     #pravimo mesto (space) oko dugmeta u px
#unesimo Email entry polje:
email_entry=tk.Entry(window,width=100)
email_entry.pack()
#unosimo Entry tj. polje u window u koje mozemo uneti neki tekst:
password_entry=tk.Entry(window,width=100)
password_entry.pack()
#kreiramo dugme za DarkMode:
tk.Button(window,text="Dark Mode",
          font=("Arial",14), bg="orange", fg="darkgreen", command=click).pack(pady=10)
window.mainloop()
