# ════════════════════════════════════════════════════════════════════════════
#  PHOS JOYERÍA — Servidor principal
#  Framework: Flask (Python)
#
#  Para correr el sitio:
#      pip install flask
#      python app.py
#  Luego abre en tu navegador: http://localhost:5000
# ════════════════════════════════════════════════════════════════════════════

from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import urllib.parse   # Para codificar el mensaje de WhatsApp en la URL

# ── Inicialización de la app ─────────────────────────────────────────────────
app = Flask(__name__)

# 🔑 SECRET KEY: Cambia esta cadena por cualquier texto secreto tuyo.
#    Es necesaria para que el carrito (guardado en sesión) funcione de forma segura.
#    Ejemplo: 'mi-clave-super-secreta-phos-2025'
app.secret_key = 'phos-joyeria-secret-key-cambia-esto'


# ════════════════════════════════════════════════════════════════════════════
#  CONFIGURACIÓN DE CONTACTO
#  ✏️  Cambia aquí tu número de WhatsApp y correo cuando quieras.
#      El número debe ir SIN espacios, SIN guiones, SIN el signo +
# ════════════════════════════════════════════════════════════════════════════

WHATSAPP_NUMBER = "5545772852"          # Tu número de WhatsApp (10 dígitos MX)
CONTACT_EMAIL   = "phos.jewerly@gmail.com"   # Tu correo de pedidos


# ════════════════════════════════════════════════════════════════════════════
#  ESLOGAN DE LA MARCA
#  ✏️  Cámbialo aquí y se actualizará en todo el sitio automáticamente.
# ════════════════════════════════════════════════════════════════════════════

SLOGAN = "Lo esencial nunca grita."


# ════════════════════════════════════════════════════════════════════════════
#  CATÁLOGO DE PRODUCTOS
#
#  Para AGREGAR un producto nuevo, copia uno de los bloques de abajo,
#  pégalo al final de la lista (antes del corchete ']') y edita los campos.
#
#  Campos:
#    id            → Número único. Siempre usa el siguiente número disponible.
#    name          → Nombre de la pieza (aparece en la ficha y en el detalle)
#    category      → SOLO puede ser: "collares" | "anillos" | "pulseras"
#    price         → Precio actual (número entero, sin $ ni comas)
#    original_price→ Precio tachado si hay descuento. Usa None si no hay descuento.
#    image         → Nombre del archivo en static/products/ (ej: "collar-luminis.jpg")
#                    Deja "placeholder" si aún no tienes foto.
#    material      → "Plata 925" o "Acero inoxidable"
#    description   → Texto que aparece en la página de detalle del producto.
#    featured      → True = aparece en la sección "Destacados" de la home
#    new           → True = muestra badge "Nuevo" y aparece en "Nuevas piezas"
# ════════════════════════════════════════════════════════════════════════════

