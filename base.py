import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import sqlite3
connexion=sqlite3.connect("renouvella.db")

curseur=connexion.cursor()
curseur.execute("""
CREATE TABLE IF NOT EXISTS Client(
    NumCli INTEGER PRIMARY KEY AUTOINCREMENT,
    NomCli TEXT,
    PrenomCli TEXT,
    DateNaiss TEXT,
    VilleCli TEXT,
    Postal INTEGER
)
""")
curseur.execute("""
CREATE TABLE IF NOT EXISTS Produit(
    NumProd INTEGER PRIMARY KEY AUTOINCREMENT,
    NomProd TEXT,
    PrixProd TEXT
)
""")
curseur.execute("""
CREATE TABLE IF NOT EXISTS Responsable(
    IdRespo INTEGER PRIMARY KEY AUTOINCREMENT,
    NomRespo TEXT,
    PrenomRespo TEXT,
    DateNaiss TEXT,
    VilleRespo TEXT,
    PostalR INTEGER
)
""")
curseur.execute("""
CREATE TABLE IF NOT EXISTS Commander(
    IdCom INTEGER PRIMARY KEY AUTOINCREMENT,
    Clients INTEGER,
    Produits INTEGER,
    quantite INTEGER,
    montant_payer INTEGER 

)
""")
connexion.commit()
def PourClient():
    fen_client=tk.Toplevel(fenetre,width="4000",height="1000")
    tk.Label(fen_client,text=" GERER LES CLIENTS ",font=("ALGERIEN",30,"bold"),fg="white",bg="blue").place(x=200,y=50)
    liste=Listbox(fen_client,width="200",height="30")
    liste.place(x=10,y=200)
    def ajout_client():
        fen_ajtcli=tk.Toplevel(fen_client,width="4000",height="1000")
        fen_ajtcli.title("AJOUTER UN CLIENT")
        tk.Label(fen_ajtcli,text="Tout les champs doits être completer",fg="red",font=("Times New Roman",35,"bold")).place(x=150,y=30)
        tk.Label(fen_ajtcli,text="Nom client : ",fg="black",font=("Times New Roman",20,"bold")).place(x=100,y=100)
        nomm=Entry(fen_ajtcli,width="50",fg="black",font=("Times New Roman",20,"bold"))
        nomm.place(x=300,y=100)
        tk.Label(fen_ajtcli,text="Prénom Client :",fg="black",font=("Times New Roman",20,"bold")).place(x=100,y=140)
        prenomm=Entry(fen_ajtcli,width="50",fg="black",font=("Times New Roman",20,"bold"))
        prenomm.place(x=300,y=140)
        tk.Label(fen_ajtcli,text="Date Naiss :",fg="black",font=("Times New Roman",20,"bold")).place(x=100,y=180)
        DateNaissm=Entry(fen_ajtcli,width="50",fg="black",font=("Times New Roman",20,"bold"))
        DateNaissm.place(x=300,y=180)
        tk.Label(fen_ajtcli,text="Ville Client :",fg="black",font=("Times New Roman",20,"bold")).place(x=100,y=220)
        Villem=Entry(fen_ajtcli,width="50",fg="black",font=("Times New Roman",20,"bold"))
        Villem.place(x=300,y=220)
        tk.Label(fen_ajtcli,text="Postal client : ",fg="black",font=("Times New Roman",20,"bold")).place(x=100,y=260)
        Postalm=Entry(fen_ajtcli,width="50",fg="black",font=("Times New Roman",20,"bold"))
        Postalm.place(x=300,y=260)
        def enregistrer():
            nomi=nomm.get().strip()
            prenomi=prenomm.get().strip()
            datenaissi=DateNaissm.get().strip()
            villei=Villem.get().strip()
            postali=Postalm.get().strip()
            if nomi=="" or prenomi=="" or datenaissi=="" or villei=="" or postali=="" :
                messagebox.showwarning(
                    "HELLO",
                    "Tout les champs doivent être completer"
                )
                ajout_client()
            else:
                connexion=sqlite3.connect("renouvella.db")
                curseur=connexion.cursor()
                curseur.execute(
                    "INSERT INTO Client(NomCli,PrenomCli,DateNaiss,VilleCli,Postal) VALUES(?,?,?,?,?)",
                    (nomi,prenomi,datenaissi,villei,postali)
                )
                connexion.commit()
                nomm.delete(0,tk.END)
                prenomm.delete(0,tk.END)
                DateNaissm.delete(0,tk.END)
                Villem.delete(0,tk.END)
                Postalm.delete(0,tk.END)
                def fermeture():
                    fen_ajtcli.destroy 
                fermeture()   
                messagebox.showwarning(
                    "Bien",
                    "Client ajouter avac succès"
                )
                
                PourClient()
        enr=tk.Button(fen_ajtcli,text="CONFIRMER L'ENREGISTREMENT",fg="blue",bg="red",command=enregistrer)
        enr.place(x=500,y=320)
        fermeture=tk.Button(fen_ajtcli,text="RETOUR",command=fen_ajtcli.destroy).place(x=700,y=320)
    def supprimer():
        fen_suprmcli=tk.Toplevel(fen_client,width="4000",height="1000")
        fen_suprmcli.title("SUPPRIMER UN CLIENT")
        tk.Label(fen_suprmcli,text="selectionner un client que vous voulez supprimer",fg="red",font=("Times New Roman",35,"bold")).place(x=50,y=20)
        liste1=Listbox(fen_suprmcli,width="200",height="30")
        liste1.place(x=20,y=150)
        def afficher():
            liste1.delete(0,tk.END)
            connexion=sqlite3.connect("renouvella.db")
            curseur=connexion.cursor()
            curseur.execute(
                "SELECT * FROM Client"
            )
            for cl in curseur.fetchall():
                liste1.insert(tk.END,cl)
        afficher()
        def suppression():
            selection=liste1.curselection()
            if not selection :
                messagebox.showwarning(
                    "Attention",
                    "Selectionner d'abord le client à être supprimer"
                )
            else:
                index=selection[0]
                ligne=liste1.get(index)
                id_sup=ligne[0]
                configuration=messagebox.askyesno(
                    "HEHE",
                    "Voulez vou supprimer vraiment cette client"
                )
                if configuration :
                    connexion=sqlite3.connect("renouvella.db")
                    curseur=connexion.cursor()
                    curseur.execute("DELETE FROM Client WHERE NumCli=?",(id_sup,))
                    connexion.commit()
            PourClient()       
        tk.Button(fen_suprmcli,text="SUPPRIMER VRAIMENT",fg="blue",bg="red",command=suppression).place(x=400,y=100)
        tk.Button(fen_suprmcli,text="RETOUR ",command=fen_suprmcli.destroy).place(x=600,y=100)
    tk.Button(fen_client,text="AJOUTER UN CLIENT",fg="white",bg="red",command=ajout_client).place(x=120,y=150)
    tk.Button(fen_client,text="SUPPRIMER UN CLIENT",fg="white",bg="blue",command=supprimer).place(x=250,y=150)
    tk.Button(fen_client,text="FERMER ",command=fen_client.destroy).place(x=550,y=150)
    def afficher():
        liste.delete(0,tk.END)
        connexion=sqlite3.connect("renouvella.db")
        curseur=connexion.cursor()
        curseur.execute(
            "SELECT * FROM Client"
        )
        for cl in curseur.fetchall():
            liste.insert(tk.END,cl)
    afficher()
    def modifiercli():
        selection=liste.curselection()
        if not selection:
            messagebox.showwarning(
                "hello",
                "selectionner d'abord un client !"
            )
            PourClient()

        fenmodifcli=tk.Toplevel(fen_client,width="4000",height="1000")
        fenmodifcli.title("pour le modification de produit ")
        index=selection[0]
        ligne=liste.get(index)
        idclimod=ligne[0]
        connexion=sqlite3.connect("renouvella.db")
        curseur=connexion.cursor()
        curseur.execute(
            "SELECT NomCli, PrenomCli, DateNaiss, VilleCli, Postal FROM Client WHERE NumCli=?",
            (idclimod,)
        )
        clit=curseur.fetchone()
        if clit is None:
            return
        nomcl=clit[0]
        prenomcl=clit[1]
        datecl=clit[2]
        villecl=clit[3]
        postalcl=clit[4]
        tk.Label(fenmodifcli,text="effctuer le modification que tu veux !",fg="blue",font=("ALGERIEN",30,"bold")).place(x=50,y=10)
    
        tk.Label(fenmodifcli,text="Nom client : ",font=("tims new roman",18,"bold")).place(x=30,y=80)
        nommod=Entry(fenmodifcli,width="28",font=("tims new roman",18,"bold"))
        nommod.place(x=200,y=80)
        nommod.insert(0,nomcl)
        tk.Label(fenmodifcli,text="Prénom client : ",font=("tims new roman",18,"bold")).place(x=30,y=150)
        prenmod=Entry(fenmodifcli,width="28",font=("tims new roman",18,"bold"))
        prenmod.place(x=200,y=150)
        prenmod.insert(0,prenomcl)
        tk.Label(fenmodifcli,text="Date de naissance:",font=("tims new roman",18,"bold")).place(x=30,y=200)
        datemod=Entry(fenmodifcli,width="28",font=("tims new roman",18,"bold"))
        datemod.place(x=200,y=200)
        datemod.insert(0,datecl)
        tk.Label(fenmodifcli,text="Ville client : ",font=("tims new roman",18,"bold")).place(x=30,y=250)
        villemod=Entry(fenmodifcli,width="28",font=("tims new roman",18,"bold"))
        villemod.place(x=200,y=250)
        villemod.insert(0,villecl)
        tk.Label(fenmodifcli,text="Postal client : ",font=("tims new roman",18,"bold")).place(x=30,y=300)
        postalmod=Entry(fenmodifcli,width="28",font=("tims new roman",18,"bold"))
        postalmod.place(x=200,y=300)
        postalmod.insert(0,postalcl)
        def cmodifier():
            nuov_nmcli=nommod.get().strip()
            nouv_prncli=prenmod.get().strip()
            nouv_datcli=datemod.get().strip()
            nouv_vilcli=villemod.get().strip()
            nouv_postcli=postalmod.get().strip()
            if nuov_nmcli=="" or nouv_prncli=="" or nouv_datcli=="" or nouv_vilcli=="" or nouv_postcli=="":
                messagebox.showwarning(
                    "mooon",
                    "modification non effectuer"
                )
                PourClient()
                return
            
            connexion=sqlite3.connect("renouvella.db")
            curseur=connexion.cursor()
            curseur.execute(
                "UPDATE Client SET NomCli=?, PrenomCli=?, DateNaiss=?, VilleCli=?, Postal=? WHERE NumCli=?",
                (nuov_nmcli,nouv_prncli,nouv_datcli,nouv_vilcli,nouv_postcli,idclimod)
            )
            connexion.commit()
            messagebox.showwarning(
                "hello",
                "modification effectuer avec succès"
            )
        tk.Button(fenmodifcli,text="CONFIRMER LA MODIFICATION",command=cmodifier).place(x=100,y=350)
        tk.Button(fenmodifcli,text="FERMER",command=fenmodifcli.destroy).place(x=300,y=350)
    tk.Button(fen_client,text="MODIFIER UN CLIENT",fg="white",bg="red",command=modifiercli).place(x=400,y=150)
