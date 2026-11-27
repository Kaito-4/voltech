from decimal import Decimal, InvalidOperation
from io import BytesIO

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.db import IntegrityError, transaction
from django.db.models import Avg, Q
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

try:
    from .forms import crearform
except ImportError:
    crearform = None

from .models import (
    ComentarioProducto,
    Compra,
    DetalleCompra,
    Perfil,
    Producto,
    ejemplo,
    empleado,
)

MARCAS_VOLTTECH = [
    "Xiaomi",
    "Samsung",
    "Epson",
    "HP",
    "LG",
    "Kingston",
    "Sony",
    "Asus",
    "Logitech",
    "Anker",
]

SINONIMOS_BUSQUEDA = {
    "celular": ["celular", "smartphone", "galaxy", "redmi", "poco", "xiaomi"],
    "celulares": ["celular", "smartphone", "galaxy", "redmi", "poco", "xiaomi"],
    "smartphone": ["smartphone", "celular", "galaxy", "redmi", "poco"],
    "smartphones": ["smartphone", "celular", "galaxy", "redmi", "poco"],
    "laptop": ["laptop", "notebook", "victus", "omnibook"],
    "laptops": ["laptop", "notebook", "victus", "omnibook"],
    "cargador": ["cargador", "charger", "hypercharge", "power bank"],
    "cargadores": ["cargador", "charger", "hypercharge", "power bank"],
    "televisor": ["tv", "televisor", "pantalla", "oled", "uhd"],
    "televisores": ["tv", "televisor", "pantalla", "oled", "uhd"],
    "tv": ["tv", "televisor", "pantalla", "oled", "uhd"],
    "impresora": ["impresora", "ecotank", "smart tank", "multifuncional"],
    "impresoras": ["impresora", "ecotank", "smart tank", "multifuncional"],
}

IMAGENES_POR_CLAVE = [
    ("smart tank 580", "IMP.jpg"),
    ("580", "IMP.jpg"),
    ("cable", "Cable.webp"),
    ("powerline", "Cable.webp"),
    ("hub", "HUB.webp"),
    ("adaptador anker", "HUB.webp"),
    ("312 ace 2", "Cargador5.webp"),
    ("25w", "Cargador5.webp"),
    ("powerbank", "PowerBank3.jpg"),
    ("325", "PowerBank3.jpg"),
    ("webcam", "Camara.jpg"),
    ("c920s", "Camara.jpg"),
    ("diadema", "Audifonos.jpg"),
    ("g435", "Audifonos.jpg"),
    ("router", "Router.jpg"),
    ("rt-ax1800s", "Router.jpg"),
    ("tarjeta madre", "Tarjeta.jpg"),
    ("prime b550m-a", "Tarjeta.jpg"),
    ("teclado", "Teclado.jpg"),
    ("g413", "Teclado.jpg"),
    ("mouse", "Mouse6.webp"),
    ("m3 gen ii", "Mouse6.webp"),
    ("vivobook", "Laptops.jpg"),
    ("fury beast", "DSS.jpg"),
    ("ddr4", "DSS.jpg"),
    ("soundbar", "Barra.jpg"),
    ("barra de sonido", "Barra.jpg"),
    ("microondas", "Microondas.jpg"),
    ("micro", "Microondas.jpg"),
    ("usb", "USB.jpg"),
    ("datatraveler", "USB.jpg"),
    ("bocina", "Bocina.jpg"),
    ("xboom", "Bocina.jpg"),
    ("all-in-one", "PC1.jpg"),
    ("pc de escritorio", "PC1.jpg"),
    ("tinta", "Botella.jpg"),
    ("botella", "Botella.jpg"),
    ("proyector", "Proyectar.webp"),
    ("laptop hp 15.6", "Laptop2.jpg"),
    ("smart band 9 active", "xiaomiSm.jpg"),
    ("air fryer", "XiaomiS2.jpg"),
    ("s24 fe", "SamsungS24.jpg"),
    ("monitor", "Monitor.webp"),
    ("poco", "POCO.png"),
    ("redmi", "REDMI.png"),
    ("galaxy a55", "Samsung1.jpg"),
    ("tv a pro", "TV1.webp"),
    ("crystal uhd", "TV4.webp"),
    ("oled", "TV5.jpg"),
    ("tcl", "TV6.jpg"),
    ("l3250", "Impresora1.webp"),
    ("smart tank", "HP.png"),
    ("l5590", "epson.png"),
    ("l5290", "epson.png"),
    ("67w", "Cargador1.jpg"),
    ("nano ii", "Cargador2.jpg"),
    ("power bank", "Power1.jpg"),
    ("45w", "Cargador 3.jpg"),
    ("victus", "Laptop.jpg"),
    ("omnibook", "HP.jpg"),
    ("tuf", "Compu.jpg"),
    ("ssd", "SSD1.jpg"),
    ("audífono", "Audifono1.jpg"),
    ("audifono", "Audifono1.jpg"),
]

