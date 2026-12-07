import numpy as np
import matplotlib.pyplot as plt
from psychopy import visual, core

# check for dropped frames in a simple use of win.flip()

win = visual.Window()

timer = core.Clock()
times = []

# check times after many frames
for _ in range(600):
    win.flip()
    times.append(timer.getTime())

win.close()

# see how much time elapses between frames
times = np.array(times)
dtimes = np.diff(times)
print(dtimes)

plt.hist(dtimes)
plt.xlim(0,1.1*dtimes.max())
plt.xlabel('frame duration (s)')
plt.ylabel('count')
plt.show()
