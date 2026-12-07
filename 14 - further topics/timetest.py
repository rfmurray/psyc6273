import numpy as np
import matplotlib.pyplot as plt
from psychopy import visual, core

# compare two methods of showing a stimulus for a specified time

win = visual.Window()
timer = core.Clock()

framerate = 60  # fps
waitframes = 15
waittime = waitframes/framerate  # seconds

coretimes = []
fliptimes = []

# make 20 measurements
for i in range(20):

    # check display time with core.wait()
    pass # draw stimulus here
    win.flip()
    t1 = timer.getTime()
    core.wait(waittime)
    pass # clear screen here
    win.flip()  # notice that the display time will be slightly off due to this flip, if nothing else
    t2 = timer.getTime()
    coretimes.append(t2-t1)

    # check display time with win.flip()
    pass # draw stimulus here
    win.flip()
    t1 = timer.getTime()
    for frame in range(waitframes):
        if frame<waitframes-1:
            pass # draw stimulus here
        else:
            pass # clear screen here
        win.flip()
    t2 = timer.getTime()
    fliptimes.append(t2-t1)

win.close()

for i, times in enumerate([coretimes, fliptimes]):

    print(times)

    # histogram display times on a coarse timescale
    # e.g., so that we can check for dropped frames
    plt.subplot(2,2,i+1)
    plt.hist(times, bins=np.linspace(0,2*waittime,20))
    plt.plot([waittime,waittime],plt.ylim(),'r-')
    plt.title('core.wait()' if i==0 else 'win.flip()')
    if i==0: plt.ylabel('count')

    # histogram display times on a fine timescale
    # e.g., so that we can see how consistent stimulus durations are
    plt.subplot(2,2,i+3)
    bins = np.linspace(0.9*waittime,1.1*waittime,20)
    plt.hist(times, bins=bins)
    plt.plot([waittime,waittime],plt.ylim(),'r-')
    plt.xlim(bins[0], bins[-1])
    plt.xlabel('display time (s)')
    if i==0: plt.ylabel('count')

plt.show()
