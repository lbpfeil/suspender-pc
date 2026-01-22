# Suspender PC

Aplicativo simples para agendar a suspensão do computador Windows.

## Uso

1. Execute `Suspender PC.exe`
2. Escolha o tempo: 5 min, 10 min, 30 min, 1h ou 3h
3. O contador inicia automaticamente
4. Feche a janela para cancelar

## Gerar o executável

Requisitos: Python 3

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "Suspender PC" suspender.py
```

O executável será gerado em `dist/Suspender PC.exe`

## Requisitos para usar o .exe

- Windows 64-bit (10 ou 11)
- Não precisa de Python instalado
