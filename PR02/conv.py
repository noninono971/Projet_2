import customtkinter as ctk
from PIL import Image
import string
from datetime import datetime
import cx_Freeze


window = ctk.CTk()
window.geometry('1000x720')
window.minsize(1000, 720)
window.maxsize(1000, 720)
window.config(background= '#000010')



entry = ''
conversion = ''
historique_conv = 'Votre historique de conversion: '

Label_entry = ctk.CTkLabel(master=window, fg_color='#171740',text_color='#ffffff', text=entry, height=80, width=310, corner_radius=17, bg_color='#000010',font=('Arial', -30))
Label_entry.pack()
Label_entry.place(x=110, y=40)

Label_exit = ctk.CTkLabel(master=window, fg_color='#171740',text_color='#ffffff', text=conversion, height=80, width=310, corner_radius=17, bg_color='#000010',font=('Arial', -30))
Label_exit.pack()
Label_exit.place(x=580, y=40)

def one():
    global entry
    entry +='1'
    Label_entry.configure(text=entry, font=('arial', -30))

def two():
    global entry
    entry +='2'
    Label_entry.configure(text=entry, font=('arial', -30))

def three():
    global entry
    entry +='3'
    Label_entry.configure(text=entry, font=('arial', -30))

def four():
    global entry
    entry +='4'
    Label_entry.configure(text=entry, font=('arial', -30))

def five():
    global entry
    entry +='5'
    Label_entry.configure(text=entry, font=('arial', -30))

def six():
    global entry
    entry +='6'
    Label_entry.configure(text=entry, font=('arial', -30))

def seven():
    global entry
    entry +='7'
    Label_entry.configure(text=entry, font=('arial', -30))

def eight():
    global entry
    entry +='8'
    Label_entry.configure(text=entry, font=('arial', -30))

def nine():
    global entry
    entry +='9'
    Label_entry.configure(text=entry, font=('arial', -30))

def zero():
    global entry
    entry +='0'
    Label_entry.configure(text=entry, font=('arial', -30))

def suppr():
    global entry
    entry = entry[:-1]
    Label_entry.configure(text=entry, font=('arial', -30))

def none():
    global entry
    entry += ""
    Label_entry.configure(text='charactère incompatible avec la base sélectionné', font=('arial', -12))

bouton1 = ctk.CTkButton(master=window,
                         height=70,
                         width=70, 
                         text='1', 
                         fg_color='#171740', 
                         hover_color='#121236',
                         corner_radius=17,                         
                         bg_color='#000010',
                         font=('Arial', -30),
                         command=one)

bouton1.pack()
bouton1.place(x=110,y=250)

bouton2 = ctk.CTkButton(master=window,
                         height=70,
                         width=70, 
                         text='2', 
                         fg_color='#171740', 
                         hover_color='#121236',
                         corner_radius=17,                         
                         bg_color='#000010',
                         font=('Arial', -30),
                         command=two)

bouton2.pack()
bouton2.place(x=230,y=250)

bouton3 = ctk.CTkButton(master=window,
                         height=70,
                         width=70, 
                         text='3', 
                         fg_color='#171740', 
                         hover_color='#121236',
                         corner_radius=17,                         
                         bg_color='#000010',
                         font=('Arial', -30),
                         command=three)

bouton3.pack()
bouton3.place(x=350,y=250)

bouton4 = ctk.CTkButton(master=window,
                         height=70,
                         width=70, 
                         text='4', 
                         fg_color='#171740', 
                         hover_color='#121236',
                         corner_radius=17,                         
                         bg_color='#000010',
                         font=('Arial', -30),
                         command=four)

bouton4.pack()
bouton4.place(x=110,y=370)

bouton5 = ctk.CTkButton(master=window,
                         height=70,
                         width=70, 
                         text='5', 
                         fg_color='#171740', 
                         hover_color='#121236',
                         corner_radius=17,                         
                         bg_color='#000010',
                         font=('Arial', -30),
                         command=five)

bouton5.pack()
bouton5.place(x=230,y=370)

bouton6 = ctk.CTkButton(master=window,
                         height=70,
                         width=70, 
                         text='6', 
                         fg_color='#171740', 
                         hover_color='#121236',
                         corner_radius=17,                         
                         bg_color='#000010',
                         font=('Arial', -30),
                         command=six)

