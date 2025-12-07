from django.db import models

# Create your models here.

from django.db import models

class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"


class Producto(models.Model):
    nombre = models.CharField(max_length=200)
    precio = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nombre


class Pedido(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('entregado', 'Entregado'),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)

    fecha_entrega = models.DateField()

    adelanto = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    pagado = models.BooleanField(default=False)

    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')

    creado = models.DateTimeField(auto_now_add=True)
    
    delivery = models.BooleanField(default=False)

    def total(self):
        return self.producto.precio * self.cantidad

    def saldo_pendiente(self):
        return self.total() - self.adelanto

    def __str__(self):
        return f"Pedido #{self.id} - {self.cliente}"
