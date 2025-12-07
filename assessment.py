import py5
import py5_tools
import random


py5_tools.processing.download_library("Sound")

from processing.sound import SoundFile
from processing.sound import Amplitude

from processing.sound import SinOsc

osc = SinOsc(py5.get_current_sketch())

soundfile = None
waveform = None
amplitude = None
no_stab = "no stab.jpg"
thumb_2_stab = "thumb 2 stab.jpg"
stab_23 = "23 stab.jpg"
stab_34 = "34 stab.jpg"
stab_45 = "45 stab.jpg"
stab_5 = "5 stab.jpg"
thumb_stab = "thumb stab.jpg"

stab_order = []

even_click = False

amplitude = None

# capitals are sharps
D = 311.13
f = 349.23
g = 392.00
G = 415.30
A = 466.16

transcript = [G, G, f, D, G, G, D ,G ,G, A, G, g, D, D, g, g, f, D, g, g, f, D, g, g, f, g, G]
#   g# g# f d# g# g#      i have all my fingers
#   d# g# g# ^a# g# g     the knife goes chop chop chop
#   d# d# g g f d# g g f d#        all the same that i play this game
#   g g f g g#     until my fingers fall of
 
n = 0
note = 0

current_finger = 0

#how do i want this to work.   each time the key is pressed, it plays the specified note, and then sets the note variable to the next note
# so its an i loop,  there are 27 notes in the song   
#remember how i works.   by creating the i loop, it creates the variable i, runs the code subbing i for the current number and then once resolved runs the code with i as the next number
# i can set i to grab the notes from the transcript, but i dont know how to make the notes play exactly
# wait, does i range need to be before or after key press, i can probably just make it easier on myself and go Kye pressed > play note X > X = X+1

#if py5.key == ' ':
#   for i in range 27
#       note = transcript(i)

#if py5.key == ' ':
#   note == transcript(x)
#   play note
#   if note => 26:
#       note == note + 1
#   if note =< 27:
#       note == 0

pressed = False
sound_file = None

def setup():
    global sound_file, no_stab, stab_23, stab_34, stab_45, stab_5, thumb_2_stab, thumb_stab, stab_order
    py5.size(2000, 964)
    sound_file = SoundFile(py5.get_current_sketch(), "Bishops nerve-wracking KN.mp3")
    no_stab = py5.load_image("no stab.jpg")
    stab_5 = py5.load_image("5 stab.jpg")
    stab_23 = py5.load_image("23 stab.jpg")
    stab_34 = py5.load_image("34 stab.jpg")
    stab_45 = py5.load_image("45 stab.jpg")
    thumb_stab = py5.load_image("thumb stab.jpg")
    thumb_2_stab = py5.load_image("thumb 2 stab.jpg")
    stab_order = [thumb_2_stab, stab_23, stab_34, stab_45, stab_5]

def draw():
    global n, no_stab, even_click, stab_order, current_finger, thumb_2_stab
    py5.background(255)
    py5.image(no_stab, 0, 0, 2000, 964)
    py5.fill(0)
    py5.text("Press SPACE to play the knife game song", py5.width/2, py5.height/2)
    n += 0.


def key_pressed():
    global pressed, sound_file, osc, transcript, note, amplitude, volume, no_stab, thumb_stab, stab_order, current_finger, even_click
    if py5.key == ' ':
        osc.freq(transcript[note])
        print (transcript[note])
        osc.play()
        note = note + 1
        if note >= len(transcript):
            note = 0
        print("mouse pressed")
        pressed = True
        sound_file.play()
        volume = random.random()   #volume change to avoid audio burnout
        if volume <.25:
            volume =.25
        sound_file.amp(volume) 
        if even_click is True:
            py5.image(stab_order[current_finger], 0, 0, 2000, 964)
            even_click = False
            current_finger = current_finger + 1
            if current_finger >= len(stab_order):
                current_finger = 0
        elif even_click is False:
            py5.image(thumb_stab, 0, 0, 2000, 964)
            even_click = True
        
        
def key_released():
    global osc, pressed, even_click
    if py5.key == ' ':
        osc.stop()
    if py5.key == 'c':
        exit()
    print("mouse released")
    pressed = False





py5.run_sketch()

print("dont forget ctrl c")

#next to do
#rand pitch the knife thump to avoid soundbyte burnout
#lower the volume of the knife thump
#apply set of pictures of the knife game song







#sound.set_volume(0.5)
#sound.play()