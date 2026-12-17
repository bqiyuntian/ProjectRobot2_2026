
from microbit import *

numbers = ["1", "2", "3"]
index = 0

display.show(numbers[index])
while True:
    if button_a.was_pressed():
        index = (index + 1) % 3
        display.show(numbers[index])
    if button_b.was_pressed():
        index = (index - 1) % 3
        display.show(numbers[index])
    sleep(100)
