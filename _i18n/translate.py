# -*- coding: utf-8 -*-
import re, glob, io, sys

T = {
 # --- base.html nav & chrome ---
 "Dashboard": "Panel",
 "POS Terminal": "Terminal POS",
 "New sale / checkout": "Nueva venta / cobro",
 "Reports": "Informes",
 "Analytics": "Analítica",
 "Users": "Usuarios",
 "Staff accounts": "Cuentas de personal",
 "Backup": "Copias de seguridad",
 "DB snapshots & cloud": "Instantáneas BD y nube",
 "Settings": "Configuración",
 "Store config": "Config. de la tienda",
 "Sales": "Ventas",
 "Products, orders & inventory": "Productos, pedidos e inventario",
 "Products": "Productos",
 "Manage catalog": "Gestionar catálogo",
 "Orders": "Pedidos",
 "Sales history": "Historial de ventas",
 "Invoices": "Facturas",
 "Print receipts": "Imprimir tickets",
 "Inventory": "Inventario",
 "Stock levels": "Niveles de stock",
 "Customers": "Clientes",
 "CRM & loyalty": "CRM y fidelización",
 "Sign Out": "Cerrar sesión",
 "Loading...": "Cargando...",
 "Toggle theme": "Cambiar tema",
 "Fullscreen": "Pantalla completa",
 "User": "Usuario",
 "Python Edition": "Edición Python",
 # --- common words ---
 "Total": "Total",
 "Subtotal": "Subtotal",
 "Discount": "Descuento",
 "Tax": "Impuesto",
 "Date": "Fecha",
 "Payment": "Pago",
 "Customer": "Cliente",
 "Cashier": "Cajero",
 "Status": "Estado",
 "Actions": "Acciones",
 "Name": "Nombre",
 "Email": "Correo electrónico",
 "Phone": "Teléfono",
 "Price": "Precio",
 "Cost": "Coste",
 "Quantity": "Cantidad",
 "Search": "Buscar",
 "Filter": "Filtrar",
 "Reset": "Restablecer",
 "Save": "Guardar",
 "Cancel": "Cancelar",
 "Close": "Cerrar",
 "Delete": "Eliminar",
 "Edit": "Editar",
 "Add": "Añadir",
 "Create": "Crear",
 "Update": "Actualizar",
 "From": "Desde",
 "To": "Hasta",
 "All": "Todos",
 "None": "Ninguno",
 "Yes": "Sí",
 "No": "No",
 "Today": "Hoy",
 "Yesterday": "Ayer",
 "This Week": "Esta semana",
 "This Month": "Este mes",
 "Items": "Artículos",
 "Receipt": "Ticket",
 "Change": "Cambio",
 "Cash": "Efectivo",
 "Card": "Tarjeta",
 "Wallet": "Monedero",
 "Error": "Error",
 "Success": "Éxito",
}

def tr_exact(s):
    s2 = s.strip()
    if s2 in T:
        return T[s2]
    return None

