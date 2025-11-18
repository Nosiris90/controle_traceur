from machine import Pin, PWM
from traducteur_servo import traduit  # ta fonction convertit angle → PWM
import time

# Initialisation des servos
servo_epaule = PWM(Pin(0))
servo_coude = PWM(Pin(1))
servo_poignet = PWM(Pin(2))

servo_epaule.freq(50)
servo_coude.freq(50)
servo_poignet.freq(50)

def bouger_servo(servo, angle):
    #la fonction traduit(angle) [peut s'appeler appliquer calibratyion(angles, erreurs)] recupere les angles des servmoteurs et traduit en signal large impulsion (PWM)
    pwm = traduit(angle)
    servo.duty_u16(pwm)
    time.sleep(0.1)
#Ici, nous lisons le fichier csv provenant de la calibration des valeurs des servomoteurs
#Le programme utilise le principe selon lequel les lettres G1 , M3 et M5 designent les positions des servomoteurs et leur etat

def interprete_ligne(ligne):
    ligne = ligne.strip()
    if ligne.startswith("G1"):
        # Mouvement des servos S (épaule) et E (coude)
        angle_s = None
        angle_e = None
        if "S" in ligne:
            s_index = ligne.find("S")
            angle_s = float(ligne[s_index+1:].split()[0])
        if "E" in ligne:
            e_index = ligne.find("E")
            angle_e = float(ligne[e_index+1:].split()[0])
        if angle_s is not None:
            bouger_servo(servo_epaule, angle_s)
        if angle_e is not None:
            bouger_servo(servo_coude, angle_e)

    elif ligne.startswith("M3"):
        # Baisser le stylo
        bouger_servo(servo_poignet, 30)

    elif ligne.startswith("M5"):
        # Lever le stylo
        bouger_servo(servo_poignet, 0)

    elif ligne.startswith("M18"):
        # Désactiver les servos
        servo_epaule.deinit()
        servo_coude.deinit()
        ''' l'expression servo_coude.deinit() permet de desactiver 
        les servos. En fait, cette fonction arrête le 
        contrôle du servo et libère les ressources matérielles 
        associées. C’est l’équivalent d’un “nettoyage” 
        avant de passer à autre chose.'''
        servo_poignet.deinit()

def main():
    with open("line.gcode", "r") as f:
        for ligne in f:
            interprete_ligne(ligne)

main()