# Facturacion Delivery
# Muestra menu de productos, calcula descuento por codigo, IVA y emite ticket de caja

#==================Seccion utilidades visuales (integradas, sin dependencias externas)==================
import re
import time
import random
from datetime import datetime

#==================Seccion colores y estilos ANSI (sin librerias externas)==================
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
ITALIC = "\033[3m"

AZUL = "\033[38;5;39m"
CIAN = "\033[38;5;51m"
VERDE = "\033[38;5;46m"
AMBAR = "\033[38;5;220m"
ROJO = "\033[38;5;196m"
GRIS = "\033[38;5;244m"

ANCHO_CAJA = 54

_ANSI_RE = re.compile(r"\033\[[0-9;]*m")


def _largo_visible(texto):
    """Calcula el largo real del texto en pantalla, ignorando codigos ANSI."""
    return len(_ANSI_RE.sub("", texto))


def limpiar_pantalla():
    print("\033[2J\033[H", end="")


def spinner(mensaje, vueltas=12):
    """Spinner giratorio con caracteres Unicode braille (ancho simple)."""
    frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    for i in range(vueltas):
        frame = frames[i % len(frames)]
        print(f"\r{CIAN}{frame}{RESET} {GRIS}{mensaje}...{RESET}", end="", flush=True)
        time.sleep(0.04)
    print(f"\r{VERDE}✓{RESET} {mensaje}... {VERDE}completado{RESET}" + " " * 12)


def encabezado(titulo, subtitulo="", prefijo_id="SES", color=AZUL):
    """Encabezado tipo dashboard con caja doble, ID de sesion y timestamp."""
    limpiar_pantalla()
    id_sesion = f"{prefijo_id}-{random.randint(1000, 9999)}"
    marca_tiempo = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    ancho_interior = ANCHO_CAJA - 2
    print(f"{color}{BOLD}")
    print("╔" + "═" * ancho_interior + "╗")
    print("║" + " " * ancho_interior + "║")
    print("║" + titulo.center(ancho_interior) + "║")
    print("║" + " " * ancho_interior + "║")
    print("╚" + "═" * ancho_interior + "╝")
    print(RESET)
    print(f"  {GRIS}ID: {id_sesion}   |   {marca_tiempo}{RESET}")
    if subtitulo:
        print(f"  {DIM}{ITALIC}{subtitulo}{RESET}")
    print()


def abrir_caja(titulo, color=CIAN, ancho=ANCHO_CAJA):
    print(f"{color}╭{'─' * (ancho - 2)}╮{RESET}")
    interior = ancho - 2
    print(f"{color}│{RESET}{BOLD}{titulo.center(interior)}{RESET}{color}│{RESET}")
    print(f"{color}├{'─' * interior}┤{RESET}")


def cerrar_caja(color=CIAN, ancho=ANCHO_CAJA):
    print(f"{color}╰{'─' * (ancho - 2)}╯{RESET}")


def divisoria(color=CIAN, ancho=ANCHO_CAJA):
    print(f"{color}├{'─' * (ancho - 2)}┤{RESET}")


def linea(texto="", color=CIAN, ancho=ANCHO_CAJA):
    """Imprime una fila dentro de la caja, con padding calculado sobre el
    largo visible del texto (ignora los codigos de color ANSI)."""
    espacio_disponible = ancho - 4
    largo_actual = _largo_visible(texto)
    relleno = max(0, espacio_disponible - largo_actual)
    print(f"{color}│{RESET} {texto}{' ' * relleno} {color}│{RESET}")


def linea_columnas(*celdas, anchos, color=CIAN, ancho=ANCHO_CAJA):
    """Imprime una fila dentro de la caja con varias columnas alineadas.
    'celdas' son los textos (pueden traer color ANSI); 'anchos' es la
    lista de anchos visibles para cada celda, alineados a la izquierda."""
    contenido = ""
    for celda, w in zip(celdas, anchos):
        largo_actual = _largo_visible(celda)
        relleno = max(0, w - largo_actual)
        contenido += celda + " " * relleno
    linea(contenido, color=color, ancho=ancho)


