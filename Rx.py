import machine
import utime
from machine import Pin, UART

LED = machine.Pin(15, machine.Pin.OUT)
uart = UART(0, baudrate=9600, bits=8, parity=0, tx=Pin(0), rx=Pin(1))

led_on_until = 0  # Momento hasta el que el LED debe estar encendido
contador = 0
valor = 0
envio = 0
enviado = False   # Para controlar el envío tras recibir dato

while True:
    # Solo guarda el valor si contador cambió
    if uart.any():
        envio = 1
        data = uart.read()   # Lee todos los bytes disponibles
        print("Dato recibido:", data)
        contador += 1
        led_on_until = utime.ticks_add(utime.ticks_ms(), 500)  # 0.5 segundos desde ahora
        enviado = False      # Listo para enviar después de parpadeo

       
            
    # Si el LED debe estar encendido (parpadeando)
    if utime.ticks_diff(led_on_until, utime.ticks_ms()) > 0:
        LED.value(1)
        utime.sleep(0.1)
        LED.value(0)
        utime.sleep(0.1)
    else:
        LED.value(0)
        # Solo se envía una vez después de parpadear
        if envio == 1:
            if valor == 0:
                envio = 0
                uart.write(b"9")
                enviado = True
                led_on_until = 0         # Reinicia el ciclo
                valor = 1
            else:
                envio = 0
                uart.write(b"1")
                enviado = True
                led_on_until = 0         # Reinicia el ciclo
                valor = 0
    with open("contador.txt", "w") as archivo:
        archivo.write(str(contador) + "\n")
           
    utime.sleep(0.5)