PRODUCTS = [
    {
        "id": 1,
        "name": "Collar Luminis",
        "category": "collares",
        "price": 890,
        "original_price": None,
        "image": "placeholder",
        "material": "Plata 925",
        "description": (
            "Cadena de plata 925 de corte fino. Cada eslabón, trabajado al detalle, "
            "traduce en metal la idea de lo suficiente: nada que sobre, nada que falte. "
            "El accesorio del hombre que elige deliberadamente."
        ),
        "featured": True,
        "new": True,
    },
    {
        "id": 2,
        "name": "Anillo Axis",
        "category": "anillos",
        "price": 650,
        "original_price": None,
        "image": "placeholder",
        "material": "Plata 925",
        "description": (
            "Anillo de plata 925 con línea central pulida. Una sola forma, "
            "una sola intención. Para el hombre que entiende que la elegancia "
            "no necesita explicación."
        ),
        "featured": True,
        "new": True,
    },
    {
        "id": 3,
        "name": "Pulsera Orbit",
        "category": "pulseras",
        "price": 550,
        "original_price": 750,
        "image": "placeholder",
        "material": "Acero inoxidable",
        "description": (
            "Pulsera de acero inoxidable con eslabones de perfil bajo. "
            "Resistente, precisa, silenciosa. Para el hombre que no necesita "
            "llamar la atención para tenerla."
        ),
        "featured": True,
        "new": False,
    },
    {
        "id": 4,
        "name": "Collar Vega",
        "category": "collares",
        "price": 720,
        "original_price": None,
        "image": "placeholder",
        "material": "Acero inoxidable",
        "description": (
            "Collar de acero inoxidable con acabado mate. Sobriedad absoluta. "
            "Diseñado para complementar sin competir, para estar sin imponerse."
        ),
        "featured": True,
        "new": True,
    },
    {
        "id": 5,
        "name": "Anillo Phi",
        "category": "anillos",
        "price": 580,
        "original_price": None,
        "image": "placeholder",
        "material": "Plata 925",
        "description": (
            "Anillo insignia de PHOS. El símbolo φ tallado en plata 925 representa "
            "la pregunta que todo hombre con criterio debe hacerse: ¿qué permanece "
            "cuando eliminas todo lo innecesario?"
        ),
        "featured": True,
        "new": False,
    },
    {
        "id": 6,
        "name": "Pulsera Lumen",
        "category": "pulseras",
        "price": 490,
        "original_price": None,
        "image": "placeholder",
        "material": "Plata 925",
        "description": (
            "Pulsera de plata 925. Cadena fina de un solo hilo. "
            "Lo mínimo necesario para decir todo lo que hay que decir."
        ),
        "featured": False,
        "new": False,
    },
    {
        "id": 7,
        "name": "Collar Meridian",
        "category": "collares",
        "price": 780,
        "original_price": None,
        "image": "placeholder",
        "material": "Acero inoxidable",
        "description": (
            "Collar de acero inoxidable de cadena plana. Geométrico, directo, "
            "sin adornos. Para quien comprende que la elegancia es una forma de disciplina."
        ),
        "featured": False,
        "new": True,
    },
    {
        "id": 8,
        "name": "Anillo Sólido",
        "category": "anillos",
        "price": 520,
        "original_price": 680,
        "image": "placeholder",
        "material": "Acero inoxidable",
        "description": (
            "Banda de acero inoxidable pulida. Sin cortes, sin grabados, "
            "sin distracciones. La pureza de la forma en su expresión más honesta."
        ),
        "featured": False,
        "new": False,
    },
]


# ════════════════════════════════════════════════════════════════════════════
#  CATEGORÍAS DEL MENÚ
#  ✏️  Solo edita "name" si quieres cambiar cómo se llama en el menú.
#      El "id" debe coincidir exactamente con el campo "category" de PRODUCTS.
#      El "icon" es el símbolo pequeño que aparece junto al nombre.
# ════════════════════════════════════════════════════════════════════════════

CATEGORIES = [
    {"id": "collares", "name": "Collares", "icon": "⊙"},
    {"id": "anillos",  "name": "Anillos",  "icon": "○"},
    {"id": "pulseras", "name": "Pulseras", "icon": "◎"},
]


# ════════════════════════════════════════════════════════════════════════════
#  FUNCIONES DE CARRITO
#  Estas funciones manejan el carrito guardado en la sesión del navegador.
#  No necesitas modificarlas.
# ════════════════════════════════════════════════════════════════════════════

def get_cart():
    """Devuelve la lista de productos en el carrito de la sesión actual."""
    return session.get('cart', [])

def cart_count():
    """Devuelve el número total de artículos en el carrito."""
    return sum(item['qty'] for item in get_cart())


# ════════════════════════════════════════════════════════════════════════════
#  GENERADORES DE MENSAJES DE PEDIDO
#
#  Estas funciones crean el texto del pedido que se envía por WhatsApp y email.
#  ✏️  Puedes editar el formato del mensaje aquí si quieres personalizarlo.
# ════════════════════════════════════════════════════════════════════════════