bouton6.pack()
bouton6.place(x=350,y=370)

bouton7 = ctk.CTkButton(master=window,
                         height=70,
                         width=70, 
                         text='7', 
                         fg_color='#171740', 
                         hover_color='#121236',
                         corner_radius=17,                         
                         bg_color='#000010',
                         font=('Arial', -30),
                         command=seven)

bouton7.pack()
bouton7.place(x=110,y=490)

bouton8 = ctk.CTkButton(master=window,
                         height=70,
                         width=70, 
                         text='8', 
                         fg_color='#171740', 
                         hover_color='#121236',
                         corner_radius=17,                         
                         bg_color='#000010',
                         font=('Arial', -30),
                         command=eight)

bouton8.pack()
bouton8.place(x=230,y=490)

bouton9 = ctk.CTkButton(master=window,
                         height=70,
                         width=70, 
                         text='9', 
                         fg_color='#171740', 
                         hover_color='#121236',
                         corner_radius=17,                         
                         bg_color='#000010',
                         font=('Arial', -30),
                         command=nine)

bouton9.pack()
bouton9.place(x=350,y=490)

bouton0 = ctk.CTkButton(master=window,
                         height=70,
                         width=70, 
                         text='0', 
                         fg_color='#171740', 
                         hover_color='#121236',
                         corner_radius=17,                         
                         bg_color='#000010',
                         font=('Arial', -30),
                         command=zero)

bouton0.pack()
bouton0.place(x=230,y=610)

boutonsuppr = ctk.CTkButton(master=window,
                         height=70,
                         width=70, 
                         text=	'←', 
                         fg_color='#171740', 
                         hover_color='#121236',
                         corner_radius=17,                         
                         bg_color='#000010',
                         font=('Arial', -30),
                         command=suppr,)

boutonsuppr.pack()
boutonsuppr.place(x=350,y=610)
    
def callback(choix):
    global entry
    entry += choix
    Label_entry.configure(text=entry)

var = ctk.StringVar(value='#Hex')
optionmenu = ctk.CTkOptionMenu(master=window,
                            values=[i for i in string.ascii_uppercase[:6]],
                            height=70,
                            corner_radius=17,
                            fg_color='#171740', 
                            bg_color='#000010',
                            button_color='#2f2f82',
                            button_hover_color='#222261',
                            font=('Arial', -20),
                            variable=var,
                            command=callback)

optionmenu.pack()
optionmenu.place(x=320, y=150)

option_arrivee_var = ctk.StringVar(value="base d'arrivée")
optionmenu_base_arrivee = ctk.CTkOptionMenu(master=window,
                            values=['Décimale', 'Binaire', 'Hexadécimale'],
                            state='disabled',
                            height=70,
                            width=220,
                            
                            corner_radius=17,
                            fg_color='#171740', 
                            bg_color='#000010',
                            button_color='#2f2f82',
                            button_hover_color='#222261',
                            font=('Arial', -20),
                            variable=option_arrivee_var)   

optionmenu_base_arrivee.pack()
optionmenu_base_arrivee.place(x = 630, y = 150)

def cancel(choix):
    global entry
    entry = ''
    if choix == 'Décimale':
        optionmenu.configure(state='disabled')
        bouton2.configure(command=two)
        bouton3.configure(command=three)
        bouton4.configure(command=four)
        bouton5.configure(command=five)
        bouton6.configure(command=six)
        bouton7.configure(command=seven)
        bouton8.configure(command=eight)
        bouton9.configure(command=nine)
        optionmenu_base_arrivee.configure(values=['Binaire', 'Hexadécimale'], state='normal')
    if choix == 'Hexadécimale':
        optionmenu.configure(state='normal')
        bouton2.configure(command=two)
        bouton3.configure(command=three)
        bouton4.configure(command=four)
        bouton5.configure(command=five)
        bouton6.configure(command=six)
        bouton7.configure(command=seven)
        bouton8.configure(command=eight)
        bouton9.configure(command=nine)
        optionmenu_base_arrivee.configure(values=['Décimale', 'Binaire'], state='normal')
    if choix == 'Binaire':
        optionmenu.configure(state='disabled')
        bouton2.configure(command=none)
        bouton3.configure(command=none)
        bouton4.configure(command=none)
        bouton5.configure(command=none)
        bouton6.configure(command=none)
        bouton7.configure(command=none)
        bouton8.configure(command=none)
        bouton9.configure(command=none)
        optionmenu_base_arrivee.configure(values=["Décimale", "Hexadécimale"], state='normal')
    if choix == optionmenu_base_arrivee.get():
        optionmenu_base_arrivee.set("")
    Label_entry.configure(text=entry)