IMAGEN_POR_MARCA = {
    "xiaomi": "POCO.png",
    "samsung": "Samsung1.jpg",
    "epson": "Impresora1.webp",
    "hp": "Laptop.jpg",
    "lg": "TV5.jpg",
    "kingston": "SSD1.jpg",
    "sony": "Audifono1.jpg",
    "asus": "Compu.jpg",
    "logitech": "Mouse1.jpg",
    "anker": "Cargador2.jpg",
}


def _resolver_imagen_producto(nombre, marca=""):
    texto_nombre = (nombre or "").lower()
    for clave, archivo in IMAGENES_POR_CLAVE:
        if clave in texto_nombre:
            return archivo

    texto_marca = (marca or "").lower().strip()
    return IMAGEN_POR_MARCA.get(texto_marca, "")


def _limpiar_precio(valor):
    texto = str(valor or "0").replace("$", "").replace(",", "").strip()
    return Decimal(texto)


def apply(request, id):
    eje = get_object_or_404(ejemplo, id=id)
    return JsonResponse({"id": eje.id, "nombre": eje.nombre})


def inicio(request):
    query = (request.GET.get("q") or "").strip()
    categoria = (request.GET.get("categoria") or "").strip()
    productos_busqueda = None

    if query or categoria:
        qs = Producto.objects.all()
        if query:
            qs = qs.filter(
                Q(nombre__icontains=query)
                | Q(marca__icontains=query)
                | Q(descripcion__icontains=query)
            )
        if categoria:
            qs = qs.filter(descripcion__icontains=categoria)
        productos_busqueda = qs

    context = {
        "query": query,
        "categoria": categoria,
        "productos_busqueda": productos_busqueda,
    }
    return render(request, "inicio.html", context)


def catalogo_view(request, marca=None):
    marca_seleccionada = (marca or request.GET.get("marca") or "").strip()
    query = (request.GET.get("q") or "").strip()

    productos_bd = (
        Producto.objects.all()
        .order_by("id")
        .exclude(
            Q(nombre__icontains="Cargador Anker Nano II 65W GaN 3 Puertos")
            | Q(nombre__icontains="Cargador Samsung Super Fast 45W USB-C")
            | Q(nombre__icontains="Xiaomi 14 Leica Optics 512GB Snapdragon 8 Gen 3")
        )
    )

    if marca_seleccionada and marca_seleccionada.lower() != "todas":
        productos_bd = productos_bd.filter(marca__iexact=marca_seleccionada)

    if query:
        termino = query.lower().strip()
        terminos_clave = SINONIMOS_BUSQUEDA.get(termino)

        if not terminos_clave and termino.endswith("s") and len(termino) > 3:
            singular = termino[:-1]
            terminos_clave = SINONIMOS_BUSQUEDA.get(singular, [singular, termino])

        if terminos_clave:
            filtro_nombre = Q()
            for palabra in terminos_clave:
                filtro_nombre |= Q(nombre__icontains=palabra)

            coincidencias_nombre = productos_bd.filter(filtro_nombre)

            if termino in ("laptop", "laptops", "notebook", "notebooks"):
                coincidencias_nombre = coincidencias_nombre.exclude(
                    Q(nombre__icontains="mouse")
                    | Q(nombre__icontains="raton")
                    | Q(nombre__icontains="ratón")
                    | Q(nombre__icontains="monitor")
                    | Q(nombre__icontains="teclado")
                    | Q(nombre__icontains="audifono")
                    | Q(nombre__icontains="audífono")
                    | Q(nombre__icontains="headset")
                    | Q(nombre__icontains="cargador")
                    | Q(nombre__icontains="charger")
                    | Q(nombre__icontains="funda")
                    | Q(nombre__icontains="mochila")
                )
            elif termino in ("cargador", "cargadores"):
                coincidencias_nombre = coincidencias_nombre.exclude(
                    Q(nombre__icontains="laptop")
                    | Q(nombre__icontains="tv")
                    | Q(nombre__icontains="impresora")
                    | Q(nombre__icontains="mouse")
                    | Q(nombre__icontains="monitor")
                )

            productos_bd = coincidencias_nombre
        else:
            productos_bd = productos_bd.filter(
                Q(nombre__icontains=query) | Q(marca__icontains=query)
            )

    lista_productos = list(productos_bd)
    for prod in lista_productos:
        imagen_sesion = request.session.get(f"img_prod_{prod.nombre.lower()}", "")
        prod.imagen_archivo = imagen_sesion or _resolver_imagen_producto(
            prod.nombre, prod.marca
        )

    context = {
        "marca": marca_seleccionada,
        "marca_activa": marca_seleccionada,
        "query": query,
        "marcas": MARCAS_VOLTTECH,
        "productos_bd": lista_productos,
        "total_productos": len(lista_productos),
    }
    return render(request, "catalogo.html", context)