PHRASES = [
 # dashboard
 ("Today's Revenue", "Ingresos de hoy"),
 ("Today's Orders", "Pedidos de hoy"),
 ("Today's Hourly Sales", "Ventas por hora de hoy"),
 ("yesterday", "ayer"),
 ("this week", "esta semana"),
 ("items sold", "artículos vendidos"),
 ("Inventory Value", "Valor del inventario"),
 ("at cost", "a coste"),
 ("Low Stock Alerts", "Alertas de stock bajo"),
 ("Needs restocking", "Necesita reposición"),
 ("All healthy", "Todo en niveles saludables"),
 ("Revenue Over Time", "Ingresos en el tiempo"),
 ("Sales by Category", "Ventas por categoría"),
 ("Top Products", "Productos más vendidos"),
 ("By revenue", "Por ingresos"),
 ("No sales yet", "Aún no hay ventas"),
 ("Payment Methods", "Métodos de pago"),
 ("No payments yet", "Aún no hay pagos"),
 ("Recent Orders", "Pedidos recientes"),
 ("Latest transactions", "Últimas transacciones"),
 ("View all →", "Ver todo →"),
 ("Order #", "Pedido #"),
 ("When", "Cuándo"),
 ("Low Stock", "Stock bajo"),
 ("Manage →", "Gestionar →"),
 ("All stock levels healthy", "Todos los niveles de stock son saludables"),
 ("Order Details", "Detalle del pedido"),
 ("ea", "ud."),
 # app.py flashes
 ("Admin access required", "Se requiere acceso de administrador"),
 ("Welcome back,", "Bienvenido de nuevo,"),
 ("Invalid email or password", "Correo electrónico o contraseña no válidos"),
 ("You have been logged out", "La sesión se ha cerrado correctamente"),
 ("All fields are required", "Todos los campos son obligatorios"),
 ("Passwords do not match", "Las contraseñas no coinciden"),
 ("Password must be at least 6 characters", "La contraseña debe tener al menos 6 caracteres"),
 ("Email already registered", "Este correo electrónico ya está registrado"),
 ("Registration successful! You can now log in.", "¡Registro completado! Ya puede iniciar sesión."),
 ("No account found with that email", "No se encontró ninguna cuenta con ese correo electrónico"),
 ("Could not send email. SMTP not configured. Contact your admin.", "No se pudo enviar el correo. SMTP no configurado. Contacte con su administrador."),
 ("OTP sent to", "OTP enviado a"),
 ("Invalid or expired OTP", "OTP no válido o caducado"),
 ("Password reset successful! You can now log in.", "¡Contraseña restablecida! Ya puede iniciar sesión."),
 ("Email already in use", "El correo electrónico ya está en uso"),
 ("User created", "Usuario creado"),
 ("User not found", "Usuario no encontrado"),
 ("Name and email are required", "El nombre y el correo electrónico son obligatorios"),
 ("User updated", "Usuario actualizado"),
 ("You cannot delete yourself", "No puede eliminarse a sí mismo"),
 ("User deleted", "Usuario eliminado"),
 ("You cannot deactivate yourself", "No puede desactivarse a sí mismo"),
 ("activated", "activado"),
 ("deactivated", "desactivado"),
 ("Backup created:", "Copia de seguridad creada:"),
 ("Backup failed:", "Error al crear la copia de seguridad:"),
 ("Database file not found", "No se encontró el archivo de la base de datos"),
 ("Invalid backup file", "Archivo de copia de seguridad no válido"),
 ("Deleted", "Eliminado"),
 ("Google Drive Client ID and Secret must be configured in Settings", "El ID de cliente y el secreto de Google Drive deben configurarse en Configuración"),
 ("Authorization code is required", "Se requiere el código de autorización"),
 ("Google Drive connected successfully!", "¡Google Drive conectado correctamente!"),
 ("Token exchange failed:", "Error al intercambiar el token:"),
 ("Google Drive not connected. Click 'Connect to Google Drive' first.", "Google Drive no está conectado. Pulse primero «Conectar con Google Drive»."),
 ("Uploaded", "Subido"),
 ("to Google Drive (ID:", "a Google Drive (ID:"),
 ("Upload failed:", "Error al subir:"),
 ("Product created successfully", "Producto creado correctamente"),
 ("Product updated", "Producto actualizado"),
 ("Product deleted", "Producto eliminado"),
 ("Category created", "Categoría creada"),
 ("Cannot delete:", "No se puede eliminar:"),
 ("products still in this category", "productos siguen en esta categoría"),
 ("Category deleted", "Categoría eliminada"),
 ("Product not found", "Producto no encontrado"),
 ("Stock adjusted:", "Stock ajustado:"),
 ("Customer added", "Cliente añadido"),
 ("Customer updated", "Cliente actualizado"),
 ("Customer deleted", "Cliente eliminado"),
 ("Settings saved successfully", "Configuración guardada correctamente"),
 ("Cart is empty", "El carrito está vacío"),
 ("Insufficient stock for", "Stock insuficiente para"),
 ("Not found", "No encontrado"),
 # pos.js
 ("Checkout failed", "Error al cobrar"),
 ("Complete Sale", "Completar venta"),
 ("Insufficient cash received", "El efectivo recibido es insuficiente"),
 ("Processing...", "Procesando..."),
 ("Scan barcode...", "Escanear código de barras..."),
]

ATTRS = ('placeholder', 'aria-label', 'title', 'alt', 'content', 'value')

