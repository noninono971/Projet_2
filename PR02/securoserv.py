import customtkinter as ctk 
import random
import string
import csv
import os
import glob
import pyperclip
from PIL import Image


minus = string.ascii_lowercase
majus = string.ascii_uppercase
charspe = '#@\/()[]_-~*'
numer = string.digits


all_char = ''

window = ctk.CTk()
window.geometry("1440x810")
window.resizable(False, False)
window.title('Securoserv')

image_logo = ctk.CTkImage(Image.open('logo.png'), size=(450,450))

logo_label = ctk.CTkLabel(window,image=image_logo, text="")
logo_label.pack()
logo_label.place(x= 500, y=-100)


box_right = ctk.CTkTabview(window, height=900, width=350)
box_right.pack()
box_right.place(x=1090,y=-20)

texte_enr = ctk.CTkLabel(window, text='Sauvegarder un mot de passe',
                          font=('Arial',23),
                            bg_color='#2b2b2b',
                            width=300)
texte_enr.pack()
texte_enr.place(x=1115,y=100)

Nom_enr = ctk.CTkEntry(window,
                            width=300,
                              height=40,
                              corner_radius=7,
                              bg_color='#2b2b2b',
                              font=('Arial',15),
                              fg_color="#242424",
                              placeholder_text="Nom D'utilisateur*"
                                )
Nom_enr.pack()
Nom_enr.place(x=1115,y=230)

adresse_enr = ctk.CTkEntry(window,
                            width=300,
                              height=40,
                              corner_radius=7,
                              bg_color='#2b2b2b',
                              font=('Arial',15),
                              fg_color="#242424",
                              placeholder_text="Adresse e-mail"
                                )
adresse_enr.pack()
adresse_enr.place(x=1115,y=290)


mot_de_passe_enr = ctk.CTkEntry(window,
                            width=250,
                              height=40,
                              corner_radius=7,
                              bg_color='#2b2b2b',
                              font=('Arial',15),
                              fg_color="#242424",
                              placeholder_text="Mot de passe*",
                              show='•'
                              )
mot_de_passe_enr.pack()
mot_de_passe_enr.place(x=1115,y=350)

def switch_event():
    if switch_var.get() == 'off':
        mot_de_passe_enr.configure(show='•')
    elif switch_var.get() == 'on':
        mot_de_passe_enr.configure(show='')

switch_var = ctk.StringVar(value="off")
switch = ctk.CTkSwitch(window,
                        text='',
                        command=switch_event,
                          variable=switch_var,
                            onvalue="on",
                              offvalue="off",
                              height=40,
                              bg_color='#2b2b2b',
                              progress_color='#1f6e3c')
switch.pack()
switch.place(x=1375,y= 350)

site_web_enr = ctk.CTkEntry(window,
                            width=300,
                              height=40,
                              corner_radius=7,
                              bg_color='#2b2b2b',
                              font=('Arial',15),
                              fg_color="#242424",
                              placeholder_text="Site web*")
site_web_enr.pack()
site_web_enr.place(x=1115,y=410)

def enregistrement():
    
    if Nom_enr.get() != '':
        Nom_enr.configure(border_color = '#1f6e3c')
    if mot_de_passe_enr.get() != '':
        mot_de_passe_enr.configure(border_color = '#1f6e3c')
    if site_web_enr.get() != '':
        site_web_enr.configure(border_color='#1f6e3c')
    if adresse_enr.get() != '':
        adresse_enr.configure(border_color='#1f6e3c')

    if Nom_enr.get() == '':
        Nom_enr.configure(border_color = 'red')
    if mot_de_passe_enr.get() == '':
        mot_de_passe_enr.configure(border_color = 'red')
    if site_web_enr.get() == '':
        site_web_enr.configure(border_color='red')
    if adresse_enr.get() == '':
        adresse_enr.configure(border_color = '#565b5e')


    if Nom_enr.get() != '' and mot_de_passe_enr.get() != '' and site_web_enr.get() != "":
        filename = site_web_enr.get() +'.csv'
        with open(filename, 'w', newline='') as fichier_csv:
            writer = csv.writer(fichier_csv)
            writer.writerow(['username', 'mdp', 'website','email'])
            writer.writerow([Nom_enr.get(), mot_de_passe_enr.get(), site_web_enr.get(), adresse_enr.get()])

label_champ = ctk.CTkLabel(window, text='*champs obligatoires',
                          font=('Arial',14),
                            bg_color='#2b2b2b',text_color='#9ba5aa'
                            )
label_champ.pack()
label_champ.place(x=1115, y=780)