def abrir_producto_inicio(request):
    nombre = (request.GET.get("nombre") or "").strip()
    precio_raw = (request.GET.get("precio") or "0").strip()
    marca = (request.GET.get("marca") or "VoltTech").strip()
    descripcion = (request.GET.get("descripcion") or "").strip()
    imagen = (request.GET.get("imagen") or "").strip()

    if not nombre:
        return redirect("catalogo")

    if imagen:
        request.session[f"img_prod_{nombre.lower()}"] = imagen
        request.session.modified = True

    producto = Producto.objects.filter(nombre__iexact=nombre).first()
    if not producto:
        try:
            precio_limpio = _limpiar_precio(precio_raw)
        except InvalidOperation:
            precio_limpio = Decimal("0.00")

        producto = Producto.objects.create(
            nombre=nombre,
            marca=marca,
            descripcion=descripcion or f"{nombre} disponible en VoltTech.",
            precio=precio_limpio,
        )

    return redirect("detalle_producto", producto_id=producto.id)


def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect(f"/usuario/?action=login&next=/producto/{producto.id}/")

        try:
            calificacion = int(request.POST.get("calificacion", "5"))
        except ValueError:
            calificacion = 5

        calificacion = max(1, min(5, calificacion))
        texto_comentario = (request.POST.get("comentario") or "").strip()

        if texto_comentario:
            ComentarioProducto.objects.create(
                producto=producto,
                usuario=request.user,
                calificacion=calificacion,
                comentario=texto_comentario,
            )

        return redirect("detalle_producto", producto_id=producto.id)

    comentarios = producto.comentarios.select_related("usuario").all()
    total_opiniones = comentarios.count()
    promedio_raw = comentarios.aggregate(promedio=Avg("calificacion"))["promedio"]
    promedio_estrellas = round(promedio_raw, 1) if promedio_raw else 0.0

    distribucion = []
    for estrellas in [5, 4, 3, 2, 1]:
        cantidad = comentarios.filter(calificacion=estrellas).count()
        porcentaje = (
            int(round((cantidad / total_opiniones) * 100))
            if total_opiniones > 0
            else 0
        )
        distribucion.append({
            "estrellas": estrellas,
            "cantidad": cantidad,
            "porcentaje": porcentaje,
        })

    productos_excluidos_q = (
        Q(nombre__icontains="Cargador Anker Nano II 65W GaN 3 Puertos")
        | Q(nombre__icontains="Cargador Samsung Super Fast 45W USB-C")
        | Q(nombre__icontains="Xiaomi 14 Leica Optics 512GB Snapdragon 8 Gen 3")
    )

    relacionados = list(
        Producto.objects.filter(marca__iexact=producto.marca)
        .exclude(id=producto.id)
        .exclude(productos_excluidos_q)[:4]
    )
    if len(relacionados) < 4:
        faltantes = 4 - len(relacionados)
        ids_excluidos = [producto.id] + [p.id for p in relacionados]
        extras = (
            Producto.objects.exclude(id__in=ids_excluidos)
            .exclude(productos_excluidos_q)
            .order_by("id")[:faltantes]
        )
        relacionados.extend(list(extras))

    for rel in relacionados:
        imagen_sesion_rel = request.session.get(f"img_prod_{rel.nombre.lower()}", "")
        rel.imagen_archivo = imagen_sesion_rel or _resolver_imagen_producto(
            rel.nombre, rel.marca
        )

    imagen_archivo = request.session.get(
        f"img_prod_{producto.nombre.lower()}", ""
    ) or _resolver_imagen_producto(producto.nombre, producto.marca)

    return render(
        request,
        "producto_detalle.html",
        {
            "producto": producto,
            "imagen_archivo": imagen_archivo,
            "comentarios": comentarios,
            "promedio_estrellas": promedio_estrellas,
            "total_opiniones": total_opiniones,
            "distribucion": distribucion,
            "relacionados": relacionados,
            "rango_estrellas": [1, 2, 3, 4, 5],
        },
    )


