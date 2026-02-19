TARIFAS = {"desarrollo": 2000, "soporte": 500, "consultoria": 200, "auditoria": 1500}

def procesar_sistema_ventas(cliente, *servicios, callback, **datos_registro):
    subtotal = sum(TARIFAS.get(s) for s in servicios)
        
    descuento_aplicado = 0.70 if len(servicios) == 2 else 1.0
    total = subtotal * descuento_aplicado
    
    print(f"\n--- FICHA CLIENTE: {cliente.upper()} ---")
    for k, v in datos_registro.items():
        print(f"{k.replace('_', ' ').capitalize()}: {v}")
    
    factura = {
        "servicios": ", ".join(servicios),
        "monto_base": subtotal,
        "ahorro": subtotal * (1 - descuento_aplicado),
        "total_final": total
    }
    
    resumen = (
        "\n--- DETALLE DE FACTURA ---\n"
        "Conceptos: {servicios}\n"
        "Subtotal: ${monto_base} USD\n"
        "Descuento aplicado: -${ahorro:.2f} USD\n"
        "TOTAL A PAGAR: ${total_final:.2f} USD"
    )
    print(resumen.format(**factura)) 
    callback(cliente)

def solicitar_dato(mensaje, es_email=False, es_numerico=False):
    while True:
        valor = input(mensaje).strip()
        if not valor:
            print("Error: Este campo es obligatorio.")
            continue
        if es_email and "@" not in valor:
            print("Error: El correo debe contener un '@'.")
            continue
        if es_numerico and not valor.isdigit():
            print("Error: Este campo solo permite números.")
            continue
        return valor
    
print("--- BIENVENIDO AL PORTAL DE SERVICIOS ---")

nombre = solicitar_dato("Empresa/Cliente: ")
id_cliente = solicitar_dato("ID/Documento: ", es_numerico=True)
mail = solicitar_dato("Correo: ", es_email=True)
ciudad = solicitar_dato("Ciudad: ")
direccion = solicitar_dato("Dirección: ")
tel = solicitar_dato("Teléfono: ", es_numerico=True)

print("\n--- NUESTROS SERVICIOS Y TARIFAS ---")
menu_servicios = list(TARIFAS.keys())

for i, servicio in enumerate(menu_servicios, 1):
    print(f"{i}. {servicio.capitalize()} (${TARIFAS[servicio]} USD)")

while True:
    print("\nPROMO: 30% OFF contratando exactamente 2 servicios.")
    entrada = input("Escribe los números de los servicios deseados (separados por coma): ")
    
    indices_str = [s.strip() for s in entrada.split(",") if s.strip()]
    
    seleccion_nombres = []
    error_encontrado = False

    if not indices_str:
        print("Debes escoger al menos un número."),
        continue

    for idx in indices_str:
        if idx.isdigit() and 1 <= int(idx) <= len(menu_servicios):
            nombre_servicio = menu_servicios[int(idx) - 1]
            seleccion_nombres.append(nombre_servicio)
        else:
            print(f"Error: El número '{idx}' no es una opción válida.")
            error_encontrado = True
            break
    
    if not error_encontrado:
        break

enviar_alerta = lambda cli: print(f"\nSistema: Factura generada para {cli}.")

procesar_sistema_ventas(
    nombre, 
    *seleccion_nombres, 
    callback=enviar_alerta, 
    id_fiscal=id_cliente,
    email_contacto=mail, 
    ubicacion=ciudad,
    direccion=direccion,
    telefono=tel
)