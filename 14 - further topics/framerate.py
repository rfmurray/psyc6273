import numpy as np
import matplotlib.pyplot as plt
from psychopy import visual, core

# find a display's frame rate

waitframes = 60
waittimes = []

win = visual.Window()
timer = core.Clock()

# measure frame rate ten times
for _ in range(10):

    # measure time taken for <waitframes> frames
    win.flip()
    t1 = timer.getTime()
    for i in range(waitframes):
        win.flip()
    t2 = timer.getTime()
    waittimes.append(t2-t1)

win.close()

# show wait times
waittimes = np.array(waittimes)
print(f'{waittimes = }')

# find frame rates
framerate = waitframes / waittimes
print(f'{framerate = }')
print(f'{framerate.mean() = }')

plt.hist(framerate)
plt.show()

# also see win.getActualFrameRate(), win.fps()
