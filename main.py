from tkinter import *
from tkinter import messagebox
from cryptography.fernet import Fernet
import base64
import hashlib


def generate_key_from_password(password):
    """Master key'den şifreleme anahtarı üret"""
    password_bytes = password.encode()
    hash_obj = hashlib.sha256(password_bytes)
    key = base64.urlsafe_b64encode(hash_obj.digest())
    return key


def save_and_encrypt():
    """Notu şifrele ve kaydet"""
    title = title_entry.get()
    message = secret_text.get("1.0", END).strip()
    master_key = master_key_entry.get()

    # Boş alan kontrolü
    if len(title) == 0 or len(message) == 0 or len(master_key) == 0:
        messagebox.showwarning("Uyarı", "Lütfen tüm alanları doldurun!")
        return

    try:
        # Master key'den şifreleme anahtarı oluştur
        key = generate_key_from_password(master_key)
        cipher = Fernet(key)

        # Mesajı şifrele
        encrypted_message = cipher.encrypt(message.encode())

        # Dosyaya kaydet
        filename = f"{title}.txt"
        with open(filename, 'w') as file:
            file.write(encrypted_message.decode())

        messagebox.showinfo("Başarılı", f"Not başarıyla şifrelendi ve '{filename}' olarak kaydedildi!")

        # Alanları temizle
        title_entry.delete(0, END)
        secret_text.delete("1.0", END)
        master_key_entry.delete(0, END)

    except Exception as e:
        messagebox.showerror("Hata", f"Bir hata oluştu: {str(e)}")


def decrypt_note():
    """Notu çöz ve göster"""
    title = title_entry.get()
    encrypted_message = secret_text.get("1.0", END).strip()
    master_key = master_key_entry.get()

    # Boş alan kontrolü
    if len(encrypted_message) == 0 or len(master_key) == 0:
        messagebox.showwarning("Uyarı", "Lütfen şifreli mesajı ve master key'i girin!")
        return

    try:
        # Master key'den şifreleme anahtarı oluştur
        key = generate_key_from_password(master_key)
        cipher = Fernet(key)

        # Mesajı çöz
        decrypted_message = cipher.decrypt(encrypted_message.encode())

        # Çözülen mesajı göster
        secret_text.delete("1.0", END)
        secret_text.insert("1.0", decrypted_message.decode())

        messagebox.showinfo("Başarılı", "Not başarıyla çözüldü!")

    except Exception as e:
        messagebox.showerror("Hata", "Yanlış master key veya bozuk şifreli mesaj!")


# Ana pencere
window = Tk()
window.title("Secret Notes")
window.config(padx=50, pady=50, bg="#2C3E50")
window.minsize(width=500, height=600)

# Logo/Başlık
title_label = Label(
    text="🔒 TOP SECRET 🔒",
    font=("Arial", 20, "bold"),
    bg="#2C3E50",
    fg="white"
)
title_label.pack(pady=20)

# Title Label ve Entry
title_label_text = Label(
    text="Enter your title",
    font=("Arial", 12),
    bg="#2C3E50",
    fg="white"
)
title_label_text.pack(pady=5)

title_entry = Entry(width=40, font=("Arial", 12))
title_entry.pack(pady=5)
title_entry.focus()

# Secret Label ve Text
secret_label = Label(
    text="Enter your secret",
    font=("Arial", 12),
    bg="#2C3E50",
    fg="white"
)
secret_label.pack(pady=5)

secret_text = Text(width=40, height=15, font=("Arial", 10))
secret_text.pack(pady=5)

# Master Key Label ve Entry
master_key_label = Label(
    text="Enter master key",
    font=("Arial", 12),
    bg="#2C3E50",
    fg="white"
)
master_key_label.pack(pady=5)

master_key_entry = Entry(width=40, font=("Arial", 12), show="*")
master_key_entry.pack(pady=5)

# Butonlar
button_frame = Frame(window, bg="#2C3E50")
button_frame.pack(pady=20)

save_button = Button(
    button_frame,
    text="Save & Encrypt",
    font=("Arial", 12, "bold"),
    bg="#27AE60",
    fg="white",
    padx=20,
    pady=10,
    command=save_and_encrypt
)
save_button.grid(row=0, column=0, padx=10)

decrypt_button = Button(
    button_frame,
    text="Decrypt",
    font=("Arial", 12, "bold"),
    bg="#E74C3C",
    fg="white",
    padx=20,
    pady=10,
    command=decrypt_note
)
decrypt_button.grid(row=0, column=1, padx=10)

window.mainloop()