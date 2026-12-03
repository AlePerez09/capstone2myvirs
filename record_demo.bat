@echo off
rem MyVIRS demo video runner for Windows. Press a key before each run.
cd /d "%~dp0"
python demo.py >nul 2>&1
cls & echo (Run 1: photosynthesis passage) & pause >nul
cls & echo $ python demo.py & python demo.py
echo. & pause >nul
cls & echo $ python demo.py --lesson earth-81 & python demo.py --lesson earth-81
echo. & pause >nul
cls & echo $ python demo.py "Volcanoes form where magma rises..."
python demo.py "Volcanoes form where magma rises through cracks in the crust. When pressure builds, the volcano erupts and lava flows down its sides. Over time the lava cools into igneous rock. Some volcanoes sit above hot spots, while most lie along plate boundaries where tectonic plates pull apart or collide."
echo. & pause >nul & cls
