import torch
from torchvision.models import resnet18, ResNet18_Weights

# Load ResNet18 Gatekeeper with modern weights API
weights = ResNet18_Weights.DEFAULT
gatekeeper = resnet18(weights=weights)
gatekeeper.eval()

# Extract ImageNet categories
categories = weights.meta["categories"]

def is_plant(image_tensor):
    """
    Checks if the image is broadly related to plants using ResNet18.
    The image_tensor is assumed to be normalized using standard ImageNet transforms.
    """
    with torch.no_grad():
        outputs = gatekeeper(image_tensor)
        probs = torch.nn.functional.softmax(outputs, dim=1)
        top_prob, top_idx = torch.max(probs, 1)

    predicted_label = categories[top_idx.item()]
    
    # Define keywords that indicate the image is a plant or leaf
    plant_keywords = [
        "leaf", "plant", "tree", "flower", "fruit", "vegetable", 
        "pot", "vase", "daisy", "rose", "strawberry", "lemon", 
        "apple", "orange", "corn", "broccoli", "cabbage", "grass"
    ]

    return any(word in predicted_label.lower() for word in plant_keywords)
