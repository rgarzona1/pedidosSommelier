from django import forms
from .models import Cliente, Pedido, Producto

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ["nombre", "apellido", "telefono"]
        widgets = {
            "telefono": forms.TextInput(attrs={"placeholder": "+56 9 ..."})
        }


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = "__all__"

class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ["producto", "cantidad", "fecha_entrega", "adelanto", "pagado", "estado", "delivery"]
        widgets = {
            "fecha_entrega": forms.DateInput(attrs={"type": "date"})
        }