bouton_enr = ctk.CTkButton(window,
                            text='Enregistrer vos identifiants',
                              width=250,
                                height=40,
                                  font=('Arial',17),
                                  corner_radius=7,
                                    bg_color='#2b2b2b',
                                    fg_color='#1f6e3c',
                                    hover_color='#144a28',
                                    command= enregistrement,
                                    

                                    )
bouton_enr.pack()
bouton_enr.place(x=1140, y=490)


def printname(file_name):
    fenetre_mdp = ctk.CTk()
    fenetre_mdp.title(file_name)
    fenetre_mdp.geometry("350x400")
    fenetre_mdp.resizable(False, False)
    
    with open(file_name+'.csv', 'r+') as file_csv:
        reader = csv.DictReader(file_csv)
        dico = {}
        for ligne in reader:
            dico = ligne
    
    label_nom = ctk.CTkLabel(fenetre_mdp, text=f"Nom d'utilisateur")
    label_nom.pack()
    label_nom.place(x = 25, y =30)

    label_mdp = ctk.CTkLabel(fenetre_mdp, text=f"Mot de passe")
    label_mdp.pack()
    label_mdp.place(x = 25, y =100)

    label_site = ctk.CTkLabel(fenetre_mdp, text=f"Site web")
    label_site.pack()
    label_site.place(x = 25, y =240)

    label_mail = ctk.CTkLabel(fenetre_mdp, text=f"Adresse mail")
    label_mail.pack()
    label_mail.place(x = 25, y =170)

    nom_enregistrer = ctk.CTkEntry(fenetre_mdp,
                                   
                            width=300,
                              height=40,
                              corner_radius=7,
                              bg_color='#2b2b2b',
                              font=('Arial',15),
                              fg_color="#2b2b2b",
                              placeholder_text=dico["username"],
                              
                              )
    
    nom_enregistrer.insert(0,dico['username'])
    nom_enregistrer.pack()
    nom_enregistrer.place(x = 25, y =60)

    mdp_enregistrer = ctk.CTkEntry(fenetre_mdp,
                                   
                            width=250,
                              height=40,
                              corner_radius=7,
                              bg_color='#2b2b2b',
                              font=('Arial',15),
                              fg_color="#2b2b2b",
                              placeholder_text=dico['mdp'],
                              show='•'
                              
                              )
    
    mdp_enregistrer.insert(0,dico['mdp'])
    mdp_enregistrer.pack()
    mdp_enregistrer.place(x=25, y=130)


    web_enregistrer = ctk.CTkLabel(fenetre_mdp,
                                   
                            width=300,
                              height=40,
                              font=('Arial',15),
                              bg_color='#2b2b2b',
                              text=dico['website'],
                              )
    
    
    web_enregistrer.pack()
    web_enregistrer.place(x=25, y=270)

    mail_enregistrer = ctk.CTkEntry(fenetre_mdp,
                                   
                            width=300,
                              height=40,
                              corner_radius=7,
                              bg_color='#2b2b2b',
                              font=('Arial',15),
                              fg_color="#2b2b2b",
                              placeholder_text=dico["email"],
                              
                              )
    
    mail_enregistrer.insert(0,dico['email'])
    mail_enregistrer.pack()
    mail_enregistrer.place(x=25, y=200)


    def save_change():
        with open(file_name+'.csv', 'r', newline='') as fichier_csv:
            writer = csv.reader(fichier_csv)
            fich = list(writer)
            fich[1] = [nom_enregistrer.get(), mdp_enregistrer.get(),file_name, mail_enregistrer.get()]
        
        with open(file_name+'.csv', 'w', newline='') as fichier_csv:
            writer =csv.writer(fichier_csv)
            writer.writerows(fich)

        label_save = ctk.CTkLabel(fenetre_mdp, text='vos changements ont étés sauvegardés')
        label_save.pack()
        label_save.place(x=25,y=365)
   
    def switch_event():
        if switch_var.get() == 'off':
          mdp_enregistrer.configure(show='•')
        elif switch_var.get() == 'on':
          mdp_enregistrer.configure(show='')

    switch_var = ctk.StringVar(value="off")
    switchwin = ctk.CTkSwitch(fenetre_mdp,
                        text='',
                        command=switch_event,
                          variable=switch_var,
                            onvalue="on",
                              offvalue="off",
                              height=40,
                              width=40,
                              
                              progress_color='#1f6e3c')
    switchwin.pack()
    switchwin.place(x=290,y= 130)           
    
            
    bouton_enr_new = ctk.CTkButton(fenetre_mdp,
                                    text='enregistrer les changements',
                                      command=save_change,
                                      fg_color='#1f6e3c',
                                      hover_color='#144a28')
    bouton_enr_new.pack()
    bouton_enr_new.place(x=20, y=330)
    
    fenetre_mdp.mainloop()



