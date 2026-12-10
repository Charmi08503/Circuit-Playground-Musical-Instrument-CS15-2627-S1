from adafruit_circuitplayground.express import cpx

cpx.pixels.brightness = 0.2

frequencies = [523, 587, 659, 699, 784, 880, 988]

colors = [
    (255, 0, 0),
    (255, 127, 0),
    (255, 255, 0),
    (0, 255, 0),
    (0, 0, 255),
    (75, 0, 130),
    (148, 0, 211)
]

touch_pads = [
    cpx.touch_A1,
    cpx.touch_A2,
    cpx.touch_A3,
    cpx.touch_A4,
    cpx.touch_A5,
    cpx.touch_A6,
    cpx.touch_A7
]

def turn_off_pixels():
    cpx.pixels.fill((0, 0, 0))

def play_note(note):
    try:
        if note < 0 or note >= 7:
            raise ValueError

        cpx.pixels.fill(colors[note])
        cpx.play_tone(frequencies[note], 0.5)
        cpx.stop_tone()

    except (ValueError, IndexError, TypeError):
        print("Error playing note.")

    finally:
        turn_off_pixels()

while True:
    for i in range(7):
        if touch_pads[i]:
            play_note(i)

            while touch_pads[i]:
                pass
