# Circuit Playground Musical Instrument

Create a musical instrument using the **Circuit Playground Express**.

## Circuit Playground Helpers

### Circuit Playground Documentation

Instead of slides for how to run the code, for libraries I find it much more helpful to link documentation and go through it together.

[Circuit Playground Documentation](https://docs.circuitpython.org/projects/circuitplayground/en/2.0.4/api.html).

### Packages to Add

Install the following packages with the PyCharm Package Manager. You will need to do this for every project.

```
circuitpython-stubs
```
```
adafruit-circuitpython-circuitplayground
```
```
adafruit-circuitpython-hid
```
```
adafruit-circuitpython-lis3dh
```
```
adafruit-circuitpython-thermistor
```
```
adafruit-circuitpython-neopixel
```

### Finding a COM Port

To find which COM port your Circuit Playground Express is plugged into, run the following command in your terminal:

```
Get-CimInstance Win32_PnPEntity | Where-Object { $_.Name -like '*USB* (COM*' } | Select-Object -ExpandProperty Name
```

## Basic Premise

Each capacitive touch pad will represent one musical note. Touching the pads in order should play the notes of a musical scale from low to high.

Whenever a note is played, the Circuit Playground's NeoPixels should light up using the color assigned to that note. When the note finishes playing, the NeoPixels should turn off again.

A list of frequency values and their corresponding notes can be found [here](https://www.seventhstring.com/resources/notefrequencies.html).

For just the basic notes you can also use the chart below:

|Note|Frequency|
|:---:|:---:|
|C|523|
|D|587|
|E|659|
|F|699|
|G|784|
|A|880|
|B|988|
|C|1047|

## Basic File Structure

Your starter folder will contain:

```text
basic/
└── code.py
```

`code.py` should be copied to the Circuit Playground Express to run the instrument.

## Basic Requirements

* [ ] Use all seven capacitive touch pads as playable notes.
* [ ] Assign the touch pads in order to the notes `C`, `D`, `E`, `F`, `G`, `A`, and `B`, so moving through the pads in order plays an ascending musical scale.
* [ ] Give each note an appropriate tone frequency so the seven pads sound like an ordered musical scale.
* [ ] Detect when a capacitive touch pad is touched and play the note assigned to that pad.
* [ ] Assign each note its own consistent NeoPixel color.
* [ ] While a note is playing, light all ten NeoPixels using that note's assigned color.
* [ ] When the note finishes playing, stop the tone and turn all NeoPixels off.
* [ ] Allow the instrument to continue responding to touch pads so that different notes can be played repeatedly.

> Fully completing the Basic Requirements earns **16/20 marks, or 80%**.

## Basic Assessment — 16 Marks

| Assessment Item | Criteria | Marks |
|---|---|---:|
| Capacitive Touch Input | Correctly detects all seven capacitive touch pads and associates each with a note. | 3 |
| Musical Scale | Assigns the pads to an ordered `C` through `B` scale using appropriate tone frequencies. | 3 |
| Tone Playback | Correctly plays the associated tone when each touch pad is pressed and stops the tone afterward. | 3 |
| Note Colors | Gives each note a consistent associated NeoPixel color. | 2 |
| NeoPixel Feedback | Lights all NeoPixels while a note is playing and turns them off when the note finishes. | 3 |
| Continuous Instrument Operation | Allows notes to be played repeatedly without restarting the program. | 2 |
|  | **Total** | **16** |

## Advanced Premise

Extend your Basic musical instrument by adding a **recording and playback system**.

The instrument must be able to record the notes played by the user in the exact order they are played. The recorded sequence can then be played back using **Button B**.

**Button A** controls recording:

- Press Button A once to begin recording.
- Press Button A again to stop recording.
- While recording, the red LED should light up to indicate the Circuit Playground is in recording mode.
- Starting a new recording always deletes the previous recording and begins with an empty sequence.

The recording only needs to store the **order of the notes**. You do not need to record the amount of time between notes or how long each note was originally held.

**Button B** controls playback:

- Pressing Button B begins playback of the recorded notes.
- No other input should be accepted when playback is occurring.
- To indicate successful playback, NeoPixel 0 should light up green (`(0, 255, 0)`). The other NeoPixels (`1`-`9`) should still light up the color of their specific note.
- When the playback ends, the Circuit Playground Express returns to its original state with the options of:
  - Creating a new recording
  - Playing notes by touching touch pads
  - Playing the recorded notes

## Advanced File Structure

Your starter folder will contain:

```text
advanced/
└── code.py
```

You can begin by copying your completed Basic instrument into this file.

## Advanced Requirements

* [ ] Create a list that stores the notes played while the instrument is recording.
* [ ] Pressing **Button A** while not recording must clear any previous recording, create a new empty sequence, and begin recording.
* [ ] Pressing **Button A** while recording must stop the recording and preserve the sequence that was recorded.
* [ ] While recording is active, turn on the Circuit Playground's built-in **red LED**. Turn it off immediately when recording stops.
* [ ] While recording, every capacitive touch note that is played must also be added to the recording list in the same order it was played.
* [ ] While recording is active, pressing **Button B must do nothing**.
* [ ] When recording is not active and a recorded sequence contains at least one note, pressing **Button B** must play the complete recorded sequence from beginning to end.
* [ ] If no notes have been recorded, Button B must not attempt to play a sequence or cause the program to crash.
* [ ] During playback, ignore all capacitive touch input and both buttons until the entire recorded sequence has finished.
* [ ] During playback, set **NeoPixel 0** to green `(0, 255, 0)` for the entire playback sequence.
* [ ] For each recorded note being played back, set **NeoPixels 1–9** to that note's normal assigned color.
* [ ] After each playback note, stop its tone before continuing to the next recorded note.
* [ ] When playback finishes, turn the NeoPixels off and return the instrument to its normal state.
* [ ] After playback, the user must again be able to play individual notes, start a new recording with Button A, or replay the existing recording with Button B.
* [ ] Use error handling and appropriate state checks so recording and playback do not cause the program to crash or enter an invalid state.

## Advanced Assessment — 4 Marks

| Assessment Item | Criteria | Marks |
|---|---|---:|
| Recording System | Button A correctly starts a new recording, clears an old recording, stores played notes in order, stops recording, and controls the red recording LED. | 1 |
| Playback Controls | Button B only begins playback when recording is inactive and a recorded sequence exists, and all other input is ignored during playback. | 1 |
| Playback Output | Plays the recorded notes in order while NeoPixel 0 remains green and NeoPixels 1–9 display each note's normal color. | 1 |
| State Management and Error Handling | Correctly returns to normal operation after recording or playback and prevents invalid states or expected errors from crashing the program. | 1 |
|  | **Total** | **4** |
