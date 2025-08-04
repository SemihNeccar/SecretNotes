import tkinter
from tkinter import *
from tkinter import messagebox
import base64

def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)

#save notes
def save_and_encrypt_text():
    title = title_entry.get()
    message = input_text.get("1.0", END)
    master_secret = master_entry.get()

    if len(title) == 0 or len(message) == 0 or len(master_secret) == 0:
        messagebox.showinfo(title = "Error!",message="Please enter all information!")
    else:
        message_encrypted = encode(master_secret,message)

        try:
            with open("mysecret.txt","a") as data_file:
                data_file.write(f"\n{title}\n{message_encrypted}")
        except FileNotFoundError:
            with open ("mysecret.txt","w") as data_file:
                data_file.write(f"\n{title}\n{message_encrypted}")
        finally:
            title_entry.delete(0, END)
            master_entry.delete(0, END)
            input_text.delete("1.0", END)

def decrypt_notes():
    message_encrypted = input_text.get("1.0", END)
    master_secret = master_entry.get()

    if len(message_encrypted) == 0 or len(master_secret) == 0:
        messagebox.showinfo(title="Error!",message="Please enter all information!")
    else:
        try:
            decrypted_message = decode(master_secret,message_encrypted)
            input_text.delete("1.0",END)
            input_text.insert("1.0",decrypted_message)
        except:
            messagebox.showinfo(title="Error!",message="Please Enter encrypted text!")

#window
window = Tk()
window.title("Secret Notes")
window.config(padx=40, pady=40)


#Photo
photo = PhotoImage(file="image.png")
photo_label = Label(image=photo)
photo_label.pack()

#label 1
title_label = tkinter.Label(text="Enter your title", font=('times new roman', 12, "bold"))
title_label.pack()

#entry 1
title_entry = tkinter.Entry(width=30)
title_entry.pack()

#label 2
title_secret = tkinter.Label(text="Enter your secret", font=('times new roman', 12, "bold"))
title_secret.pack()

# text
input_text = tkinter.Text(width=30,height=15)
input_text.pack()

#label 3
title_master = tkinter.Label(text="Enter master key", font=('times new roman', 12, "bold"))
title_master.pack()

#entry 2
master_entry = tkinter.Entry(width=40)
master_entry.pack()

space_1 = tkinter.Frame(window,height=10)
space_1.pack()

#button 1
encrypt_button = tkinter.Button(text="Save & Encrypt",command=save_and_encrypt_text)
encrypt_button.config(padx=10, pady=0)
encrypt_button.pack()

space_2 = tkinter.Frame(window,height=10)
space_2.pack()

#button 2
decrypt_button = tkinter.Button(text="Decrypt",command=decrypt_notes)
decrypt_button.config(padx=10,pady=0)
decrypt_button.pack()


window.mainloop()