def build_whatsapp_message(cart):
    """
    Construye el mensaje de texto que el cliente enviará por WhatsApp.
    El mensaje incluye el resumen del pedido con nombres, cantidades y precios.
    """
    lines = ["🖤 *Pedido PHOS*", ""]
    total = 0
    for item in cart:
        subtotal = item['price'] * item['qty']
        total += subtotal
        # Formato de cada línea: • Nombre × cantidad — $precio MXN
        lines.append(f"• {item['name']} × {item['qty']} — ${subtotal:,} MXN")
    lines += [
        "",
        f"*Total estimado: ${total:,} MXN*",
        "",
        "Hola, me gustaría confirmar disponibilidad y coordinar mi entrega. ¡Gracias!",
    ]
    return "\n".join(lines)


def build_email_subject(cart):
    """Asunto del correo que el cliente enviará."""
    return "Nuevo pedido PHOS"


def build_email_body(cart):
    """
    Construye el cuerpo del correo que el cliente enviará.
    ✏️  Edita el texto aquí si quieres cambiar el formato.
    """
    lines = ["Hola equipo PHOS,", "", "Me gustaría hacer el siguiente pedido:", ""]
    total = 0
    for item in cart:
        subtotal = item['price'] * item['qty']
        total += subtotal
        lines.append(f"- {item['name']} (x{item['qty']}) — ${subtotal:,} MXN")
    lines += [
        "",
        f"Total estimado: ${total:,} MXN",
        "",
        "Por favor, contáctenme para coordinar la entrega y el método de pago.",
        "¡Gracias!",
    ]
    return "\n".join(lines)


# ════════════════════════════════════════════════════════════════════════════
#  RUTAS (PÁGINAS DEL SITIO)
#  Cada @app.route define qué URL carga qué página.
#  No necesitas modificar estas funciones a menos que agregues páginas nuevas.
# ════════════════════════════════════════════════════════════════════════════

@app.route('/')
def index():
    """Página de inicio (Home)."""
    featured     = [p for p in PRODUCTS if p['featured']]
    new_products = [p for p in PRODUCTS if p['new']]
    return render_template('index.html',
        products=featured,
        new_products=new_products,
        categories=CATEGORIES,
        cart_count=cart_count(),
        slogan=SLOGAN,
    )

@app.route('/coleccion')
@app.route('/coleccion/<category>')
def coleccion(category=None):
    """Página de catálogo. Si se pasa una categoría, filtra los productos."""
    if category:
        filtered = [p for p in PRODUCTS if p['category'] == category]
        cat_name = next((c['name'] for c in CATEGORIES if c['id'] == category), category.title())
    else:
        filtered = PRODUCTS
        cat_name = "Todos"
    return render_template('coleccion.html',
        products=filtered,
        categories=CATEGORIES,
        current_cat=category,
        cat_name=cat_name,
        cart_count=cart_count(),
    )

@app.route('/producto/<int:pid>')
def producto(pid):
    """Página de detalle de un producto individual."""
    product = next((p for p in PRODUCTS if p['id'] == pid), None)
    if not product:
        return redirect(url_for('coleccion'))   # Si el ID no existe, va al catálogo
    related = [p for p in PRODUCTS if p['category'] == product['category'] and p['id'] != pid][:3]
    return render_template('producto.html',
        product=product,
        related=related,
        categories=CATEGORIES,
        cart_count=cart_count(),
    )

@app.route('/nosotros')
def nosotros():
    """Página de identidad y valores de la marca."""
    return render_template('nosotros.html',
        categories=CATEGORIES,
        cart_count=cart_count(),
        slogan=SLOGAN,
    )

@app.route('/contacto')
def contacto():
    """Página de contacto con formulario y datos."""
    return render_template('contacto.html',
        categories=CATEGORIES,
        cart_count=cart_count(),
        contact_email=CONTACT_EMAIL,
        whatsapp_number=WHATSAPP_NUMBER,
    )

