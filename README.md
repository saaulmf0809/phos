# 🖤 PHOS Joyería — Manual de configuración

> "Lo esencial nunca grita."

---

## ⚡ Instalación rápida

```bash
pip install flask
python app.py
```

Abre en tu navegador: **http://localhost:5000**

---

## 📁 Estructura del proyecto

```
phos/
├── app.py                ← ⭐ Archivo principal. Aquí configuras TODO.
├── requirements.txt      ← Dependencias (solo Flask)
├── templates/
│   ├── base.html         ← Layout compartido: navbar, footer, estilos globales
│   ├── index.html        ← Página de inicio (Hero, Categorías, Destacados)
│   ├── coleccion.html    ← Catálogo filtrable por categoría
│   ├── producto.html     ← Detalle individual de una pieza
│   ├── nosotros.html     ← Historia y valores de la marca
│   ├── carrito.html      ← Carrito + botones de pedido por WhatsApp/Email
│   └── contacto.html     ← Formulario de contacto
└── static/
    └── products/         ← 📸 AQUÍ van tus fotos de productos
```

---

## ✏️ Las 5 cosas que más vas a querer cambiar

### 1. Tu número de WhatsApp y correo
En `app.py`, líneas 18–19:
```python
WHATSAPP_NUMBER = "5545772852"
CONTACT_EMAIL   = "phos.jewerly@gmail.com"
```

### 2. El eslogan
En `app.py`, línea 27:
```python
SLOGAN = "Lo esencial nunca grita."
```

### 3. Agregar un producto nuevo
En `app.py`, dentro de la lista `PRODUCTS`, copia este bloque y pégalo al final:
```python
{
    "id": 9,                          # ← Número único, siempre el siguiente
    "name": "Nombre de tu pieza",
    "category": "collares",           # ← collares | anillos | pulseras
    "price": 750,
    "original_price": None,           # ← Pon el precio original si hay descuento
    "image": "nombre-foto.jpg",       # ← Archivo en static/products/
    "material": "Plata 925",          # ← "Plata 925" o "Acero inoxidable"
    "description": "Descripción de la pieza.",
    "featured": True,                 # ← True = aparece en la home
    "new": True,                      # ← True = badge "Nuevo"
},
```

### 4. Agregar fotos de productos
1. Crea la carpeta `static/products/`
2. Coloca tus fotos ahí (JPG o WebP recomendado)
3. En el producto, cambia `"image": "nombre-foto.jpg"`
4. En `templates/producto.html`, busca el comentario `✏️ Para agregar la foto real` y sigue las instrucciones ahí mismo

### 5. Cambiar colores del sitio
En `templates/base.html`, busca la sección `VARIABLES DE DISEÑO` (~línea 30):
```css
--black:  #080808;   /* Fondo principal */
--gold:   #c9a96e;   /* Acento dorado */
--cream:  #f0ece2;   /* Títulos */
```

---

## 🛒 Cómo funciona el checkout (sin pasarela de pago)

El cliente llena su carrito → hace clic en **"Enviar pedido por WhatsApp"** o **"Enviar pedido por correo"**. El sistema genera el resumen automáticamente y lo manda directo a ti.

**No se cobra nada en el sitio.** Tú coordinas pago y envío de forma personalizada.

Para cambiar el texto que ve el cliente antes de enviar:
→ En `templates/carrito.html`, busca el comentario `CHECKOUT PERSONALIZADO PHOS`

---

## 🌐 Páginas y URLs

| URL                       | Página                        |
|---------------------------|-------------------------------|
| `/`                       | Inicio                        |
| `/coleccion`              | Catálogo completo             |
| `/coleccion/collares`     | Solo collares                 |
| `/coleccion/anillos`      | Solo anillos                  |
| `/coleccion/pulseras`     | Solo pulseras                 |
| `/producto/1`             | Detalle del producto con id=1 |
| `/nosotros`               | Historia de la marca          |
| `/carrito`                | Carrito de compras            |
| `/contacto`               | Formulario de contacto        |

---

## 🚀 Próximos pasos cuando quieras crecer

- **Agregar fotos reales** → carpeta `static/products/`
- **Subir a internet** → Railway.app o Render.com (gratis, conectas tu GitHub)
- **Emails automáticos** → agrega `smtplib` o SendGrid en `app.py` → `contacto_send()`
- **Base de datos** → reemplaza la lista `PRODUCTS` con SQLite usando Flask-SQLAlchemy
- **Panel de admin** → instala Flask-Admin para gestionar productos sin tocar código
- **Dominio propio** → compra en Namecheap o GoDaddy y conecta a tu hosting
