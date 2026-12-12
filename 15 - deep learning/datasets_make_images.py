import torch
from torchvision.io import write_png

for i in range(100):
    fname = f'image{i:03d}.png'
    print(fname)
    im = torch.randint(0, 256, (3, 64, 64), dtype=torch.uint8)
    write_png(im, fname)