def error(mensaje, detalle=""):
    print()
    print(f"  {ROJO}{BOLD}✗ ERROR{RESET}  {ROJO}{mensaje}{RESET}")
    if detalle:
        print(f"  {GRIS}{detalle}{RESET}")
    print()


def pie(mensaje, color=VERDE):
    """Linea final de cierre, fuera de la caja."""
    print(f"  {color}{mensaje}{RESET}\n")

#==================Seccion menu de productos==================
menu = {
    "Churrasco": 1500,
    "Completo": 1000,
    "Vegetariano": 2000,
    "Barros Luco": 3000
}

encabezado(
    titulo="F A C T U R A C I O N   D E L I V E R Y",
    subtitulo="Sistema de pedidos y facturacion",
    prefijo_id="FD"
)

abrir_caja("MENU DELIVERY")
linea_columnas(f"{CIAN}Producto{RESET}", f"{CIAN}Precio base{RESET}", anchos=[24, 26])
divisoria()
for producto, precio in menu.items():
    linea_columnas(producto, f"$ {precio}", anchos=[24, 26])
cerrar_caja()
print()

#==================Seccion pedido - input de cantidades==================
print(f"  {AMBAR}▍{RESET} {BOLD}Pedido{RESET}  {DIM}(ingrese 0 si no desea el producto){RESET}")

pedido = {}
subtotal = 0
numero_item = ["①", "②", "③", "④"]

for idx, (producto, precio) in enumerate(menu.items()):
    try:
        cantidad = int(input(f"    {CIAN}{numero_item[idx]}{RESET}  {producto:<13} ➜  "))
        if cantidad < 0:
            print(f"      {AMBAR}Cantidad invalida, se registra como 0.{RESET}")
            cantidad = 0
    except ValueError:
        print(f"      {AMBAR}Entrada invalida, se registra como 0.{RESET}")
        cantidad = 0

    if cantidad > 0:
        pedido[producto] = cantidad
        subtotal += precio * cantidad

#==================Seccion codigo de descuento==================
print()
print(f"  {AMBAR}▍{RESET} {BOLD}Codigo de descuento{RESET}")
tiene_codigo = input(f"    {CIAN}⑤{RESET}  ¿Tiene codigo de descuento? (s/n) ➜  ").lower()

if tiene_codigo == "s":
    descuento_pct = 10
else:
    descuento_pct = 0

#==================Seccion calculos: subtotal, descuento, IVA y total==================
descuento_monto = subtotal * (descuento_pct / 100)
subtotal_con_descuento = subtotal - descuento_monto
iva = subtotal_con_descuento * 0.19
total = subtotal_con_descuento + iva

print()
spinner("Generando ticket de caja")
print()

#==================Seccion output ticket de caja==================
abrir_caja("TICKET DE CAJA - DELIVERY")

if pedido:
    linea_columnas(f"{CIAN}Producto{RESET}", f"{CIAN}Cant.{RESET}", f"{CIAN}Total{RESET}", anchos=[22, 10, 18])
    divisoria()
    for producto, cantidad in pedido.items():
        precio_unit = menu[producto]
        total_item = precio_unit * cantidad
        linea_columnas(producto, str(cantidad), f"$ {total_item}", anchos=[22, 10, 18])
else:
    linea(f"{AMBAR}No se agregaron productos al pedido.{RESET}")

divisoria()
linea_columnas("Subtotal", f"$ {subtotal:.0f}", anchos=[30, 20])
linea_columnas(f"Descuento ({descuento_pct}%)", f"$ {descuento_monto:.0f}", anchos=[30, 20])
linea_columnas("IVA (19%)", f"$ {iva:.0f}", anchos=[30, 20])
divisoria()
linea_columnas(f"{VERDE}{BOLD}TOTAL A PAGAR{RESET}", f"{VERDE}{BOLD}$ {total:.0f}{RESET}", anchos=[30, 20])
cerrar_caja()

pie("Gracias por su pedido")