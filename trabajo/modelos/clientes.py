from pydantic import BaseModel

class ClientBase(BaseModel):
    nombre: str
    edad: int
    descripcion: str | None

class ClienteCrear(ClientBase):
    pass

class ClienteEditar(ClientBase):
    pass

class Cliente(ClientBase):
    id: int | None = None

# --- MODELOS DE FACTURACIÓN (LO NUEVO) ---

class Transaccion(BaseModel):
    id: int | None = None
    cantidad: int
    vr_unitario: float
    descripcion: str

class Factura(BaseModel):
    id: int | None = None
    cliente_id: int 
    transacciones: list[Transaccion] = []
    total: float = 0.0

    # Método para calcular total
    def calcular_total(self):
        suma = 0
        for t in self.transacciones:
            suma += t.cantidad * t.vr_unitario
        self.total = suma
        return self.total