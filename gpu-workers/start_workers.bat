@echo off
title Multi-GPU Worker Starter
:: Pfad zu deiner Conda-Aktivierung (bitte ggf. anpassen)
call conda activate diffusion_4gpu

echo Starte GPU Worker 0 auf Port 8000...
start "GPU_0" cmd /k "set GPU_ID=0 && python worker.py"

echo Starte GPU Worker 1 auf Port 8001...
start "GPU_1" cmd /k "set GPU_ID=1 && python worker.py"

echo Starte GPU Worker 2 auf Port 8002...
start "GPU_2" cmd /k "set GPU_ID=2 && python worker.py"

echo Starte GPU Worker 3 auf Port 8003...
start "GPU_3" cmd /k "set GPU_ID=3 && python worker.py"

echo Alle Worker wurden initiiert.
pause