from src.collect import get_weather
from src.db import create_db, insert_data
from src.preprocess import get_temperatures, create_dataset
from src.train import train
from src.model import TempPredictor
import sqlite3
import torch

days = 20
data = get_weather(days)
create_db()
insert_data(data["time"], data["temperature_2m"])


data = get_temperatures()
X, y = create_dataset(data[0:int(len(data)/2)], 24)

X = torch.tensor(X, dtype = torch.float32)
y = torch.tensor(y, dtype = torch.float32)

mean = X.mean()
std = X.std()

X = (X - mean) / std
y = (y - mean) / std


train(X, y, mean, std)
