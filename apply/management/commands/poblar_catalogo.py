from decimal import Decimal
from django.core.management.base import BaseCommand
from apply.models import Producto  # <-- Cambia 'tu_app' por el nombre de tu app


CATALOGO_50 = [
    # --- XIAOMI (5): Teléfonos y ecosistema smart ---
    {
        "marca": "Xiaomi",
        "nombre": "Xiaomi Poco X6 Pro 5G 256GB",
        "precio": Decimal("5524.35"),
        "descripcion": "Smartphone 5G, pantalla AMOLED 120Hz, 256GB almacenamiento, carga rápida",
    },
    {
        "marca": "Xiaomi",
        "nombre": "Xiaomi Redmi Note 13 Pro 256GB",
        "precio": Decimal("4899.00"),
        "descripcion": "Smartphone cámara 200MP, pantalla FHD+ AMOLED, batería de larga duración",
    },
    {
        "marca": "Xiaomi",
        "nombre": "Xiaomi Redmi 13C 128GB",
        "precio": Decimal("2499.00"),
        "descripcion": "Smartphone económico 128GB, pantalla 90Hz, ideal uso diario y redes sociales",
    },
    {
        "marca": "Xiaomi",
        "nombre": "Xiaomi Smart Band 9 Active",
        "precio": Decimal("649.00"),
        "descripcion": "Wearable pulsera inteligente, monitoreo de actividad y hasta 18 días de batería",
    },
    {
        "marca": "Xiaomi",
        "nombre": "Xiaomi Smart Air Fryer 4.5L Wi-Fi",
        "precio": Decimal("1599.00"),
        "descripcion": "Ecosistema hogar inteligente, freidora de aire 4.5L con control desde app Wi-Fi",
    },

    # --- SAMSUNG (5): Celulares, televisores y más ---
    {
        "marca": "Samsung",
        "nombre": "Samsung Galaxy A55 5G 256GB",
        "precio": Decimal("6799.00"),
        "descripcion": "Celular Galaxy 5G, pantalla Super AMOLED 120Hz, resistencia al agua y polvo",
    },
    {
        "marca": "Samsung",
        "nombre": "Samsung Galaxy S24 FE 256GB",
        "precio": Decimal("11499.00"),
        "descripcion": "Celular Galaxy gama alta, pantalla Dynamic AMOLED, cámara triple y funciones IA",
    },
    {
        "marca": "Samsung",
        "nombre": "Samsung Smart TV 65\" Crystal UHD 4K",
        "precio": Decimal("9899.00"),
        "descripcion": "Televisor Smart TV 65 pulgadas 4K UHD, HDR y sistema inteligente integrado",
    },
    {
        "marca": "Samsung",
        "nombre": "Samsung Monitor Odyssey G3 24\" FHD 165Hz",
        "precio": Decimal("3299.00"),
        "descripcion": "Monitor gaming 24 pulgadas, 165Hz, 1ms y diseño sin bordes",
    },
    {
        "marca": "Samsung",
        "nombre": "Samsung SSD 990 EVO Plus 1TB NVMe M.2",
        "precio": Decimal("1799.00"),
        "descripcion": "Unidad de estado sólido NVMe M.2 1TB de alta velocidad para PC y laptop",
    },

    # --- EPSON (5): Impresoras y proyección ---
    {
        "marca": "Epson",
        "nombre": "Epson EcoTank L3250 Multifuncional Wi-Fi",
        "precio": Decimal("3999.00"),
        "descripcion": "Impresora sistema de tinta continua, imprime, copia y escanea con Wi-Fi",
    },
    {
        "marca": "Epson",
        "nombre": "Epson EcoTank L5290 ADF Wi-Fi Ethernet",
        "precio": Decimal("5499.00"),
        "descripcion": "Impresora multifuncional con alimentador automático de documentos, Wi-Fi y red",
    },
    {
        "marca": "Epson",
        "nombre": "Epson WorkForce Pro WF-C4810 Duplex",
        "precio": Decimal("5899.00"),
        "descripcion": "Impresora de oficina alta velocidad, impresión doble cara automática y escaneo",
    },
    {
        "marca": "Epson",
        "nombre": "Epson PowerLite E20 Proyector 3LCD 3400 Lúmenes",
        "precio": Decimal("7299.00"),
        "descripcion": "Videoproyector 3LCD ideal para aulas, oficinas y presentaciones con HDMI",
    },
    {
        "marca": "Epson",
        "nombre": "Botella de Tinta Epson T544 Negra Original",
        "precio": Decimal("189.00"),
        "descripcion": "Tinta original para impresoras EcoTank de alto rendimiento en páginas",
    },

    # --- HP (5): Computadoras y equipo de cómputo ---
    {
        "marca": "HP",
        "nombre": "Laptop HP 15.6\" Core i5 8GB RAM 512GB SSD",
        "precio": Decimal("10724.25"),
        "descripcion": "Computadora portátil 15.6 pulgadas, procesador Intel Core i5, SSD 512GB",
    },
    {
        "marca": "HP",
        "nombre": "Laptop HP Victus 15 Gaming Ryzen 5 16GB RTX",
        "precio": Decimal("15499.00"),
        "descripcion": "Laptop gaming de alto rendimiento, 16GB RAM, almacenamiento SSD y gráficos dedicados",
    },
    {
        "marca": "HP",
        "nombre": "PC de Escritorio HP All-in-One 24\" Core i5",
        "precio": Decimal("12999.00"),
        "descripcion": "Computadora todo en uno con pantalla de 24 pulgadas, cámara integrada y teclado",
    },
    {
        "marca": "HP",
        "nombre": "Monitor HP P24v G5 23.8\" FHD IPS",
        "precio": Decimal("2399.00"),
        "descripcion": "Monitor de cómputo 23.8 pulgadas Full HD, panel IPS y entradas HDMI/VGA",
    },
    {
        "marca": "HP",
        "nombre": "Combo Teclado y Mouse Inalámbrico HP 230",
        "precio": Decimal("499.00"),
        "descripcion": "Accesorio de cómputo inalámbrico silencioso con receptor USB nano",
    },

    # --- LG (5): Pantallas, audio y hogar ---
    {
        "marca": "LG",
        "nombre": "LG OLED evo C4 50\" 4K 120Hz Smart TV",
        "precio": Decimal("12999.00"),
        "descripcion": "Televisor OLED 4K 120Hz con Dolby Vision, ideal cine en casa y gaming",
    },
    {
        "marca": "LG",
        "nombre": "LG UltraGear Monitor 27\" QHD 180Hz IPS",
        "precio": Decimal("5299.00"),
        "descripcion": "Monitor gaming 27 pulgadas resolución QHD, 180Hz y color preciso",
    },
    {
        "marca": "LG",
        "nombre": "LG XBOOM Bocina Portátil Bluetooth",
        "precio": Decimal("1699.00"),
        "descripcion": "Bocina inalámbrica con sonido potente, resistencia al agua y batería recargable",
    },
    {
        "marca": "LG",
        "nombre": "LG Soundbar S40T 2.1 Canales con Subwoofer",
        "precio": Decimal("3499.00"),
        "descripcion": "Barra de sonido para TV con subwoofer inalámbrico y conexión óptica/HDMI ARC",
    },
    {
        "marca": "LG",
        "nombre": "LG NeoChef Microondas 1.4 Pies Cúbicos",
        "precio": Decimal("2699.00"),
        "descripcion": "Electrodoméstico de cocina con cocción uniforme y acabado fácil de limpiar",
    },

    # --- KINGSTON (5): Almacenamiento y memoria ---
    {
        "marca": "Kingston",
        "nombre": "Kingston NV2 SSD 1TB PCIe 4.0 NVMe M.2",
        "precio": Decimal("1299.00"),
        "descripcion": "Almacenamiento SSD NVMe M.2 1TB para arranques rápidos y carga de juegos",
    },
    {
        "marca": "Kingston",
        "nombre": "Kingston A400 SSD 480GB SATA 2.5\"",
        "precio": Decimal("699.00"),
        "descripcion": "Disco sólido SATA de 2.5 pulgadas para modernizar laptops y PCs de escritorio",
    },
    {
        "marca": "Kingston",
        "nombre": "Kingston DataTraveler Exodia 128GB USB 3.2",
        "precio": Decimal("249.00"),
        "descripcion": "Memoria USB 128GB de transferencia rápida para archivos, tareas y respaldos",
    },
    {
        "marca": "Kingston",
        "nombre": "Kingston Canvas Go! Plus 256GB microSD",
        "precio": Decimal("529.00"),
        "descripcion": "Tarjeta microSD 256GB UHS-I ideal para celulares, cámaras y consolas portátiles",
    },
    {
        "marca": "Kingston",
        "nombre": "Kingston FURY Beast 16GB DDR4 3200MHz",
        "precio": Decimal("849.00"),
        "descripcion": "Memoria RAM de escritorio 16GB DDR4 a 3200MHz para multitarea fluida",
    },

    # --- SONY (5): Audio y entretenimiento ---
    {
        "marca": "Sony",
        "nombre": "Sony WH-CH720N Audífonos Bluetooth Cancelación de Ruido",
        "precio": Decimal("2299.00"),
        "descripcion": "Audífonos over-ear inalámbricos ligeros con cancelación de ruido y gran autonomía",
    },
    {
        "marca": "Sony",
        "nombre": "Sony WF-C510 Audífonos In-Ear Bluetooth",
        "precio": Decimal("1199.00"),
        "descripcion": "Audífonos inalámbricos compactos con estuche de carga y sonido nítido",
    },
    {
        "marca": "Sony",
        "nombre": "Sony SRS-XB100 Bocina Portátil Compacta",
        "precio": Decimal("999.00"),
        "descripcion": "Bocina Bluetooth portátil resistente al agua y polvo con correa de transporte",
    },
    {
        "marca": "Sony",
        "nombre": "Sony ULT FIELD 1 Bocina Inalámbrica Potente",
        "precio": Decimal("2599.00"),
        "descripcion": "Bocina portátil con refuerzo de graves, micrófono integrado y batería prolongada",
    },
    {
        "marca": "Sony",
        "nombre": "Control Inalámbrico Sony DualSense PS5 Blanco",
        "precio": Decimal("1499.00"),
        "descripcion": "Control para consola con retroalimentación háptica y gatillos adaptativos",
    },

    # --- ASUS (5): Cómputo, redes y hardware ---
    {
        "marca": "Asus",
        "nombre": "Laptop Asus Vivobook 15 Core i5 16GB 512GB SSD",
        "precio": Decimal("11999.00"),
        "descripcion": "Laptop delgada y ligera con 16GB RAM y SSD 512GB para estudio y trabajo",
    },
    {
        "marca": "Asus",
        "nombre": "Router Wi-Fi 6 Asus RT-AX1800S Doble Banda",
        "precio": Decimal("1499.00"),
        "descripcion": "Router inalámbrico Wi-Fi 6 de doble banda para mayor cobertura y estabilidad",
    },
    {
        "marca": "Asus",
        "nombre": "Monitor Asus TUF Gaming VG249Q3A 24\" 180Hz",
        "precio": Decimal("3399.00"),
        "descripcion": "Monitor gaming 24 pulgadas panel IPS 180Hz con sincronización adaptativa",
    },
    {
        "marca": "Asus",
        "nombre": "Tarjeta Madre Asus PRIME B550M-A Wi-Fi II",
        "precio": Decimal("2499.00"),
        "descripcion": "Placa madre micro-ATX con soporte PCIe 4.0, M.2 y conectividad Wi-Fi integrada",
    },
    {
        "marca": "Asus",
        "nombre": "Mouse Gaming Asus TUF Gaming M3 Gen II",
        "precio": Decimal("549.00"),
        "descripcion": "Mouse ultraligero con sensor de alta precisión y botones programables",
    },

    # --- LOGITECH (5): Periféricos y escritorio ---
    {
        "marca": "Logitech",
        "nombre": "Mouse Inalámbrico Logitech Lift Vertical Ergonómico",
        "precio": Decimal("1399.00"),
        "descripcion": "Mouse vertical ergonómico para reducir la tensión en la muñeca al trabajar",
    },
    {
        "marca": "Logitech",
        "nombre": "Teclado Mecánico Logitech G413 TKL SE",
        "precio": Decimal("1499.00"),
        "descripcion": "Teclado mecánico compacto sin pad numérico con switches táctiles y retroiluminación",
    },
    {
        "marca": "Logitech",
        "nombre": "Webcam Logitech C920s Pro Full HD 1080p",
        "precio": Decimal("1599.00"),
        "descripcion": "Cámara web 1080p con enfoque automático y cubierta de privacidad para videollamadas",
    },
    {
        "marca": "Logitech",
        "nombre": "Diadema Gaming Logitech G435 Lightspeed Bluetooth",
        "precio": Decimal("1299.00"),
        "descripcion": "Audífonos inalámbricos ultraligeros compatibles con PC, consolas y dispositivos móviles",
    },
    {
        "marca": "Logitech",
        "nombre": "Mouse Inalámbrico Logitech M170 Compacto",
        "precio": Decimal("249.00"),
        "descripcion": "Mouse inalámbrico práctico y confiable con conexión de 2.4 GHz",
    },

    # --- ANKER (5): Cargadores, cables y energía ---
    {
        "marca": "Anker",
        "nombre": "Cargador Anker 735 Nano II 65W GaN 3 Puertos",
        "precio": Decimal("999.00"),
        "descripcion": "Cargador rápido GaN de 65W con dos puertos USB-C y uno USB-A para celular y laptop",
    },
    {
        "marca": "Anker",
        "nombre": "Cargador Anker 312 Ace 2 25W USB-C Carga Rápida",
        "precio": Decimal("349.00"),
        "descripcion": "Cargador compacto de 25W ideal para carga rápida diaria de smartphones",
    },
    {
        "marca": "Anker",
        "nombre": "PowerBank Anker 325 10,000mAh 20W",
        "precio": Decimal("699.00"),
        "descripcion": "Batería portátil de 10,000mAh con carga rápida de 20W para llevar a todos lados",
    },
    {
        "marca": "Anker",
        "nombre": "Cable Anker PowerLine III USB-C a USB-C 100W 2m",
        "precio": Decimal("329.00"),
        "descripcion": "Cable USB-C resistente hasta 100W de 2 metros para carga rápida y transferencia",
    },
    {
        "marca": "Anker",
        "nombre": "Hub Adaptador Anker 341 USB-C 7 en 1 HDMI 4K",
        "precio": Decimal("899.00"),
        "descripcion": "Adaptador multipuerto USB-C con salida HDMI 4K, puertos USB y lector de tarjetas",
    },
]


class Command(BaseCommand):
    help = "Carga o actualiza los 50 productos de las 10 marcas en VoltTech"

    def handle(self, *args, **options):
        creados = 0
        actualizados = 0

        for data in CATALOGO_50:
            _, created = Producto.objects.update_or_create(
                nombre=data["nombre"],
                defaults={
                    "marca": data["marca"],
                    "precio": data["precio"],
                    "descripcion": data["descripcion"],
                },
            )
            if created:
                creados += 1
            else:
                actualizados += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Listo: {creados} creados, {actualizados} actualizados. Total en catálogo: {Producto.objects.count()}"
            )
        )