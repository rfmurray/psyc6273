from torch.utils.data import DataLoader
from datasets import ImageSet

dataset = ImageSet('images/*.png')
loader = DataLoader(dataset, batch_size=10, shuffle=True)

for im in loader:
    print(im.shape)

