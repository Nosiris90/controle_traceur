from machine import Pin, PWM
from traducteur_servo import traduit
import time

# Initialisation des servos
servo_epaule = PWM(Pin(0))  # GPIO 0 → J1
servo_coude = PWM(Pin(1))   # GPIO 1 → J2

servo_epaule.freq(50)
servo_coude.freq(50)

def bouger_servo(servo, angle):
    pwm = traduit(angle)
    servo.duty_u16(pwm)
    print(f"Servo déplacé à {angle}° → PWM = {pwm}")
    time.sleep(0.5)

def calibration_interactive():
    print("=== Calibration interactive des servos S (épaule) et E (coude) ===")
    print("Tape 'exit' pour quitter.")

    while True:
        try:
            s_input = input("Angle épaule (S) : ")
            if s_input.lower() == "exit":
                break
            e_input = input("Angle coude (E) : ")
            if e_input.lower() == "exit":
                break

            angle_s = float(s_input)
            angle_e = float(e_input)

            bouger_servo(servo_epaule, angle_s)
            bouger_servo(servo_coude, angle_e)

        except ValueError:
            print("Entrée invalide. Tape un nombre ou 'exit'.")

    print("Calibration terminée. Tu peux noter les angles sûrs.")

calibration_interactive()