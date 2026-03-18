''' Auteur(s) : Santiago Fressineau, Tehau Pospieszny
Contact : santiago.frssn@eduge.ch, tehau.pspsz@eduge.ch
License : DR-BM-VW-MV
Date : 11 mars 2026
Version : 6.7
Description : Code du robot
'''
from maqueen import Maqueen
from microbit import *
import radio


robot = Maqueen()   
radio.on()
radio.config(group=3)



while True:
    message = radio.receive()
    
    if message:
        try:
            imput = int(message)
        except ValueError:
            continue 
        print(imput)
        if imput == 1:   
            robot.motor_left(255, 0)
            robot.motor_right(170, 0)
            pin8.write_digital(1)
            pin12.write_digital(1)
            

        elif imput == 2:  
            robot.motor_left(255, 1)
            robot.motor_right(170, 1)
            pin8.write_digital(0)
            pin12.write_digital(0)
            

        elif imput == 3:
            robot.motor_left(255, 0)
            robot.motor_right(0, 0)
            pin8.write_digital(1)
            pin12.write_digital(0)
            

        elif imput == 4:
            robot.motor_left(0, 0)
            robot.motor_right(255, 0)
            pin8.write_digital(0)
            pin12.write_digital(1)
            
        elif imput == 0:
            robot.motor_left(0, 0)
            robot.motor_right(0, 0)
            pin8.write_digital(1)
            pin12.write_digital(1)


        