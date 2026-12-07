import numpy as np
import matplotlib.pyplot as plt
from psychopy import visual, event, core
from psychopy.hardware import keyboard
import move

# check for dropped frames on one trial of an interactive experiment

win = visual.Window(units='pix')
targetdot = visual.Circle(win=win, fillColor='red', radius=25)
line = visual.Line(win=win, start=(-10, 0), end=(10,0), lineWidth=5, color='white')
kb = keyboard.Keyboard()
mouse = event.Mouse(visible=False, newPos=[0,0])
kb = keyboard.Keyboard()
timer = core.Clock()

move.init()
times = []

while timer.getTime() < 10:

    keys = kb.getKeys(keyList=['q'])
    if 'q' in keys: break

    time = timer.getTime()
    targetx, targety = move.getPos(time)
    targetdot.setPos((targetx, targety))
    targetdot.draw()

    mousex, mousey = mouse.getPos()
    line.setPos((mousex, mousey))
    line.ori = 0
    line.draw()
    line.ori = 90
    line.draw()
    win.flip()
    times.append(timer.getTime())

win.close()

# check frame durations
times = np.array(times)
dtimes = np.diff(times)

plt.hist(dtimes)
plt.xlim(0,1.1*dtimes.max())
plt.show()
