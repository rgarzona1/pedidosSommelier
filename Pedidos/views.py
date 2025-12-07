from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente, Producto, Pedido
from .forms import ClienteForm, ProductoForm, PedidoForm

# ==========================
# CLIENTES
# ==========================

def lista_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'clientes/lista.html', {"clientes": clientes})


def crear_cliente(request):
    form = ClienteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_clientes')
    return render(request, 'clientes/form.html', {"form": form})


def editar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    form = ClienteForm(request.POST or None, instance=cliente)
    if form.is_valid():
        form.save()
        return redirect('lista_clientes')
    return render(request, 'clientes/formEditar.html', {"form": form})


def eliminar_cliente(request, id):
    cliente = get_object_or_404(Cliente, id=id)
    cliente.delete()
    return redirect('lista_clientes')


# ==========================
# PRODUCTOS 
# ==========================

def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'Productos/lista.html', {"productos": productos})


def crear_producto(request):
    form = ProductoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_productos')
    return render(request, 'Productos/form.html', {"form": form})


def editar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    form = ProductoForm(request.POST or None, instance=producto)
    if form.is_valid():
        form.save()
        return redirect('lista_productos')
    return render(request, 'Productos/formEditar.html', {"form": form})


def eliminar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    producto.delete()
    return redirect('lista_productos')


# ==========================
# PEDIDOS
# ==========================

def lista_pedidos(request):
    pedidos = Pedido.objects.all().order_by('-creado')
    return render(request, 'Pedidos/lista.html', {"pedidos": pedidos})


def crear_pedido(request):
    cliente_form = ClienteForm(request.POST or None)
    pedido_form = PedidoForm(request.POST or None)

    if cliente_form.is_valid() and pedido_form.is_valid():
        # Guardar cliente
        cliente = cliente_form.save()

        # Crear pedido pero sin guardar aún
        pedido = pedido_form.save(commit=False)
        pedido.cliente = cliente
        pedido.save()

        return redirect('lista_pedidos')

    context = {
        "cliente_form": cliente_form,
        "pedido_form": pedido_form
    }
    return render(request, 'Pedidos/form.html', context)



def editar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    form = PedidoForm(request.POST or None, instance=pedido)
    if form.is_valid():
        form.save()
        return redirect('lista_pedidos')
    return render(request, 'Pedidos/formEditar.html', {"form": form})


def eliminar_pedido(request, id):
    pedido = get_object_or_404(Pedido, id=id)
    pedido.delete()
    return redirect('lista_pedidos')
