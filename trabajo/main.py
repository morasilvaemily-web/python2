from fastapi import FastAPI, HTTPException
from modelos.clientes import Cliente, ClienteCrear, ClienteEditar, Factura, Transaccion

app = FastAPI()

# Listas que funcionan como tu Base de Datos
lista_clientes: list[Cliente] = []
lista_facturas: list[Factura] = []
lista_transacciones: list[Transaccion] = []

# --- 1. RUTAS DE CLIENTES (TUS CÓDIGOS ORIGINALES COMPLETOS) ---

@app.get("/clientes")
async def listar_clientes():
    return {"clientes": lista_clientes}

@app.get("/clientes/{id}")
async def obtener_cliente(id: int):
    for cliente in lista_clientes:
        if cliente.id == id:
            return cliente
    raise HTTPException(status_code=404, detail="Cliente no encontrado")

@app.post("/clientes", response_model=Cliente)
async def crear_clientes(datos_cliente: ClienteCrear):
    cliente_val = Cliente.model_validate(datos_cliente.model_dump())
    cliente_val.id = len(lista_clientes) + 1
    lista_clientes.append(cliente_val)
    return cliente_val

@app.put("/clientes/{id}")
def editar_clientes(id: int, datos_cliente: ClienteEditar):
    for i, obj_cliente in enumerate(lista_clientes):
        if obj_cliente.id == id:
            cliente_val = Cliente.model_validate(datos_cliente.model_dump())
            cliente_val.id = id
            lista_clientes[i] = cliente_val 
            return {"mensaje": "cliente editado.", "Cliente": cliente_val}
    raise HTTPException(status_code=404, detail="Cliente no encontrado")

@app.delete("/clientes/{id}")
def eliminar_clientes(id: int):
    for i, obj_cliente in enumerate(lista_clientes):
        if obj_cliente.id == id:
            obj_eliminado = lista_clientes.pop(i)
            return {"mensaje": "cliente eliminado.", "cliente": obj_eliminado}
    raise HTTPException(status_code=404, detail="Cliente no encontrado")

# --- 2. RUTAS DE TRANSACCIONES ---

@app.post("/transacciones")
async def crear_transaccion(datos: Transaccion):
    datos.id = len(lista_transacciones) + 1
    lista_transacciones.append(datos)
    return {"mensaje": "Transacción creada", "transaccion": datos}

@app.get("/transacciones")
async def listar_transacciones():
    return {"transacciones": lista_transacciones}

# --- 3. RUTAS DE FACTURAS (CONECTADAS A CLIENTES) ---

@app.post("/facturas")
async def crear_factura(datos_factura: Factura):
    # Validar que el cliente de la factura exista en la lista de clientes
    cliente_encontrado = None
    for c in lista_clientes:
        if c.id == datos_factura.cliente_id:
            cliente_encontrado = c
            break
    
    if not cliente_encontrado:
        raise HTTPException(status_code=404, detail="No puedes crear factura: El cliente no existe")

    # ID de Factura y cálculo
    datos_factura.id = len(lista_facturas) + 1
    datos_factura.calcular_total()
    
    lista_facturas.append(datos_factura)
    return {
        "mensaje": "Factura generada exitosamente",
        "cliente": cliente_encontrado.nombre,
        "factura": datos_factura
    }

@app.get("/facturas")
async def listar_facturas():
    return {"facturas": lista_facturas}

@app.get("/facturas/{id}")
async def buscar_factura_detalle(id: int):
    for f in lista_facturas:
        if f.id == id:
            # Buscamos el cliente para mostrar el nombre
            for c in lista_clientes:
                if c.id == f.cliente_id:
                    return {"factura": f, "nombre_cliente": c.nombre}
    raise HTTPException(status_code=404, detail="Factura no encontrada")