varbase = ctk.StringVar(value='Base de départ')
optionmenu_base_depart = ctk.CTkOptionMenu(master=window,
                            values=['Décimale', 'Binaire', 'Hexadécimale'],
                            
                            height=70,
                            width=220,
                            
                            corner_radius=17,
                            fg_color='#171740', 
                            bg_color='#000010',
                            button_color='#2f2f82',
                            button_hover_color='#222261',
                            font=('Arial', -20),
                            variable=varbase,
                            command=cancel
                            )

optionmenu_base_depart.pack()
optionmenu_base_depart.place(x=70, y=150)

def DecimaltoBinaire(a) :
    bin_a = str(a%2)
    a = a//2
    while a != 0 :
        bin_a = str(a%2) + bin_a
        a = a//2
    bin_a = '0b' + bin_a
    return bin_a

hex_list = ["0","1","2","3","4","5","6","7","8","9","A","B","C","D","E","F"]

def DecimaltoHexadécimal(b) :
    hex_b = hex_list[b%16]
    b = b//16
    while b!= 0 :
        hex_b = hex_list[b%16] + hex_b
        b = b//16
    hex_b = '0x' + hex_b
    return hex_b

def BintoDecimal1(c) : 
    bin_c = str(c)
    conv = int(bin_c,2)
    return conv

def HexatoDecimal(d) :
    hex_d = str(d)
    conv = int(hex_d,16)
    return conv

def BintoHexadecimal(e) :
    bin_e = str(e)
    conv1 = int(bin_e,2)
    hex_e = conv1
    hex_e = hex_list[conv1%16]
    conv1 = conv1//16
    while conv1!= 0 :
        hex_e = hex_list[conv1%16] + hex_e
        conv1 = conv1//16
    hex_e = '0x' + hex_e
    return hex_e

def Hexatobinaire(f) :
    hex_f = str(f)
    conv2 = int(hex_f,16)
    bin_f = str(conv2%2)
    conv2= conv2//2
    while conv2 != 0 :
        bin_f = str(conv2%2) + bin_f
        conv2 = conv2//2
    bin_f = '0b' + bin_f
    return bin_f

def convert():
    global conversion
    global entry
    global historique_conv

    now = datetime.now()
    heure_actuelle = now.strftime("%H:%M")

    if entry == '':
        conversion = ":/"
    elif optionmenu_base_depart.get() == 'Décimale' and optionmenu_base_arrivee.get() == 'Binaire':
        conversion = DecimaltoBinaire(int(entry))
        historique_conv += f'\nà {heure_actuelle} -- Décimal: {entry} ➜ binaire: {conversion}'
    elif optionmenu_base_depart.get() == "Décimale" and optionmenu_base_arrivee.get() == "Hexadécimale":
        conversion = DecimaltoHexadécimal(int(entry))
        historique_conv += f'\nà {heure_actuelle} -- Décimal: {entry} ➜ hex: {conversion}'
    elif optionmenu_base_depart.get() == "Décimale" and optionmenu_base_arrivee.get() == "":
        conversion = "impossible"

    elif optionmenu_base_depart.get() == 'Binaire' and optionmenu_base_arrivee.get() == 'Décimale':
        conversion = BintoDecimal1(int(entry))
        historique_conv += f'\nà {heure_actuelle} -- Bin: {entry} ➜ décimal: {conversion}'
    elif optionmenu_base_depart.get() == "Binaire" and optionmenu_base_arrivee.get() == "Hexadécimale":
        conversion = BintoHexadecimal(int(entry))
        historique_conv += f'\nà {heure_actuelle} -- Bin: {entry} ➜ hex: {conversion}'
    elif optionmenu_base_depart.get() == "Binaire" and optionmenu_base_arrivee.get() == "":
        conversion = "impossible"
    
    elif optionmenu_base_depart.get() == 'Hexadécimale' and optionmenu_base_arrivee.get() == 'Décimale':
        conversion = HexatoDecimal(entry)
        historique_conv += f'\nà {heure_actuelle} -- Hex: {entry} ➜ décimal: {conversion}'
    elif optionmenu_base_depart.get() == "Hexadécimale" and optionmenu_base_arrivee.get() == "Binaire":
        conversion = Hexatobinaire(entry)
        historique_conv += f'\nà {heure_actuelle} -- Hex: {entry} ➜ binaire: {conversion}'
    elif optionmenu_base_depart.get() == "Hexadécimale" and optionmenu_base_arrivee.get() == "":
        conversion = "impossible"

    Label_exit.configure(text=conversion)

