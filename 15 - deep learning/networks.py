import torch
import torch.nn as nn

class AlexNet(nn.Module):

    def __init__(self, num_classes: int = 1000) -> None:

        super().__init__()

        self.features = nn.Sequential(

            # convolutional layer 1
            nn.Conv2d(3, 64, kernel_size=11, stride=4, padding=2),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(kernel_size=3, stride=2),

            # convolutional layer 2
            nn.Conv2d(64, 192, kernel_size=5, padding=2),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(kernel_size=3, stride=2),

            # convolutional layer 3
            nn.Conv2d(192, 384, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),

            # convolutional layer 4
            nn.Conv2d(384, 256, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),

            # convolutional layer 5
            nn.Conv2d(256, 256, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(kernel_size=3, stride=2),
        )

        self.avgpool = nn.AdaptiveAvgPool2d((6, 6))

        self.classifier = nn.Sequential(

            # fully connected layer 1
            nn.Linear(256 * 6 * 6, 4096),
            nn.ReLU(inplace=True),

            # fully connected layer 2
            nn.Linear(4096, 4096),
            nn.ReLU(inplace=True),

            # fully connected layer 3
            nn.Linear(4096, num_classes),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        x = self.features(x)     # apply convolutional layers 1-5
        x = self.avgpool(x)      # apply average pool operation
        x = torch.flatten(x, 1)  # convert to a 1D tensor
        x = self.classifier(x)   # apply fully connected layers 1-3
        return x

