@echo off
echo Instalando PyInstaller (se necessario)...
pip install pyinstaller

echo.
echo Criando executavel...
pyinstaller --onefile --windowed --name "Suspender PC" suspender.py

echo.
echo Pronto! O executavel esta em: dist\Suspender PC.exe
pause
