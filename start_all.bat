@echo off
:: Navigiere in den Ordner, wo die worker.py liegt
cd /d "C:\Users\Peter\Diffusion\gpu-workers"

:: Starte die 4 Worker in neuen Fenstern
start "GPU_0" cmd /k "set GPU_ID=0 && python worker.py"
start "GPU_1" cmd /k "set GPU_ID=1 && python worker.py"
start "GPU_2" cmd /k "set GPU_ID=2 && python worker.py"
start "GPU_3" cmd /k "set GPU_ID=3 && python worker.py"

echo 4 Worker gestartet. Bitte Fenster offen lassen!