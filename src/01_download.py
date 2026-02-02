import os
import kagglehub

path = kagglehub.dataset_download("ihelon/coffee-sales")
print("Dataset descargado en:", path)

print("\nArchivos en la carpeta:")
for f in os.listdir(path):
    print(" -", f)