def nosotros(request):
    return render(request, "inicio.html")


def ficha(request):
    ultima_compra = None
    compras = Compra.objects.none()

    if request.user.is_authenticated:
        compras = (
            Compra.objects.filter(usuario=request.user)
            .prefetch_related("detalles")
            .order_by("-fecha", "-id")
        )
        ultima_id = request.session.get("ultima_compra_id")
        if ultima_id:
            ultima_compra = compras.filter(id=ultima_id).first()
        if not ultima_compra:
            ultima_compra = compras.first()

    return render(
        request,
        "ficha.html",
        {
            "ultima_compra": ultima_compra,
            "compras": compras,
        },
    )


@login_required(login_url="/usuario/?action=login")
def descargar_ticket(request, compra_id):
    compra = get_object_or_404(Compra, id=compra_id, usuario=request.user)
    cliente = request.user.first_name or request.user.username

    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    _, alto = letter
    y = alto - 60

    p.setFont("Helvetica-Bold", 18)
    p.drawString(50, y, "VOLTTECH - TICKET DE COMPRA")
    y -= 24

    p.setFont("Helvetica", 11)
    p.drawString(
        50,
        y,
        f"Orden #: {compra.id}    |    Fecha: {compra.fecha.strftime('%d/%m/%Y %H:%M')}",
    )
    y -= 18
    p.drawString(50, y, f"Cliente: {cliente}")
    y -= 18

    if hasattr(request.user, "perfil") and request.user.perfil:
        perfil = request.user.perfil
        p.drawString(50, y, f"Envio: {perfil.direccion} (CP {perfil.codigo_postal})")
        y -= 18
        p.drawString(50, y, f"Telefono: {perfil.telefono}")
        y -= 18

    y -= 8
    p.line(50, y, 560, y)
    y -= 22

    p.setFont("Helvetica-Bold", 12)
    p.drawString(50, y, "DETALLE DE PRODUCTOS")
    y -= 20

    p.setFont("Helvetica", 10)
    for det in compra.detalles.all():
        subtotal_linea = det.precio_unitario * det.cantidad
        if y < 100:
            p.showPage()
            y = alto - 60
            p.setFont("Helvetica", 10)

        p.drawString(50, y, f"- {det.nombre_producto}")
        y -= 15
        p.drawString(
            65,
            y,
            f"Cantidad: {det.cantidad}   |   Unitario: ${det.precio_unitario:.2f} MXN   |   Subtotal: ${subtotal_linea:.2f} MXN",
        )
        y -= 20

    y -= 6
    p.line(50, y, 560, y)
    y -= 24

    p.setFont("Helvetica-Bold", 13)
    p.drawString(50, y, f"TOTAL LIQUIDADO: ${compra.total:.2f} MXN")
    y -= 28

    p.setFont("Helvetica-Oblique", 10)
    p.drawString(50, y, "Gracias por tu compra en VoltTech.")

    p.showPage()
    p.save()

    pdf_bytes = buffer.getvalue()
    buffer.close()

    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = (
        f'attachment; filename="ticket_volttech_orden_{compra.id}.pdf"'
    )
    return response


@login_required(login_url="/usuario/?action=login")
def mis_compras(request):
    return redirect("ficha")