def refresh():
    dossier = os.path.abspath(os.getcwd())
    fichiers_csv = glob.glob(os.path.join(dossier, '*.csv'))
    nom_fichiers = [os.path.basename(fichier) for fichier in fichiers_csv]
    boutons = []
    total = 0
    for fichier in nom_fichiers:
        file = os.path.splitext(fichier)[0]
        frame.bouton = ctk.CTkButton(frame,text=fichier.removesuffix('.csv'),fg_color='#1f6e3c',hover_color='#144a28',width=600, height=35,  command = lambda filename=file: printname(filename), anchor='w')
        frame.bouton.grid(row=total, column=0, padx=20, pady=5)
        boutons.append(frame.bouton)
        
        total+=1

bouton_refresh = ctk.CTkButton(window,
                               text='rafraichir' ,
                               command=refresh,
                               fg_color='#1f6e3c',
                               hover_color='#144a28')
bouton_refresh.pack()
bouton_refresh.place(x=920,y=275)




class frame_mdp(ctk.CTkScrollableFrame):
    def __init__(self, master, width, height, corner_radius):
        super().__init__(master, width, height, corner_radius)

frame = frame_mdp(window,640, 440, 15)
frame.pack()  
frame.place(x = 390, y = 310)

box_left = ctk.CTkFrame(window, height=900, width=350)
box_left.pack()
box_left.place(x=0,y=-20)

label_gen = ctk.CTkLabel(window, text='génerer un mot de passe', width=300,height=40, font=('Arial',23), bg_color='#2b2b2b')
label_gen.pack()
label_gen.place(x=25,y=100)

longueur_mdp = ''
taille_mdp = ctk.CTkLabel(window, font=('Arial', 22), text=f'Longeur du mot de passe: ', bg_color='#2b2b2b')
taille_mdp.pack()
taille_mdp.place(x=25, y= 465)


def slide_event(value):
    taille_mdp.configure(text = f'Longeur du mot de passe: {value}')
  
slide_bar = ctk.CTkSlider(window, from_=4, to=20,
                           command=slide_event,
                             number_of_steps=16,
                               width=300,
                                 height=18,
                                 
                                 bg_color='#2b2b2b',
                                 button_color='#1f6e3c',
                                 button_hover_color='#144a28')
slide_bar.pack()
slide_bar.place(x=25, y=435)
     



switchchar_var = ctk.StringVar(value="off")
switchselchar = ctk.CTkSwitch(window,
                        text='charactères spéciaux',
                        font=('Arial',18),
                          variable=switchchar_var,
                            onvalue="on",
                              offvalue="off",
                              height=40,
                              bg_color='#2b2b2b',
                              progress_color='#1f6e3c',
                              )
switchselchar.pack()
switchselchar.place(x=25,y= 210)

switchnum_var = ctk.StringVar(value="off")
switchselnum = ctk.CTkSwitch(window,
                        text='numéros',
                        font=('Arial',18),
                          variable=switchnum_var,
                            onvalue="on",
                              offvalue="off",
                              height=40,
                              bg_color='#2b2b2b',
                              progress_color='#1f6e3c',
                              )
switchselnum.pack()
switchselnum.place(x=25,y= 260)

switchmaj_var = ctk.StringVar(value="off")
switchselmaj = ctk.CTkSwitch(window,
                        text='majuscules',
                        font=('Arial',18),
                          variable=switchmaj_var,
                            onvalue="on",
                              offvalue="off",
                              height=40,
                              bg_color='#2b2b2b',
                              progress_color='#1f6e3c',
                              )
switchselmaj.pack()
switchselmaj.place(x=25,y= 310)

switchmin_var = ctk.StringVar(value="off")
switchselmin = ctk.CTkSwitch(window,
                        text='minuscules',
                        font=('Arial',18),
                          variable=switchmin_var,
                            onvalue="on",
                              offvalue="off",
                              height=40,
                              bg_color='#2b2b2b',
                              progress_color='#1f6e3c',
                              )
switchselmin.pack()
switchselmin.place(x=25,y= 360)



mdp_gen = ctk.CTkLabel(window,width=250,height=40,font=('Arial',15), text='', corner_radius=50)

mdp_gen.pack()
mdp_gen.place(x=25, y=620)

mdp_gentxt = ctk.CTkLabel(window,width=50,height=40,font=('Arial',17), text='mot de passe géneré:', bg_color='#2b2b2b',)
mdp_gentxt.pack()
mdp_gentxt.place(x=30, y=580)

