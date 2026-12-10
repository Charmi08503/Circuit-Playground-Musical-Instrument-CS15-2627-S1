from adafruit_circuitplayground.express import cpx

cpx.pixels.brightness = 0.2
cpx.red_led = False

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

recording = False
recorded_notes = []

def turn_off_pixels():
    cpx.pixels.fill((0, 0, 0))

def check_touch():
    for i in range(7):
        if touch_pads[i]:
            return i

    return None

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

def change_recording():
    global recording, recorded_notes

    if recording:
        recording = False
        cpx.red_led = False
        print("Recording stopped.")

    else:
        recorded_notes = []
        recording = True
        cpx.red_led = True
        print("Recording started.")

def play_recording():
    try:
        if len(recorded_notes) == 0:
            return

        cpx.pixels[0] = (0, 255, 0)

        for note in recorded_notes:
            if note < 0 or note >= 7:
                raise ValueError

            for i in range(1, 10):
                cpx.pixels[i] = colors[note]

            cpx.play_tone(frequencies[note], 0.5)
            cpx.stop_tone()

    except (ValueError, IndexError, TypeError):
        print("Error playing recording.")

    finally:
        cpx.stop_tone()
        turn_off_pixels()

while True:

    if cpx.button_a:
        while cpx.button_a:
            pass

        change_recording()

    elif recording:
        note = check_touch()

        if note is not None:
            recorded_notes.append(note)
            play_note(note)

            while touch_pads[note]:
                pass

    elif cpx.button_b:
        while cpx.button_b:
            pass

        if len(recorded_notes) > 0:
            play_recording()
        else:
            print("No notes recorded.")

    else:
        note = check_touch()

        if note is not None:
            play_note(note)

            while touch_pads[note]:
                pass
