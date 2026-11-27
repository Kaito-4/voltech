from django.contrib import admin

from .models import (
    ComentarioProducto,
    Compra,
    DetalleCompra,
    Perfil,
    Producto,
    ejemplo,
    empleado,
)

admin.site.register(ejemplo)
admin.site.register(empleado)
admin.site.register(Perfil)
admin.site.register(Producto)
admin.site.register(Compra)
admin.site.register(DetalleCompra)
admin.site.register(ComentarioProducto)
