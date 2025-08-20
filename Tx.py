import machine
import utime
from machine import Pin, UART

LED = machine.Pin(15, machine.Pin.OUT)
uart = UART(0, baudrate=9600, bits=8, parity=0, tx=Pin(0), rx=Pin(1))
contador = 0
valor = 1
enviado = False
led_on_until = 0

while True:
    if contador == 0:
        if valor == 0:
            contador = 1
            uart.write(b"9")
            enviado = True
            led_on_until = 0         # Reinicia el ciclo
            valor = 1
        else:
            uart.write(b"1")
            enviado = True
            led_on_until = 0         # Reinicia el ciclo
            valor = 0
            contador = 1
        # Cambia el estado para esperar recepción

    if contador == 1:
        if uart.any():
            data = uart.read()
            print("Dato recibido:", data)
            start = utime.ticks_ms()
            end = utime.ticks_add(start, 500)  # 0.5 segundos desde ahora
            # Parpadea durante 0.5 segundos
            while utime.ticks_diff(end, utime.ticks_ms()) > 0:
                LED.value(1)
                utime.sleep(0.1)
                LED.value(0)
                utime.sleep(0.1)
            contador = 0                # Reinicia para el próximo ciclo
        else:
            LED.value(0)
    utime.sleep(0.5)