progressbar = ctk.CTkProgressBar(window, orientation="horizontal", progress_color='#1f6e3c', width=300, height=13)

progressid = ctk.CTkLabel(window,bg_color='#2b2b2b', text="")

def generateur():
    mdp = ''
    all_char = ''
    if switchselchar.get() == 'off' and switchselnum.get() == 'off' and switchselmaj.get() == 'off' and switchselmin.get() == 'off':
        mdp = 'géneration impossible'
        
        
        
    if switchselchar.get() == 'off':
        all_char = all_char.replace(charspe, '')
    if switchselchar.get() == 'on':
        all_char += charspe

    if switchselnum.get() == 'off':
        all_char = all_char.replace(numer, '')
    if switchselnum.get() == 'on':
        all_char += numer

    if switchselmaj.get() == 'off':
        all_char = all_char.replace(majus, '')
    if switchselmaj.get() == 'on':
        all_char += majus

    if switchselmin.get() == 'off':
        all_char = all_char.replace(minus, '')
    if switchselmin.get() == 'on':
        all_char += minus

    if all_char != "":
      for i in range(int(slide_bar.get())):
          mdp = ''.join([mdp, random.choice(all_char)])
      progressbar.pack()
      progressbar.place(x=25,y=700)

      note = 2
      multi = len(mdp)*2
      note = note*multi
      for i in mdp:
          if i in minus:
            note+=1
          elif i in majus:
            note+=1
          elif i in numer:
            note+=2
          elif i in charspe:
            note+=3
      note = note*1.2
      if note >100:
          note = 100

      progressid.pack()
      progressid.place(x=25,y = 725)

      progressbar.set(round(note/100, 2))
      if progressbar.get() < 0.25:
          progressbar.configure(progress_color='#ff4b01')
          progressid.configure(text='qualitée du mot de passe: mauvaise')
      if 0.25 <progressbar.get() < 0.50:
          progressbar.configure(progress_color='#ffbd01')
          progressid.configure(text='qualitée du mot de passe: passable')
      if 0.50 <progressbar.get() < 0.75:
          progressbar.configure(progress_color='#c8ff00')
          progressid.configure(text='qualitée du mot de passe: bonne')
      if progressbar.get() > 0.75:
          progressbar.configure(progress_color='#1f6e3c')
          progressid.configure(text='qualitée du mot de passe: excélente')
    mdp_gen.configure(text=mdp)

    
    

bouton_gen = ctk.CTkButton(window, text='génerer votre mot de passe', width=250,height=40, fg_color='#1f6e3c', hover_color='#144a28', command=generateur, font=('Arial',17))
bouton_gen.pack()
bouton_gen.place(x=50, y=520)

def copy():
    pyperclip.copy(mdp_gen.cget('text'))

image_copy = ctk.CTkImage(Image.open("copy4.png"), size=(40,40))

bouton_copy = ctk.CTkButton(window, image=image_copy,text='', width=40,height=40, fg_color='#1f6e3c', hover_color='#144a28', command=copy, bg_color='#2b2b2b')
bouton_copy.pack()
bouton_copy.place(x=285, y=615)

def info():
    information = ctk.CTk()
    information.geometry('600x600')
    information.minsize(600, 600)
    information.maxsize(600, 600)
    information.title('information sur le projet')
    

    label_info = ctk.CTkLabel(master=information,
                                
                                
                                text="Cette application sert de gestionaire de mot de passe où vous pouvez enregistrer vos identifiants de manière organisée.\nDe plus elle est doté d'un générateur de mot de passe pour vous assister.",
                                font=('Arial', -18),
                                width=585,
                                wraplength=550,
                                justify="left" )
    
    label_info.pack()
    label_info.place(y= 20)

    label_credit = ctk.CTkLabel(master=information,
                                
                                
                                text='Collaborateurs du projet:\nNoah DELACROIX\nAndrea OFFRANC',
                                
                                font=('Arial', -18),
                                justify="left")
    
    label_credit.pack()
    label_credit.place(x=20,y= 200)

    information.mainloop()

image_info = ctk.CTkImage(Image.open("info.png"), size=(40, 40))
bouton_info  = ctk.CTkButton(master=window, text="",
                                    image=image_info,
                                    width=60,
                                    height=40,
                                    bg_color='#2b2b2b',
                                    fg_color='#2b2b2b',
                                    
                                    font=('arial', -18),
                                    command=info)

bouton_info.pack()
bouton_info.place(x=0,y = 760)

window.mainloop()