class Ingrediente:
  def __init__(self, h, m):
    self.inflacion = ((m-h)/h)*100
    self.alerta = 'ALERTA' if self.inflacion>20 else 'ESTABLE'
    self.precio_venta = m * 1.35