import machine
import utime
from machine import Pin, UART


# LED 'A': transmisión en pin 19, recepción en pin 19
led_rx_A = Pin(15, Pin.OUT)
# LED 'B': transmisión en pin 14, recepción en pin 14
led_tx_B = Pin(14, Pin.OUT)
led_rx_B = Pin(14, Pin.OUT)

# UART para canal A (TX=0, RX=1)
uartA = UART(0, baudrate=9600, bits=8, parity=None, stop=1, tx=Pin(0), rx=Pin(1))
# UART para canal B (TX=15, RX=16)
uartB = UART(1, baudrate=9600, bits=8, parity=None, stop=1, tx=Pin(4), rx=Pin(5))

while True:
    # ------- TRANSMITIR 'B' por canal B -------
    led_tx_B.on()
    uartB.write(b'B')
    utime.sleep(0.05)
    led_tx_B.off()

    # ------- RECIBIR 'A' por canal A -------
    if uartA.any():
        recibidoA = uartA.read(1)
        if recibidoA == b'A':
            led_rx_A.on()
            utime.sleep(0.05)
            led_rx_A.off()

    # ------- RECIBIR 'B' por canal B -------
    if uartB.any():
        recibidoB = uartB.read(1)
        if recibidoB == b'B':
            led_rx_B.on()
            utime.sleep(0.05)
            led_rx_B.off()

    utime.sleep(1)