def _calcular_resumen_carrito(carrito_sesion):
    items = []
    cantidad_articulos = 0
    subtotal = Decimal("0.00")

    for item in carrito_sesion:
        try:
            precio = _limpiar_precio(item.get("precio", "0"))
            cantidad = int(item.get("cantidad", 1))
        except (InvalidOperation, ValueError):
            continue

        if cantidad <= 0:
            continue

        line_subtotal = (precio * cantidad).quantize(Decimal("0.01"))
        cantidad_articulos += cantidad
        subtotal += line_subtotal

        items.append({
            "nombre": item.get("nombre", "Producto"),
            "precio": precio,
            "cantidad": cantidad,
            "subtotal": line_subtotal,
        })

    impuestos = (subtotal * Decimal("0.08")).quantize(Decimal("0.01"))
    total = (subtotal + impuestos).quantize(Decimal("0.01"))

    return items, cantidad_articulos, subtotal, impuestos, total


def _enviar_recibo_compra(usuario, compra, items, total):
    if not usuario.email:
        return

    lineas = [
        "========================================",
        "VOLTTECH - RECIBO / TICKET DE COMPRA",
        f"Orden #: {compra.id}",
        f"Cliente: {usuario.first_name or usuario.username}",
        "========================================",
        "Productos comprados:",
    ]

    for item in items:
        lineas.append(
            f"- {item['nombre']} | Cant: {item['cantidad']} | "
            f"Unit: ${item['precio']:.2f} | Subtotal: ${item['subtotal']:.2f} MXN"
        )

    lineas.extend([
        "========================================",
        f"TOTAL LIQUIDADO: ${total:.2f} MXN",
        "Gracias por comprar en VoltTech.",
        "========================================",
    ])

    send_mail(
        subject=f"VoltTech - Recibo de compra (Orden #{compra.id})",
        message="\n".join(lineas),
        from_email=None,
        recipient_list=[usuario.email],
        fail_silently=True,
    )


def carrito_view(request):
    carrito_sesion = request.session.get("carrito", [])
    items, cantidad_articulos, subtotal, impuestos, total = _calcular_resumen_carrito(
        carrito_sesion
    )

    return render(
        request,
        "carrito.html",
        {
            "carrito": items,
            "cantidad_articulos": cantidad_articulos,
            "subtotal": subtotal,
            "impuestos": impuestos,
            "total": total,
        },
    )


def agregar_al_carrito(request):
    if request.method == "POST":
        nombre = (request.POST.get("nombre") or "").strip()
        precio_raw = (request.POST.get("precio") or "").strip()

        if not nombre or not precio_raw:
            return redirect("carrito")

        try:
            precio_limpio = str(_limpiar_precio(precio_raw))
        except InvalidOperation:
            return redirect("carrito")

        carrito = request.session.get("carrito", [])

        encontrado = False
        for item in carrito:
            if item.get("nombre") == nombre:
                item["cantidad"] = int(item.get("cantidad", 1)) + 1
                item["precio"] = precio_limpio
                encontrado = True
                break

        if not encontrado:
            carrito.append({
                "nombre": nombre,
                "precio": precio_limpio,
                "cantidad": 1,
            })

        request.session["carrito"] = carrito
        request.session.modified = True

        return redirect("carrito")

    return redirect("carrito")


def quitar_del_carrito(request):
    if request.method == "POST":
        nombre = (request.POST.get("nombre") or "").strip()
        carrito = request.session.get("carrito", [])

        if nombre:
            request.session["carrito"] = [
                item for item in carrito if item.get("nombre") != nombre
            ]
            request.session.modified = True

        return redirect("carrito")

    return redirect("carrito")


@login_required(login_url="/usuario/?action=login")
def finalizar_compra(request):
    if request.method == "POST":
        carrito_sesion = request.session.get("carrito", [])
        items, cantidad_articulos, _, _, total = _calcular_resumen_carrito(
            carrito_sesion
        )

        if not items or cantidad_articulos <= 0:
            return redirect("carrito")

        with transaction.atomic():
            compra = Compra.objects.create(
                usuario=request.user,
                total=total,
            )
            for item in items:
                producto_obj = Producto.objects.filter(
                    nombre__iexact=item["nombre"]
                ).first()
                DetalleCompra.objects.create(
                    compra=compra,
                    producto=producto_obj,
                    nombre_producto=item["nombre"],
                    precio_unitario=item["precio"],
                    cantidad=item["cantidad"],
                )

        _enviar_recibo_compra(request.user, compra, items, total)

        request.session["carrito"] = []
        request.session["ultima_compra_id"] = compra.id
        request.session.modified = True
        return redirect("ficha")

    return redirect("carrito")

