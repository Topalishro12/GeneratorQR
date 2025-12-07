import qrcode
import random
import string
from tkinter import ttk,Tk,messagebox


# основная функция
def qr_code():
    text = entry.get().strip()
    if text:
        length_filename = 10 # длина названия
        characters = string.ascii_letters + string.digits # буквы a-z, A-Z и цифры 0-9
        filename = "images/"+"".join(random.choice(characters) for i in range(length_filename)) + ".png" # значения для сохрнения (название файла и куда)
        label2.config(text=f"Имя файла: {filename}") # обновление текста в label2
        img = qrcode.make(entry.get())
        type(img)  # qrcode.image.pil.PilImage
        img.save(filename) # сохраняет беря значения из filename
        messagebox.showinfo("Успех","QR код сохранен в папке images.\n\nТакже убедитесь на правильность ссылки,иначе qr код будет просто пустышкой!")

    else:
        messagebox.showwarning("Предупреждение", "Поле ввода пустое!")



# настройки
root = Tk()
root["bg"] = "#16FFD4"
root.title("GeneratorQR")
root.geometry("1650x550")
# информация
label1 = ttk.Label(root,text="Генератор QR-CODE", width=200,font=("Arial","24","bold"),anchor="center")
label1.pack(padx=6,pady=6,anchor="s")
label = ttk.Label(root,text = "Вставьте ссылку")
label.pack(pady=11)
label2 = ttk.Label(root,text="Имя файла:")
label2.pack()
# поле ввода
entry = ttk.Entry(root, width =40, font=("Arial", 12))
entry.pack()
# кнопка сгенерировать
generate_btn = ttk.Button(root, text="Сгенерировать",command=qr_code)
generate_btn.pack(pady=10)
root.mainloop()















    