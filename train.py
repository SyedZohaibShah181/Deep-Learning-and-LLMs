# Name: Syed Zohaib Shah    Roll no: PSEB-2026-010729    Date: 2026-12-11
import torch
from torch import nn
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

LEARNING_RATE = 0.001  # the only line you change in task A3
torch.manual_seed(42)

digits = load_digits()
X = torch.tensor(digits.data / 16.0, dtype=torch.float32)
y = torch.tensor(digits.target, dtype=torch.long)

X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

guess = torch.bincount(y_train).argmax()
print("Baseline accuracy:", round((y_val == guess).float().mean().item(), 3))

model = nn.Sequential(nn.Linear(64, 128), nn.ReLU(), nn.Linear(128, 10))
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE)

train_losses, val_losses = [], []
for epoch in range(30):
    model.train()
    order = torch.randperm(len(X_train))
    total = 0.0
    for i in range(0, len(X_train), 32):
        batch = order[i:i + 32]
        loss = loss_fn(model(X_train[batch]), y_train[batch])
        # Reset gradients from the previous step so they do not add up across batches.
        optimizer.zero_grad()
        # Compute how much each weight contributed to this batch's error (backpropagation).
        loss.backward()
        # Adjust the model weights slightly in the opposite direction of the gradient.
        optimizer.step()
        total += loss.item() * len(batch)

    model.eval()
    with torch.no_grad():
        output = model(X_val)
        val_loss = loss_fn(output, y_val).item()
        accuracy = (output.argmax(1) == y_val).float().mean().item()

    train_losses.append(total / len(X_train))
    val_losses.append(val_loss)
    print(
        f"epoch {epoch + 1}: train loss {train_losses[-1]:.3f}, "
        f"val loss {val_loss:.3f}, val accuracy {accuracy:.3f}"
    )

plt.plot(train_losses, label="train")
plt.plot(val_losses, label="validation")
plt.xlabel("epoch")
plt.ylabel("loss")
plt.legend()
plt.savefig("curves.png")
