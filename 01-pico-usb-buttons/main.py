# main.py  —  MicroPython (Thonny) — Raspberry Pi Pico W
# Control de paginas por CABLE USB: el Pico actua como TECLADO USB.
# Fiable, sin Bluetooth. Usa la libreria oficial usb-device-keyboard.
#
# ANTES: corre una vez 'instalar_teclado_usb.py' para instalar la libreria.
#
# CONEXION AL MOVIL:
#   micro-USB del Pico -> USB-C del movil con un adaptador/cable OTG.
#   (tambien puedes probarlo antes enchufado al Mac, en un editor de texto)
#
# CABLEADO:
#   Boton A (siguiente): GP14 -> boton -> GND
#   Boton B (anterior) : GP15 -> boton -> GND
#   (pull-ups internos, sin resistencias externas).

import time
from machine import Pin
import usb.device
from usb.device.keyboard import KeyboardInterface, KeyCode

# --- Teclas (cambia si tu app usa otras) ---
KEY_NEXT = KeyCode.RIGHT    # alternativas: KeyCode.PAGEDOWN, KeyCode.SPACE
KEY_PREV = KeyCode.LEFT     # alternativas: KeyCode.PAGEUP

# --- Iniciar el teclado USB ---
# builtin_driver=True mantiene vivo el REPL de Thonny junto al teclado.
kbd = KeyboardInterface()
usb.device.get().init(kbd, builtin_driver=True)

print("Esperando a que el host (Mac/movil) reconozca el teclado...")
while not kbd.is_open():
    time.sleep_ms(100)
print("Teclado USB listo. Pulsa los botones.")

# --- Botones y LED ---
btn_next = Pin(14, Pin.IN, Pin.PULL_UP)
btn_prev = Pin(15, Pin.IN, Pin.PULL_UP)
led = Pin("LED", Pin.OUT)


def pulsar(key):
    kbd.send_keys([key])   # pulsar
    time.sleep_ms(20)
    kbd.send_keys([])      # soltar


prev_next = 1
prev_prev = 1

while True:
    cur_next = btn_next.value()
    cur_prev = btn_prev.value()

    if prev_next == 1 and cur_next == 0:   # boton A pulsado
        pulsar(KEY_NEXT)
        led.toggle()
        print("Siguiente pagina")
        time.sleep_ms(120)

    if prev_prev == 1 and cur_prev == 0:   # boton B pulsado
        pulsar(KEY_PREV)
        led.toggle()
        print("Pagina anterior")
        time.sleep_ms(120)

    prev_next = cur_next
    prev_prev = cur_prev
    time.sleep_ms(10)
