
from microbit import *
import music

uart.init(baudrate=115200, tx=pin1, rx=pin2)

def read_message():
    """Read characters until '#' and return the message without it."""
    s = ""
    while True:
        b = uart.read(1)
        if b:
            ch = b.decode()
            if ch == "#":
                return s
            s += ch
            if len(s) > 32:
                return ""

def get_face_id():
    """Return enrolled face ID (0/1/2), -1 if face seen but unknown, -2 if no data."""
    msg = read_message()
    if len(msg) >= 6 and msg[0] == "$" and msg[1:3] == "08":
        if msg[3] == "Y":
            return int(msg[4:6])
        return -1
    return -2

melodies = [music.BA_DING, music.POWER_UP, music.ODE]

while True:
    face_id = get_face_id()
    if 0 <= face_id <= 2:
        display.show(str(face_id + 1))   # show 1, 2 or 3
        music.play(melodies[face_id])    # different melody per face
    else:
        display.clear()
