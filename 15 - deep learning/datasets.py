import glob
import torch, torchvision

class ImageSet(torch.utils.data.Dataset):

    def __init__(self, files):
        self.filelist = glob.glob(files)
        self.filelist.sort()

    def __len__(self):
        return len(self.filelist)

    def __getitem__(self, idx):
        fname = self.filelist[idx]
        im = torchvision.io.read_image(fname, mode=torchvision.io.ImageReadMode.RGB)
        return im.float()/255

