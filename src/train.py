from src.model import TempPredictor
import torch.nn as nn
import torch.optim as optim
import torch

def train(X, y, mean, std):

    model = TempPredictor(input_size = X.shape[1])

    criterion = nn.MSELoss()
    optimizer = optim.Adam(model.parameters(), lr=0.01)

    for epoch in range(200):

        pred = model(X).squeeze()

        loss = criterion(pred, y)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        if epoch % 20 == 0:
            print(f"Epoch {epoch} - Loss: {loss.item()}")

    torch.save({
    "model_state": model.state_dict(),
    "mean": mean,
    "std": std
    }, "./model/modelo_completo.pth")
