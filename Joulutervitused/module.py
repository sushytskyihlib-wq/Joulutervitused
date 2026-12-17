import smtplib
from email.message import EmailMessage
from random import *
saajad=[]
soovid=[]

def kogu_soovid()->list:
    """funktsion küsib mitu soovid lesada ja lisad tsüklis loendisse soovid"""
    
    n=int(input("Mittu soovid lisada? : "))
    for i in range(n):
        soov=input(f"Sisesta soov:")
        soovid.append(soov)
    return soovid

def kogu_saajad()->list:
    """küsib, mitu saajat lisada, ja lisab aadressid loendisse saajad"""
    n=int(input("Mittu saaja lisada? : "))
    for i in range(n):
        saaja=input(f"Sisesta kes saja:")
        soovid.append(saaja)
    return saajad


def genereeri_juhuslik_soov(soovid:list)->str:
    """valib loendist juhusliku soovi. Kui loend on tühi, tee raise"""
    soov=random.choise(soovid)
    return soov

def koosta_onnitlused(valitud_saajad=None)->list:
    """siin funktsion tagastab tagasi"""
    onnitlused=" "
    return onnitlused

def saada_kiri(saaja, sisu):
    """Saadab saajale e-kirja. Tagastab True, kui kiri läks teele, muidu False."""
    saatja = "sushytskyihlib@gmail.com"
    parool = input("Sisesta rakenduse parool: ")# rakenduse parool – ÄRA pane seda GitHubi!
    kiri = EmailMessage()
    kiri["Subject"] = "Häid jõule!"
    kiri["From"] = saatja
    kiri["To"] = saaja
    kiri.set_content(sisu)
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(saatja, parool)
            server.send_message(kiri)
        return True
    except (smtplib.SMTPException, OSError) as viga:
        print("Kirja ei saanud saata:", viga)
        return False