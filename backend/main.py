from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from model_loader import load_model, predict
from utils.preprocess import preprocess_image
from utils.gatekeeper import is_plant
import uvicorn
import contextlib

# Global variables to store model and class names
model = None
class_names = None

@contextlib.asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    global model, class_names
    print("Loading model...")
    model, class_names = load_model()
    print("Model loaded successfully!")
    yield
    # Shutdown logic (if any)
    print("Shutting down...")

app = FastAPI(title="Plant Disease Detector API", lifespan=lifespan)

# Enable CORS for the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/predict")
async def predict_api(file: UploadFile = File(...)):
    if not file.filename.lower().endswith((".jpg", ".jpeg", ".png")):
        raise HTTPException(status_code=400, detail="Invalid image format. Please upload JPG, JPEG, or PNG.")
    
    try:
        image_bytes = await file.read()
        tensor = preprocess_image(image_bytes)
        
        # Step 1: Pass through Gatekeeper Model
        if not is_plant(tensor):
            raise HTTPException(
                status_code=400, 
                detail="This doesn't look like a plant or leaf! Please upload a valid image."
            )
        
        # Step 2: Main Model Prediction
        # model and class_names are loaded at startup
        predictions = predict(model, class_names, tensor)
        
        # Check confidence threshold to filter out highly uncertain plant-like images
        if predictions and predictions[0]["confidence"] < 0.60:
            raise HTTPException(
                status_code=400, 
                detail="Unrecognized image. Please upload a clear picture of a plant leaf."
            )
            
        return {"predictions": predictions}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
