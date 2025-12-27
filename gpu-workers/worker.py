from fastapi import FastAPI
from diffusers import StableDiffusionPipeline
import torch, os, uvicorn, base64
from io import BytesIO

app = FastAPI()
gpu_id = int(os.getenv("GPU_ID", 0))

# Modell auf die spezifische GPU laden
pipe = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5", torch_dtype=torch.float16)
pipe.to(f"cuda:{gpu_id}")

@app.get("/generate")
def generate(prompt: str):
    # Bild generieren
    image = pipe(prompt).images[0]
    
    # In Base64 umwandeln für die Datenbank
    buffered = BytesIO()
    image.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    
    return {"gpu": gpu_id, "image_base64": img_str}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000 + gpu_id)