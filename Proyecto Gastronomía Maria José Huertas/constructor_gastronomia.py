import os, sqlite3

# 👇 1. PEGA LA RUTA DE LA CARPETA DONDE ESTÁS TRABAJANDO
ruta_maestra = r"C:\Users\kwdy\OneDrive\Documentos\Proyectos PowerBI\Proyecto Gastronomía Maria José Huertas" 

carpeta = os.path.join(ruta_maestra, "FoodTech_Costos")
os.makedirs(carpeta, exist_ok=True)

archivos = {
    "datos.py": "categorias = ['Proteina', 'Vegetal', 'Bebida', 'Carbohidrato']",
    "database.py": "import sqlite3\ndef conectar(): return sqlite3.connect('gastronomia.db')",
    "ingredientes.py": "class Ingrediente:\n  def __init__(self, h, m):\n    self.inflacion = ((m-h)/h)*100\n    self.alerta = 'ALERTA' if self.inflacion>20 else 'ESTABLE'\n    self.precio_venta = m * 1.35",
    "finanzas.py": "from database import conectar\nclass Finanzas:\n  @staticmethod\n  def guardar(ing, obj):\n    c = conectar()\n    c.execute('INSERT INTO costos (ingrediente, inflacion, precio_venta, alerta) VALUES (?,?,?,?)', (ing, obj.inflacion, obj.precio_venta, obj.alerta))\n    c.commit()",
    "main.py": "from ingredientes import Ingrediente\nfrom finanzas import Finanzas\ndef menu():\n  while True:\n    try:\n      i = input('Ingrediente (o salir): ')\n      if i=='salir': break\n      obj = Ingrediente(float(input('Historico: ')), float(input('Mercado: ')))\n      Finanzas.guardar(i, obj)\n      print(f'✅ Guardado. Inflación: {obj.inflacion:.1f}% ({obj.alerta})')\n    except ValueError: print('❌ Digite números válidos.')\nif __name__ == '__main__': menu()"
}

for nom, cont in archivos.items():
    with open(os.path.join(carpeta, nom), "w", encoding="utf-8") as f: f.write(cont.strip())

os.chdir(carpeta)
conn = sqlite3.connect('gastronomia.db')
conn.execute("CREATE TABLE IF NOT EXISTS costos (id INTEGER PRIMARY KEY, ingrediente TEXT, inflacion REAL, precio_venta REAL, alerta TEXT)")
datos_mock = [('Salmon', 15.0, 31725.0, 'ALERTA'), ('Pollo', 5.0, 10800.0, 'ESTABLE'), ('Quinoa', 25.0, 16875.0, 'ALERTA'), ('Tomate', 10.0, 3375.0, 'ESTABLE'), ('Aguacate', 30.0, 6750.0, 'ALERTA'), ('Lentejas', 2.0, 4050.0, 'ESTABLE'), ('Carne Molida', 18.0, 20250.0, 'ESTABLE'), ('Cebolla', 8.0, 2025.0, 'ESTABLE'), ('Aceite Oliva', 40.0, 47250.0, 'ALERTA'), ('Arroz Integral', 4.0, 4725.0, 'ESTABLE'), ('Almendras', 12.0, 24300.0, 'ESTABLE'), ('Atun', 22.0, 11475.0, 'ALERTA'), ('Espinaca', 5.0, 2700.0, 'ESTABLE'), ('Champiñones', 15.0, 8100.0, 'ESTABLE'), ('Ajo', 3.0, 1350.0, 'ESTABLE')]
conn.executemany("INSERT INTO costos (ingrediente, inflacion, precio_venta, alerta) VALUES (?,?,?,?)", datos_mock)
conn.commit(); conn.close()
print(f"✅ ¡ÉXITO! Proyecto FoodTech actualizado en: {carpeta}")