def usuario_view(request):
    action = request.GET.get("action", "registro")

    if action not in ("registro", "login"):
        action = "registro"

    if request.method == "POST":
        form_type = request.POST.get("form_type", "").strip()

        if form_type not in ("registro", "login"):
            action_post = request.GET.get("action", "")
            if action_post in ("registro", "login"):
                form_type = action_post
            elif "direccion" in request.POST:
                form_type = "registro"
            else:
                form_type = "login"

        if form_type == "login":
            username_input = request.POST.get("username", "").strip()
            password = request.POST.get("password", "")

            if not username_input or not password:
                return render(
                    request,
                    "usuario.html",
                    {
                        "action": "login",
                        "error": "Ingresa tu usuario y contraseña.",
                    },
                )

            user_obj = User.objects.filter(username__iexact=username_input).first()
            if user_obj is None and "@" in username_input:
                user_obj = User.objects.filter(email__iexact=username_input).first()

            username_to_auth = user_obj.username if user_obj else username_input
            user = authenticate(request, username=username_to_auth, password=password)

            if user is not None:
                login(request, user)
                return redirect("inicio")

            return render(
                request,
                "usuario.html",
                {
                    "action": "login",
                    "error": "Usuario/correo o contraseña incorrectos.",
                },
            )

        elif form_type == "registro":
            username_input = request.POST.get("username", "").strip()
            nombre = request.POST.get("first_name", "").strip()
            password = request.POST.get("password", "")
            direccion = request.POST.get("direccion", "").strip()
            codigo_postal = request.POST.get("codigo_postal", "").strip()
            telefono = request.POST.get("telefono", "").strip()

            if not all([
                username_input,
                nombre,
                password,
                direccion,
                codigo_postal,
                telefono,
            ]):
                return render(
                    request,
                    "usuario.html",
                    {
                        "action": "registro",
                        "error": "Completa todos los campos obligatorios.",
                    },
                )

            if User.objects.filter(username__iexact=username_input).exists():
                return render(
                    request,
                    "usuario.html",
                    {
                        "action": "registro",
                        "error": "Ese nombre de usuario ya está registrado.",
                    },
                )

            email = username_input if "@" in username_input else ""

            if email and User.objects.filter(email__iexact=email).exists():
                return render(
                    request,
                    "usuario.html",
                    {
                        "action": "registro",
                        "error": "Ese correo electrónico ya está registrado.",
                    },
                )

            try:
                with transaction.atomic():
                    user = User.objects.create_user(
                        username=username_input,
                        email=email,
                        first_name=nombre,
                        password=password,
                    )

                    Perfil.objects.create(
                        user=user,
                        direccion=direccion,
                        codigo_postal=codigo_postal,
                        telefono=telefono,
                    )

                login(request, user)
                return redirect("inicio")

            except IntegrityError:
                return render(
                    request,
                    "usuario.html",
                    {
                        "action": "registro",
                        "error": "No se pudo completar el registro. Comprueba si el usuario ya existe.",
                    },
                )

    return render(
        request,
        "usuario.html",
        {
            "action": action,
        },
    )


@login_required
def editar_usuario(request):
    if request.method == "POST":
        user = request.user

        nombre = request.POST.get("first_name", "").strip()
        direccion = request.POST.get("direccion", "").strip()
        codigo_postal = request.POST.get("codigo_postal", "").strip()
        telefono = request.POST.get("telefono", "").strip()

        if not all([nombre, direccion, codigo_postal, telefono]):
            return redirect("usuario")

        with transaction.atomic():
            user.first_name = nombre
            user.save(update_fields=["first_name"])

            Perfil.objects.update_or_create(
                user=user,
                defaults={
                    "direccion": direccion,
                    "codigo_postal": codigo_postal,
                    "telefono": telefono,
                },
            )

        return redirect("usuario")

    return redirect("inicio")


@login_required
def eliminar_usuario(request):
    if request.method == "POST":
        user = request.user
        logout(request)
        user.delete()
        return redirect("inicio")

    return redirect("inicio")


def cerrar_sesion(request):
    if request.method == "POST":
        logout(request)

    return redirect("inicio")


def forms(request):
    if request.method == "GET":
        form_instance = crearform() if callable(crearform) else None
        return render(
            request,
            "layout/formulario.html",
            {
                "form": form_instance,
            },
        )
    else:
        empleado.objects.create(
            nombre=request.POST["nombre"],
            edad=request.POST["edad"],
        )
        return redirect("/formulario/")