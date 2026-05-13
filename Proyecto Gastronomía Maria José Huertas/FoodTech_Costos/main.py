from ingredientes import Ingrediente
from finanzas import Finanzas
def menu():
  while True:
    try:
      i = input('Ingrediente (o salir): ')
      if i=='salir': break
      obj = Ingrediente(float(input('Historico: ')), float(input('Mercado: ')))
      Finanzas.guardar(i, obj)
      print(f'✅ Guardado. Inflación: {obj.inflacion:.1f}% ({obj.alerta})')
    except ValueError: print('❌ Digite números válidos.')
if __name__ == '__main__': menu()