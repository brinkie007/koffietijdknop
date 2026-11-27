from gpiozero import Button
from signal import pause

knop = Button(17)

def bij_indrukken():
    print("Knop ingedrukt")

knop.when_pressed = bij_indrukken
pause()