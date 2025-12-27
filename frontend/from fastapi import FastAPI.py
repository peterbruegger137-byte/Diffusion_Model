from fastapi import FastAPI
from diffusers import StableDiffusionPipeline
import torch
import os

app = FastAPI()

# GPU ID wird über Umgebungsvariable gesetzt (0, 1, 2 oder 3)
gpu_id = int(os.getenv("GPU_ID", 0))
device = f"cuda:{gpu_id}"

# Modell laden und auf die spezifische GPU schieben
pipe = StableDiffusionPipeline.from_pretrained("runwayml/stable-diffusion-v1-5", torch_dtype=torch.float16)
pipe.to(device)

@app.get("/generate")
def generate(prompt: str):
    image = pipe(prompt).images[0]
    # Speichern oder als Base64 zurückgeben
    path = f"output_gpu_{gpu_id}.png"
    image.save(path)
    return {"gpu": gpu_id, "status": "done", "path": path}