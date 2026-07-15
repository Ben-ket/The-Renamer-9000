import customtkinter as ctk
import os
from natsort import natsorted
import sys

def error_handle(e):
   errorText.configure(text=f"Error Occured : {e}", text_color= "red", wraplength=400,font=("ariel", 10))
   errorText.place(x=8, y=170)



def resource_path(relative_path):
    """ Get the absolute path to the resource, works for dev and PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


def rename_main():
    folder = folderEnter.get()
    name = nameEnter.get()
    dsc_string = dscEnter.get()
    dsc = dsc_string.split(",")
    if dsc_string == "":
       dsc.clear()
    try:
       NUM0 = int(numEnteri.get())
    except(ValueError): NUM0 = 1
    try:
       NUM1 = int(numEnterj.get())
    except(ValueError): NUM1 = 1


    try:
      for i,filename in enumerate(natsorted(list(set(os.listdir(folder)) - {'desktop.ini'}),)):
          Num = i + NUM0
          Num1 = i + NUM1
          num = "00000"
          del0 = len(str(Num))
          num0 = num[:-del0]
          i1 = num0 + str(Num1)
          i0 = Num
          
          name0 = name.replace("*i*", str(i0))
          name1 = name0.replace("*j*", str(i1))



          ext = os.path.splitext(filename)[-1].lower()
          if len(dsc) >= 1 and len(dsc) >= i+1:
            dst = f"{name1} ({dsc[i]}){ext}"
          else: dst = f"{name1}{ext}"         
          
          src = f"{folder}/{filename}"
          dst = f"{folder}/{dst}"

          os.rename(src, dst)
      errorText.configure(text="Files Renamed Succesfully!", text_color= "green",font=("ariel", 20))
      errorText.place(x=90, y=170)
          
    except Exception as error : error_handle(error)
    
ctk.set_appearance_mode("dark")  # Modes: system (default), light, dark
ctk.set_default_color_theme("blue")  # Themes: blue (default), dark-blue, green

root = ctk.CTk()

root.title("The Renamer 9000")
root.geometry('400x300')
root.resizable(False,False)
root.iconbitmap(resource_path("icon.ico"))

Run_Btn = ctk.CTkButton(root,
    text="Run",
    command=rename_main,
    height=50,
    width=10,
    corner_radius=360,
    fg_color="transparent",
    hover_color="black",
    border_width=4,
    border_color="#141766"
    )
Run_Btn.place(x=169, y=245)

Run_Btn_text = ctk.CTkLabel(root, text="Rename and Sort The Folder Specified", fg_color="transparent")
Run_Btn_text.place(x=106, y=216)

folderEnter = ctk.CTkEntry(root, placeholder_text="Enter Directory to be Renamed", width=190)
folderEnter.place(x=80, y=10)
folderEnter_text = ctk.CTkLabel(root, text="Folder Path :", fg_color="transparent")
folderEnter_text.place(x=10, y=10)

nameEnter = ctk.CTkEntry(root, placeholder_text="Name of Renamed Files", width=190)
nameEnter.place(x=100, y=40)
nameEnter_text = ctk.CTkLabel(root, text="Name of files :", fg_color="transparent")
nameEnter_text.place(x=10, y=40)

numEnteri = ctk.CTkEntry(root, placeholder_text="Number to start with for *i*", width=200)
numEnteri.place(x=100, y=70)
numEnterj = ctk.CTkEntry(root, placeholder_text="Number to start with for *j*", width=200)
numEnterj.place(x=100, y=100)

numEnteri_text = ctk.CTkLabel(root, text="Starting No. *i*:", fg_color="transparent")
numEnteri_text.place(x=10, y=70)
numEnterj_text = ctk.CTkLabel(root, text="Starting No. *j*:", fg_color="transparent")
numEnterj_text.place(x=10, y=100)

dscEnter = ctk.CTkEntry(root, placeholder_text="Description for each File", width=400)
dscEnter.place(x=0, y=130)

guide_text = ctk.CTkLabel(root, text="*j* = 00000\n *i* = normal", fg_color="transparent", text_color="orange")
guide_text.place(x=300, y=10)

errorText = ctk.CTkLabel(root,font=("ariel", 10))


root.mainloop()