def PourProd() :
    fen_produit=tk.Toplevel(fenetre,width="4000",height="1000")
    fen_produit.title("POUR LES PRODUITS")
    tk.Label(fen_produit,text="GERER LES PRODUITS",font=("ALGERIEN",30,"bold"),fg="white",bg="blue").place(x=100,y=50)
    liste=Listbox(fen_produit,width="200",height="30")
    liste.place(x=10,y=200)
    def ajout_produit():
        fen_ajpt=tk.Toplevel(fen_produit,width="4000",height="1000")
        tk.Label(fen_ajpt,text="Tout les champs doits être completer",fg="red",font=("Times New Roman",35,"bold")).place(x=150,y=30)
        tk.Label(fen_ajpt,text="Nom produit : ",fg="black",font=("Times New Roman",20,"bold")).place(x=20,y=150)
        nompr=Entry(fen_ajpt,fg="black",font=("Times New Roman",20,"bold"))
        nompr.place(x=300,y=150)
        tk.Label(fen_ajpt,text="Prix Produit : ",fg="black",font=("Times New Roman",20,"bold")).place(x=20,y=200)
        prixpr=Entry(fen_ajpt,fg="black",font=("Times New Roman",20,"bold"))
        prixpr.place(x=300,y=200)
        def enregistrerp():
            nomprd=nompr.get().strip()
            prixprd=prixpr.get().strip()
            if nomprd=="" or prixprd=="" :
                messagebox.showwarning(
                    "HELLO",
                    "Tout les cmps doivent être complété"
                )
                PourProd()
            else:
                connexion=sqlite3.connect("renouvella.db")
                curseur=connexion.cursor()
                curseur.execute(
                    "INSERT INTO Produit(NomProd,PrixProd) VALUES(?,?)",
                    (nomprd,prixprd)
                )
                connexion.commit()
                messagebox.showwarning(
                    "Bien",
                    "Client ajouter avec succès"
                )
                nompr.delete(0,tk.END)
                prixpr.delete(0,tk.END)
                PourProd()
        tk.Button(fen_ajpt,text="CONFIRMER L'ENREGISTREMENT",fg="blue",bg="red",command=enregistrerp).place(x=400,y=250)
        tk.Button(fen_ajpt,text="FERMER",command=fen_ajpt.destroy).place(x=600,y=250) 
    def afficher():
        liste.delete(0,tk.END)
        connexion=sqlite3.connect("renouvella.db") 
        curseur=connexion.cursor() 
        curseur.execute("SELECT * FROM Produit")
        for pr in curseur.fetchall():
            liste.insert(tk.END,pr)
    afficher()
    def supprimerp():
        fen_suprmprod=tk.Toplevel(fen_produit,width="4000",height="1000")
        fen_suprmprod.title("POUR LE SUPPRESSION DE PRODUIT")
        tk.Label(fen_suprmprod,text="selectionner un client que vous voulez supprimer",fg="red",font=("Times New Roman",35,"bold")).place(x=50,y=20)
        
        listepr=tk.Listbox(fen_suprmprod,width="200",height="30")
        listepr.place(x=20,y=150)
        def afficherp():
            listepr.delete(0,tk.END)
            connexion=sqlite3.connect("renouvella.db")
            curseur=connexion.cursor()
            curseur.execute("SELECT * FROM Produit")
            for pro in curseur.fetchall():
                listepr.insert(tk.END,pro)
        afficherp()
        def plusSup():
            selection=listepr.curselection()
            if not selection:
                messagebox.showwarning(
                    "HELLO",
                    "Selectionner d'abord le client que vous voulez supprimer"
                )   
                PourProd()  
            else:
                index=selection[0] 
                ligne=listepr.get(index)
                Idpsup=ligne[0]
                confir=messagebox.askyesno(
                    "ATTENTION",
                    "Voulez vous supprimer vraiment cette client ?"
                )
                if confir:
                    connexion=sqlite3.connect("renouvella.db")
                    curseur=connexion.cursor()
                    curseur.execute("DELETE FROM Produit WHERE NumProd=?",(Idpsup,))
                    PourProd()
                    connexion.commit()
        tk.Button(fen_suprmprod,text="SUPPRIMER CE PRODUIT",fg="blue",bg="red",command=plusSup).place(x=350,y=80)
    def modifier():
        selection=liste.curselection()
        if not selection:
            messagebox.showwarning(
                "HELLO",
                "selectionner d'abord le produit que vous voulez modifier"
            )
            PourProd()
        
        fenmodifier=tk.Toplevel(fen_produit,width="4000",height=1000)
        fenmodifier.title("POUR LE MODIFICATION D'UN PRODUIT")
        index=selection[0]
        ligne=liste.get(index)
        idmodif=ligne[0]
        connexion=sqlite3.connect("renouvella.db")
        curseur=connexion.cursor()
        curseur.execute(
            "SELECT NomProd, PrixProd FROM Produit WHERE NumProd=?",
            (idmodif,)
        )
        prod=curseur.fetchone()
        if prod is None:
            messagebox.showwarning(
                "hello",
                "vide"
            )
        nom=prod[0]
        prixx=prod[1]
        tk.Label(fenmodifier,text="effctuer le modification que tu veux !",fg="blue",font=("ALGERIEN",30,"bold")).place(x=50,y=10)
        tk.Label(fenmodifier,text="Nom Produit : ",font=("times new roman",20,"bold")).place(x=30,y=80)
        nomd=Entry(fenmodifier,width=28,font=("tims new roman",18,"bold"))
        nomd.place(x=200,y=80)
        nomd.insert(0,nom)
        tk.Label(fenmodifier,text="Prix Produi : ",font=("times new roman",20,"bold")).place(x=30,y=140)
        prixd=Entry(fenmodifier,width=28,font=("tims new roman",18,"bold"))
        prixd.place(x=200,y=140)
        prixd.insert(0,prixx)
        def effectuer():
            nouv_nm=nomd.get().strip()
            nouv_px=prixd.get().strip()
            if nouv_nm=="" or nouv_px=="" :
                messagebox.showwarning(
                    "heeeh",
                    "modification non effectuer,completer parfaitement tout chaples "
                )
                PourProd()
            connexion=sqlite3.connect("renouvella.db")
            curseur=connexion.cursor()
            curseur.execute(
                "UPDATE Produit SET NomProd=?, PrixProd=? WHERE NumProd=?",
                (nouv_nm,nouv_px,idmodif)
            ) 
            messagebox.showwarning(
                "hello",
                "modification effectuer !"
            )
            PourProd()

            connexion.commit()
            connexion.close()         
        tk.Button(fenmodifier,text="EFFECTUER GRATUITEMENT§",command=effectuer).place(x=200,y=180)
        tk.Button(fenmodifier,text="FERMER",command=fenmodifier.destroy).place(x=700,y=100)
    tk.Button(fen_produit,text="AJOUTER UN PRODUIT",fg="white",bg="red",command=ajout_produit).place(x=100,y=150)
    tk.Button(fen_produit,text="SUPPRIMER UN PRODUIT",fg="white",bg="blue",command=supprimerp).place(x=300,y=150)
    tk.Button(fen_produit,text="MODIFIER UN PRODUIT",fg="white",bg="blue",command=modifier).place(x=500,y=150)
    tk.Button(fen_produit,text="FERMER",command=fen_produit.destroy).place(x=700,y=150)
fenetre=tk.Tk()
fenetre.geometry("4000x2000")
fenetre.config(bg="red")
tk.Button(fenetre,text=" OUVRIR CCLIENT",font=("Times New Romans",20,"bold"),width="60",height="5",fg="red",bg="white",command=PourClient).place(x=30,y=30)
tk.Button(fenetre,text="OUVRIR PRODUIT ",font=("Times New Romans",20,"bold"),width="60",height="5",fg="red",bg="white",command=PourProd).place(x=30,y=250)
tk.Button(fenetre,text="QUITTER",command=fenetre.destroy,font=("Times New Romans",20,"bold"),width="10",height="5",fg="red",bg="blue").place(x=1100,y=30)
fenetre.mainloop()