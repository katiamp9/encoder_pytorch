from flask import Flask, request, jsonify
import torch
import torch.nn as nn

app = Flask(__name__)

# Debemos definir la arquitectura exacta para poder cargar los pesos
class Autoencoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.encoder = nn.Sequential(nn.Linear(3,2), nn.Sigmoid())
        self.decoder = nn.Sequential(nn.Linear(2,3), nn.Sigmoid())
    def forward(self, x):
        return self.decoder(self.encoder(x))

# Cargar el modelo
model = Autoencoder()
model.load_state_dict(torch.load('autoencoder_pytorch.pth'))
model.eval() # Modo evaluación

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json['instances']
    input_tensor = torch.tensor(data).float()
    with torch.no_grad():
        prediction = model(input_tensor)
    return jsonify({'predictions': prediction.tolist()})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)