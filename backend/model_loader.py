import torch
import torch.nn as nn
from torchvision import models
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def load_model():
    with open(os.path.join(BASE_DIR, "models", "class_names.json")) as f:
        class_names = json.load(f)
        
    model = models.efficientnet_b4(weights=None)
    model.classifier = nn.Sequential(
        nn.Dropout(p=0.4),
        nn.Linear(model.classifier[1].in_features, 512),
        nn.ReLU(),
        nn.Dropout(p=0.3),
        nn.Linear(512, len(class_names))
    )
    
    model.load_state_dict(torch.load(
        os.path.join(BASE_DIR, "models", "final_best.pth"),
        map_location="cpu"
    ))
    model.eval()
    
    return model, class_names

def predict(model, class_names, tensor):
    with torch.no_grad():
        output = model(tensor)
        probs = torch.softmax(output, dim=1)
        top3 = torch.topk(probs, 3)
        
    results = []
    for i in range(3):
        idx = top3.indices[0][i].item()
        prob = top3.values[0][i].item()
        label = class_names[idx].replace("___", " - ").replace("_", " ")
        results.append({
            "label": label,
            "confidence": float(prob)
        })
        
    return results
