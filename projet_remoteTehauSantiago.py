''' Auteur(s) : Santiago Fressineau, Tehau Pospieszny
Contact : santiago.frssn@eduge.ch, tehau.pspsz@eduge.ch
License : DR-BM-VW-MV
Date : 11 mars 2026
Version : 6.7
Description : Code de la télécommande
'''



from maqueen import Maqueen
from microbit import * 
import utime
import music
import radio
radio.on
radio.config(group=3)
#1 = devant
#2 = arriere
#3 = droit
#4 = gauche

def send_imput(imput):
    radio.send(imput)
    
while True:   
    if pin1.read_analog() >= 700:
        send_imput("1")
        print("1")
    elif pin1.read_analog() <= 300:
        send_imput("2")
        print("2")
    if pin2.read_analog() >= 700:
        send_imput("3")
        print("3")
    elif pin2.read_analog() <= 300:
        send_imput("4")
        print("4")
    elif 400 <= pin1.read_analog() <= 600 and 400 <= pin2.read_analog() <= 600:
        send_imput("0")
        print("0")
    sleep(10)