def is_codeish(t):
    return bool(re.search(r'[{}<>;=]|lucide|data-|document|function|const |var |innerHTML|querySelector|getElementById|=>|\bif\b|classList|fetch\(|async ', t))

def translate_text(t):
    """t: raw inner text (may contain jinja). Returns translated or None."""
    stripped = t.strip()
    if not stripped or len(stripped) < 2:
        return None
    if is_codeish(stripped):
        return None
    exact = tr_exact(stripped)
    if exact:
        lead = t[:len(t)-len(t.lstrip())]
        trail = t[len(t.rstrip()):]
        return lead + exact + trail
    # multiword phrase?
    words = stripped.split()
    if len(words) < 2:
        return None
    best = None
    for en, es in PHRASES:
        if en.lower() in stripped.lower():
            best = (en, es)
            break
    if not best:
        return None
    out = stripped
    # apply all matching phrases (longest first)
    matches = sorted([(e, s) for e, s in PHRASES if e.lower() in out.lower()], key=lambda x: -len(x[0]))
    for en, es in matches:
        out = re.sub(re.escape(en), lambda m: es if m.group(0)[0].isupper() else es.lower(), out, flags=re.IGNORECASE)
    if out == stripped:
        return None
    lead = t[:len(t)-len(t.lstrip())]
    trail = t[len(t.rstrip()):]
    return lead + out + trail

def attr_value_translation(v):
    exact = tr_exact(v)
    if exact:
        return exact
    if len(v.split()) < 2 or is_codeish(v):
        return None
    out = v
    matches = sorted([(e, s) for e, s in PHRASES if e.lower() in out.lower()], key=lambda x: -len(x[0]))
    for en, es in matches:
        out = re.sub(re.escape(en), lambda m: es if m.group(0)[0].isupper() else es.lower(), out, flags=re.IGNORECASE)
    return out if out != v else None

def process_html(path):
    src = open(path, encoding='utf-8').read()
    changes = []
    # text nodes
    def repl_node(m):
        pre, inner, post = m.group(1), m.group(2), m.group(3)
        tr = translate_text(inner)
        if tr is not None:
            changes.append((inner.strip(), tr.strip()))
            return pre + tr + post
        return m.group(0)
    src = re.sub(r'(>)([^<>]+)(<)', repl_node, src)
    # attributes
    def repl_attr(m):
        q = m.group(2) or m.group(4)
        v = m.group(3)
        tr = attr_value_translation(v)
        if tr is not None:
            changes.append(('@'+v, '@'+tr))
            return f'{m.group(1)}="{tr}"'
        return m.group(0)
    src = re.sub(r'\b(' + '|'.join(ATTRS) + r')\s*=\s*(["\'])(.*?)\2', repl_attr, src)
    open(path, 'w', encoding='utf-8').write(src)
    return changes

def process_py(path):
    src = open(path, encoding='utf-8').read()
    changes = []
    def repl(m):
        quote, inner = m.group(1), m.group(2)
        if quote == "'":
            q2 = '"'
        else:
            q2 = "'"
        # try exact
        ex = tr_exact(inner)
        if ex is not None:
            changes.append((inner, ex)); return f'"{ex}"'
        if len(inner.split()) < 2 or is_codeish(inner):
            return m.group(0)
        out = inner
        matches = sorted([(e, s) for e, s in PHRASES if e.lower() in out.lower()], key=lambda x: -len(x[0]))
        for en, es in matches:
            out = re.sub(re.escape(en), lambda mm: es if mm.group(0)[0].isupper() else es.lower(), out, flags=re.IGNORECASE)
        if out == inner:
            return m.group(0)
        changes.append((inner, out))
        body = out.replace('\\', '\\\\').replace('"', '\\"') if quote != '"' else out
        return f'"{body}"'
    src = re.sub(r'''(['"])((?:[^'"\\\n]|\\.)+)\1''', repl, src)
    open(path, 'w', encoding='utf-8').write(src)
    return changes

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'html'
    files = sys.argv[2:]
    import sys
    total = 0
    for f in files:
        ch = process_html(f) if mode == 'html' else process_py(f)
        print(f'== {f}: {len(ch)} changes')
        for a, b in ch:
            print(f'   {a!r} -> {b!r}')
        total += len(ch)
    print('TOTAL', total)