bouton_conv = ctk.CTkButton(master=window,
                         height=70,
                         width=70, 
                         text='convertir', 
                         fg_color='#171740', 
                         hover_color='#121236',
                         corner_radius=17,                         
                         bg_color='#000010',
                         font=('Arial', -20),
                         command=convert
                        )

bouton_conv.pack()
bouton_conv.place(x = 445, y = 45)

def historique():
    hist = ctk.CTk()
    hist.geometry("600x600")
    hist.minsize(600, 600)
    hist.title('historique de conversion')
    hist.config(background= '#000010')

    label_hist = ctk.CTkLabel(master=hist, fg_color='#000010',text_color='#ffffff', text=historique_conv, corner_radius=17, bg_color='#000010',font=('Arial', -18),justify='left')
    label_hist.pack()
    label_hist.place(y = 15)

    hist.mainloop()

bouton_image = ctk.CTkImage(Image.open("logorech.png"), size=(80, 60))
bouton_historique  = ctk.CTkButton(master=window, text="",
                                    image=bouton_image,
                                    width=40,
                                    height=40,
                                    fg_color='#000010',
                                    bg_color='#000010',
                                    hover_color='#121236',
                                    command=historique)

bouton_historique.pack()
bouton_historique.place(x=0, y= 45)

def info():
    information = ctk.CTk()
    information.geometry('600x600')
    information.minsize(600, 600)
    information.maxsize(600, 600)
    information.title('information sur le projet')
    information.config(background= '#000010')

    label_info = ctk.CTkLabel(master=information,
                                fg_color='#000010',
                                text_color='#cccccc',
                                text='Cette aplication est un convertisseur permettant à l\'utilisateur de convertir un nombre entre les bases 2, 10 et 16 facilement:\npour cela vous n\'avez qu\'à séléctionner votre base d\'arrivée et votre base de départ grâce aux menus déroulants tout en indiquant le nombre à convertir\nDe plus, un autre menu déroulant "#Hex" vous permet d\'ajouter des valeurs hexadécimale au convertisseur.',
                                bg_color='#000010',
                                font=('Arial', -18),
                                width=585,
                                wraplength=550,
                                justify="left" )
    
    label_info.pack()
    label_info.place(y= 20)

    label_credit = ctk.CTkLabel(master=information,
                                fg_color='#000010',
                                text_color='#cccccc',
                                text='Collaborateurs du projet:\nNoah DELACROIX\nKessya FRANCOIS--CHADRU\nAndrea OFFRANC',
                                bg_color='#000010',
                                font=('Arial', -18),
                                justify="left")
    
    label_credit.pack()
    label_credit.place(x=20,y= 200)

    information.mainloop()

image_info = ctk.CTkImage(Image.open("info.png"), size=(60, 60))
bouton_info  = ctk.CTkButton(master=window, text="",
                                    image=image_info,
                                    width=80,
                                    height=60,
                                    fg_color='#000010',
                                    bg_color='#000010',
                                    hover_color='#121236',
                                    font=('arial', -18),
                                    command=info)

bouton_info.pack()
bouton_info.place(x=900,y = 50)

logoapp = ctk.CTkImage(Image.open("logoappnew.png"), size=(350,350))
logoapplabel = ctk.CTkLabel(master=window, image=logoapp, text='', bg_color='#000010')
logoapplabel.pack()
logoapplabel.place(x = 570, y = 275)

window.mainloop()