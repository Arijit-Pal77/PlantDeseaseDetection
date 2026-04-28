# 🌿 Plant Disease Detector: Project Details

## 📖 Overview
This project is an end-to-end, full-stack Machine Learning application designed to accurately detect and classify plant diseases from leaf images. The application utilizes a state-of-the-art Deep Learning model served via a high-performance backend, connected to a premium, interactive frontend.

---

## 🧠 Machine Learning Details

### The Model
*   **Architecture**: `EfficientNet-B4`
*   **Framework**: PyTorch (`torch`, `torchvision`)
*   **Custom Classifier Head**: 
    *   Dropout (p=0.4)
    *   Linear Layer (to 512 neurons)
    *   ReLU Activation
    *   Dropout (p=0.3)
    *   Linear Output Layer (38 classes)
*   **Performance / Accuracy**: **99.28%**

### The Dataset
*   **Dataset Name**: **PlantVillage Dataset**
*   **Total Classes**: **38 Classes** (Includes 14 different crop species and 26 different diseases, plus healthy leaves).
*   **Crop Varieties Included**: Apple, Blueberry, Cherry, Corn (Maize), Grape, Orange, Peach, Bell Pepper, Potato, Raspberry, Soybean, Squash, Strawberry, and Tomato.

### Data Preprocessing
Images are strictly transformed to match the EfficientNet-B4 training requirements:
*   **Resize**: 224x224 pixels
*   **Normalization**: 
    *   Mean: `[0.485, 0.456, 0.406]`
    *   Standard Deviation: `[0.229, 0.224, 0.225]`

### 🛡️ The Gatekeeper Model (Out-of-Distribution Rejection)
To make the application robust against invalid inputs (e.g., users uploading pictures of dogs or cars), a secondary model is used.
*   **Model**: `ResNet18` (Pretrained on ImageNet)
*   **Function**: Acts as a gatekeeper. It quickly scans the uploaded image. If the image is not broadly classified as a "leaf", "plant", "tree", "flower", or similar object, it instantly rejects the input, preventing the main EfficientNet model from hallucinating a disease on a non-plant image.

---

## 📊 Exploratory Data Analysis (EDA) Details
*(You mentioned you have EDA details! You can paste your specific charts, data distributions, class imbalance strategies, or augmentation techniques here.)*

*   **Total Images Processed**: [Insert Total]
*   **Training/Validation Split**: [e.g., 80% / 20%]
*   **Data Augmentations Applied**: [e.g., Random Rotation, Horizontal Flip, Color Jitter]

---

## ⚙️ System Architecture

### Backend (API Layer)
*   **Framework**: **FastAPI** (Python)
*   **Server**: Uvicorn
*   **Features**:
    *   Loads PyTorch models asynchronously at startup (`@app.on_event("startup")`) to ensure lightning-fast inference with zero load-time per request.
    *   Implements `CORSMiddleware` for secure cross-origin communication.
    *   Strict error handling and input validation.

### Frontend (UI Layer)
*   **Framework**: **React + TypeScript**
*   **Build Tool**: **Vite**
*   **Design Language**: Custom **Glassmorphism** UI (Vanilla CSS)
*   **Features**:
    *   Drag-and-Drop upload box with instant file preview.
    *   Animated loaders and dynamic Progress Bars showing confidence levels for the Top-3 predictions.
    *   Fully responsive layout.

---

## 🚀 How to Run

1.  **Start the Backend**:
    ```bash
    cd backend
    pip install -r requirements.txt
    python -m uvicorn main:app --reload
    ```
2.  **Start the Frontend**:
    ```bash
    cd frontend
    npm install
    npm run dev
    ```
3.  Open `http://localhost:5173` in your browser.
