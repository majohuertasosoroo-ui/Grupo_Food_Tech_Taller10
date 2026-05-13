from database import conectar
class Finanzas:
  @staticmethod
  def guardar(ing, obj):
    c = conectar()
    c.execute('INSERT INTO costos (ingrediente, inflacion, precio_venta, alerta) VALUES (?,?,?,?)', (ing, obj.inflacion, obj.precio_venta, obj.alerta))
    c.commit()