@app.route('/carrito')
def carrito():
    """
    Página del carrito de compras.
    Aquí se generan los links de WhatsApp y email para que el cliente
    envíe su pedido directamente al equipo PHOS.
    """
    cart  = get_cart()
    total = sum(item['price'] * item['qty'] for item in cart)

    # ── Construir link de WhatsApp ──────────────────────────────────────────
    # Codifica el mensaje para que funcione como URL de WhatsApp
    wa_msg     = build_whatsapp_message(cart) if cart else ""
    wa_encoded = urllib.parse.quote(wa_msg)
    wa_link    = f"https://wa.me/{WHATSAPP_NUMBER}?text={wa_encoded}" if cart else "#"

    # ── Construir link de Email (mailto:) ───────────────────────────────────
    em_subject  = urllib.parse.quote(build_email_subject(cart))
    em_body_enc = urllib.parse.quote(build_email_body(cart)) if cart else ""
    em_link     = f"mailto:{CONTACT_EMAIL}?subject={em_subject}&body={em_body_enc}" if cart else "#"

    return render_template('carrito.html',
        cart=cart,
        total=total,
        categories=CATEGORIES,
        cart_count=cart_count(),
        whatsapp_number=WHATSAPP_NUMBER,
        contact_email=CONTACT_EMAIL,
        wa_link=wa_link,
        em_link=em_link,
        wa_msg=wa_msg,
    )


# ════════════════════════════════════════════════════════════════════════════
#  RUTAS DE API (CARRITO — usadas por JavaScript en el navegador)
#  Estas rutas no son páginas visibles, sino acciones del carrito.
# ════════════════════════════════════════════════════════════════════════════

@app.route('/api/cart/add', methods=['POST'])
def add_to_cart():
    """Agrega un producto al carrito o aumenta su cantidad en 1."""
    data    = request.get_json()
    pid     = data.get('id')
    product = next((p for p in PRODUCTS if p['id'] == pid), None)
    if not product:
        return jsonify({'ok': False}), 404
    cart     = get_cart()
    existing = next((i for i in cart if i['id'] == pid), None)
    if existing:
        existing['qty'] += 1
    else:
        cart.append({
            'id':       pid,
            'name':     product['name'],
            'price':    product['price'],
            'qty':      1,
            'material': product['material'],
        })
    session['cart'] = cart
    return jsonify({'ok': True, 'count': cart_count()})

@app.route('/api/cart/remove', methods=['POST'])
def remove_from_cart():
    """Elimina un producto del carrito por completo."""
    pid = request.get_json().get('id')
    session['cart'] = [i for i in get_cart() if i['id'] != pid]
    return jsonify({'ok': True, 'count': cart_count()})

@app.route('/api/cart/update', methods=['POST'])
def update_cart():
    """Actualiza la cantidad de un producto en el carrito."""
    data = request.get_json()
    pid  = data.get('id')
    qty  = data.get('qty', 1)
    cart = get_cart()
    for item in cart:
        if item['id'] == pid:
            item['qty'] = max(1, qty)   # Mínimo 1, nunca 0
    session['cart'] = cart
    total = sum(i['price'] * i['qty'] for i in cart)
    return jsonify({'ok': True, 'count': cart_count(), 'total': total})

@app.route('/api/newsletter', methods=['POST'])
def newsletter():
    """
    Registra un email para el newsletter.
    ✏️  En el futuro puedes conectar aquí Mailchimp, Sendinblue u otro servicio.
    """
    # TODO: Guardar el email en base de datos o enviarlo a tu servicio de email marketing
    email = request.get_json().get('email', '')
    print(f"[Newsletter] Nuevo suscriptor: {email}")   # Aparece en la terminal mientras corres la app
    return jsonify({'ok': True, 'message': 'Registrado. Serás el primero en saber.'})

@app.route('/api/contacto', methods=['POST'])
def contacto_send():
    """
    Recibe el formulario de contacto.
    ✏️  En el futuro puedes conectar aquí smtplib o SendGrid para enviar emails reales.
    """
    data = request.get_json()
    # TODO: Enviar email real con los datos del formulario
    print(f"[Contacto] Mensaje de {data.get('name')} — {data.get('email')}")
    return jsonify({'ok': True, 'message': 'Mensaje recibido. Te contactamos pronto.'})


# ════════════════════════════════════════════════════════════════════════════
#  PUNTO DE ENTRADA
#  debug=True → muestra errores detallados y recarga automáticamente al guardar.
#  ✏️  Cambia debug=False antes de subir a producción (hosting real).
# ════════════════════════════════════════════════════════════════════════════

if __name__ == '__main__':
    app.run(debug=True, port=5000)
