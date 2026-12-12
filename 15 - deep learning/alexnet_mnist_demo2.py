import torch
from torch.utils.data import DataLoader
from torchvision import datasets, models, transforms
import itertools
from networks import AlexNet

# see whether a gpu is available
device = 'cuda:0' if torch.cuda.is_available() else 'cpu'

# create an object that will put MNIST images into the required format
preprocess = transforms.Compose([
    transforms.Resize(224),    # resize images to 224 x 224 pixels
    transforms.ToTensor(),     # convert images to tensors
    transforms.Lambda(lambda x: x.repeat(3, 1, 1))])  # convert to three-channel images (RGB)

# create a DataSet object that provides the training and validation subsets of the MNIST dataset
tdata = datasets.MNIST(root='./data', train=True,  download=True, transform=preprocess)
vdata = datasets.MNIST(root='./data', train=False, download=True, transform=preprocess)

# create DataLoader objects that load images in random batches
tloader = DataLoader(tdata, batch_size=64, shuffle=True)
vloader = itertools.cycle(DataLoader(vdata, batch_size=64, shuffle=True)) # cycle() keeps the iterator from running out of data

# create an untrained AlexNet network; we use num_classes=10 because MNIST has ten categories
model = models.alexnet(num_classes=10, weights=None)  # use the version available in pytorch
# model = AlexNet(num_classes=10)                       # use the version we wrote ourselves

model.to(device)  # transfer to gpu
model.train()     # put into training mode

criterion = torch.nn.CrossEntropyLoss()            # cross-entropy loss function
optimizer = torch.optim.Adam(model.parameters())   # adam version of stochastic gradient descent

def pcorrect(labels, output):
    output_labels = output.argmax(dim=1)           # find categories with highest probability
    return (output_labels==labels).float().mean()  # proportion correct

# run through the training data many times
for epoch in range(100):

    # get batches of images and labels
    for batch, (timages, tlabels) in enumerate(tloader):

        timages = timages.to(device) # transfer to gpu
        tlabels = tlabels.to(device)

        # forward pass
        toutput = model.forward(timages)     # get the network's output for this batch
        loss = criterion(toutput, tlabels)   # calculate the loss

        # backward pass
        optimizer.zero_grad()
        loss.backward()

        # adjust the network weights
        optimizer.step()

        # check performance on training and validation data
        if batch % 20 == 0:

            # training data
            pcorrect_train = pcorrect(tlabels, toutput)

            # validation data
            model.eval()  # put network into evaluation mode for validation data
            vimages, vlabels = next(iter(vloader))
            voutput = model.forward(vimages.to(device))
            pcorrect_val = pcorrect(vlabels.to(device), voutput)
            model.train()
 
            print(f'{epoch}, {batch}, {pcorrect_train:.3f}, {pcorrect_val:.3f}')

    # save weights at end of each epoch
    torch.save(model.state_dict(), 'weights.pt')

