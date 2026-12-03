# Sistema de Gestión de Inventario

Aplicación de escritorio para administrar productos, clientes y ventas. El proyecto combina una interfaz gráfica desarrollada con **CustomTkinter**, una API REST construida con **FastAPI** y persistencia local mediante **SQLite**.

## Características principales

### Productos
- Alta de productos con nombre, precio y cantidad de stock.
- Listado del catálogo con identificador, precio y stock disponible.
- Edición de los datos de un producto.
- Eliminación de productos.
- Búsqueda por coincidencia parcial del nombre (sin distinguir mayúsculas y minúsculas).
- Consulta individual de un producto por su identificador.

### Clientes
- Registro de clientes con nombre, correo electrónico y teléfono.
- Listado de clientes registrados.
- Búsqueda exacta por correo electrónico, ignorando mayúsculas y espacios externos.
- Validación para evitar registrar un correo que ya esté asociado a otro cliente.
- Eliminación de clientes, siempre que no tengan ventas asociadas.

### Ventas
- Búsqueda y selección del cliente mediante su correo electrónico.
- Búsqueda de productos por nombre y selección entre los resultados.
- Incorporación de productos y cantidades a un carrito.
- Acumulación de cantidades cuando se agrega más de una vez el mismo producto.
- Validación del stock disponible antes de agregar artículos al carrito.
- Botón **Limpiar carrito**, visible solamente cuando el carrito contiene productos.
- Cálculo del total de la operación.
- Confirmación y registro de la venta.
- Descuento automático del stock al confirmar una venta.
- Historial de ventas con cliente, fecha, total y detalle de artículos.

> La acción **Limpiar carrito** vacía solamente los artículos de la venta en preparación. No modifica el stock, porque todavía no se ha confirmado ninguna venta.

## Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python | Lenguaje principal |
| CustomTkinter | Interfaz gráfica de escritorio |
| FastAPI | API REST |
| Uvicorn | Servidor ASGI para ejecutar la API |
| SQLite | Base de datos local |
| Pydantic | Validación de datos y esquemas de entrada/salida |
| Requests | Comunicación HTTP entre la interfaz y la API |

Las versiones de las dependencias se encuentran fijadas en `requirements.txt`.

## Arquitectura del proyecto

El código está organizado separando la interfaz de usuario y la API:

- **Frontend:** contiene la ventana principal, navegación, vistas, componentes y servicios que realizan las peticiones HTTP.
- **Backend:** contiene la API FastAPI, rutas, controladores, modelos y esquemas de validación.
- **Base de datos:** SQLite almacena los datos de productos, clientes, ventas y detalles de venta.

La interfaz se comunica con la API local mediante HTTP en `http://127.0.0.1:8000`.

## Estructura de carpetas

```text
Proyecto_tp_Final_Inventario/
│
├── app/
│   ├── controllers/
│   │   └── product_controller.py
│   ├── models/
│   │   ├── customer.py
│   │   ├── product.py
│   │   └── sale.py
│   ├── routes/
│   │   ├── customer_routes.py
│   │   ├── product_routes.py
│   │   └── sale_routes.py
│   ├── views/
│   │   ├── customer_schema.py
│   │   ├── product_schema.py
│   │   └── sale_schema.py
│   └── database.py
│
├── frontend/
│   ├── components/
│   │   ├── cards.py
│   │   ├── forms.py
│   │   └── sidebar.py
│   ├── services/
│   │   ├── customer_service.py
│   │   ├── product_service.py
│   │   └── sale_service.py
│   ├── views/
│   │   ├── customer_view.py
│   │   ├── product_view.py
│   │   └── sale_view.py
│   ├── api_service.py
│   ├── app.py
│   └── config.py
│
├── inventory.db
├── launcher.py
├── main.py
├── run_gui.py
├── requirements.txt
├── .gitignore
├── DETALLE_Y_COMPARACION.md
├── COMPARACION_CODIGO.diff
└── Estructura.png
```

Los archivos `__init__.py` y los directorios `__pycache__` no se muestran en este esquema para mantenerlo legible.

## Requisitos

- Python instalado y disponible desde la terminal.
- `pip` para instalar las dependencias.
- Windows, Linux o macOS con soporte para Tkinter. El proyecto incluye configuración de interfaz y comandos de ejemplo para Windows.
- Puerto local `8000` disponible para la API.

No es necesario instalar un servidor de base de datos independiente: SQLite utiliza un archivo local.

## Instalación

### 1. Descargar o clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
cd Proyecto_tp_Final_Inventario
```

También se puede descargar el ZIP desde GitHub y extraer su contenido.

### 2. Crear un entorno virtual

Windows:

```powershell
py -m venv .venv
```

Linux o macOS:

```bash
python3 -m venv .venv
```

### 3. Activar el entorno virtual

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Windows CMD:

```bat
.venv\Scripts\activate.bat
```

Git Bash en Windows:

```bash
source .venv/Scripts/activate
```

Linux o macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar las dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Si la instalación de Tkinter no está disponible en el sistema, deberá instalarse mediante el gestor de paquetes correspondiente a ese sistema operativo.

## Ejecución

### Opción recomendada: iniciar todo con un solo comando

Desde la carpeta raíz del proyecto y con el entorno virtual activado:

```bash
python launcher.py
```

`launcher.py` inicia la API en segundo plano, espera a que responda el endpoint de productos y luego abre la ventana principal de la aplicación.

La API utiliza:

```text
http://127.0.0.1:8000
```

Si el puerto 8000 está ocupado, el inicio de la API puede fallar. Cerrá el proceso que lo esté utilizando o liberá ese puerto antes de volver a ejecutar el programa.

### Opción alternativa: iniciar backend y frontend por separado

1. Abrí una terminal en la carpeta raíz y activá el entorno virtual.
2. Iniciá la API:

```bash
python main.py
```

3. Dejá esa terminal abierta.
4. Abrí una segunda terminal en la misma carpeta, activá el entorno virtual e iniciá la interfaz:

```bash
python run_gui.py
```

`run_gui.py` inicia solamente la interfaz. Por eso, la API debe estar funcionando previamente.

## Documentación interactiva de la API

Con el backend en ejecución, FastAPI ofrece documentación interactiva:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

Desde Swagger UI se pueden consultar y probar los endpoints.

## Endpoints disponibles

Todos los endpoints se sirven en `http://127.0.0.1:8000`.

### Productos — `/products`

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/products/` | Lista los productos |
| GET | `/products/{product_id}` | Obtiene un producto por ID |
| GET | `/products/search?name=texto` | Busca productos por coincidencia parcial del nombre |
| POST | `/products/` | Crea un producto |
| PUT | `/products/{product_id}` | Actualiza un producto |
| DELETE | `/products/{product_id}` | Elimina un producto |

Ejemplo de cuerpo para crear o actualizar un producto:

```json
{
  "name": "Remera",
  "price": 12500.0,
  "stock": 20
}
```

Validaciones del esquema:
- `name`: texto obligatorio, entre 1 y 100 caracteres.
- `price`: número mayor que cero.
- `stock`: entero mayor o igual que cero.

### Clientes — `/customers`

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/customers/` | Lista los clientes |
| GET | `/customers/search?email=correo` | Busca un cliente por correo electrónico exacto |
| POST | `/customers/` | Registra un cliente |
| DELETE | `/customers/{customer_id}` | Elimina un cliente si no tiene ventas asociadas |

Ejemplo de cuerpo para registrar un cliente:

```json
{
  "name": "Juan Pérez",
  "email": "juan@example.com",
  "phone": "11-1234-5678"
}
```

El nombre y el correo son obligatorios. El teléfono es opcional. El modelo evita registrar un correo que ya exista.

### Ventas — `/sales`

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/sales/` | Lista las ventas con sus detalles |
| POST | `/sales/` | Registra una venta |

Ejemplo de cuerpo para registrar una venta:

```json
{
  "customer_id": 1,
  "items": [
    {
      "product_id": 1,
      "quantity": 2
    },
    {
      "product_id": 3,
      "quantity": 1
    }
  ]
}
```

La API verifica que el cliente y los productos existan y que haya stock suficiente. Calcula los subtotales y el total utilizando los precios almacenados para los productos, registra la venta y sus detalles, y descuenta las cantidades vendidas del stock.

La operación se ejecuta dentro de una transacción SQLite: si ocurre un error durante el registro, se revierte la operación.

## Base de datos

La base de datos se implementa con SQLite y se denomina `inventory.db`. La inicialización se realiza al iniciar la aplicación FastAPI mediante `init_db()`.

Contiene cuatro tablas:

| Tabla | Propósito |
|---|---|
| `products` | Datos de productos: nombre, precio y stock |
| `customers` | Datos de clientes: nombre, correo y teléfono |
| `sales` | Cabecera de cada venta: cliente, fecha y total |
| `sale_details` | Productos, cantidades, precio unitario y subtotal de cada venta |

### Relaciones

- Un cliente puede tener varias ventas.
- Una venta pertenece a un cliente.
- Una venta puede contener varios detalles.
- Cada detalle referencia un producto.
- `sale_details` relaciona las ventas con los productos y guarda la cantidad y los importes aplicados en la operación.

Las claves foráneas protegen la integridad de los datos. Un cliente con ventas asociadas no puede eliminarse y un producto utilizado en un detalle de venta no puede eliminarse.

### Ubicación del archivo de base de datos

El código define `DB_NAME = "inventory.db"` como ruta relativa. Por lo tanto, SQLite crea o utiliza ese archivo en el directorio de trabajo desde el que se ejecuta el proceso. Para mantener una única base de datos, ejecutá los comandos desde la carpeta raíz del proyecto.

El ZIP incluye un archivo `inventory.db`. Si se desea comenzar con una base nueva, primero se debe realizar una copia de seguridad y luego retirar o renombrar el archivo existente; la aplicación creará las tablas al iniciar la API.

## Flujo básico de una venta

1. Registrar o seleccionar un cliente mediante su correo electrónico.
2. Buscar un producto por su nombre o por una parte del nombre.
3. Seleccionar el producto e indicar una cantidad.
4. Agregarlo al carrito. La aplicación consulta el stock actualizado y controla que la cantidad disponible alcance.
5. Repetir la búsqueda para incorporar otros productos. Si se agrega nuevamente un producto ya incluido, se acumula su cantidad.
6. Si se desea cancelar la preparación, utilizar **Limpiar carrito**. Esta acción no afecta el inventario.
7. Confirmar la venta.
8. La API registra la venta, guarda sus detalles y descuenta el stock.
9. El historial se actualiza para mostrar la operación registrada.

## Solución de problemas

### La interfaz informa que no puede conectarse con la API

- Verificá que la API esté iniciada.
- Comprobá que la dirección `http://127.0.0.1:8000` sea accesible.
- Revisá que el puerto 8000 esté libre.
- Si ejecutás `run_gui.py`, recordá iniciar antes `main.py`.

### No se abre la ventana gráfica

- Comprobá que el entorno virtual esté activado.
- Verificá que las dependencias se hayan instalado correctamente.
- Comprobá que Tkinter esté disponible en la instalación de Python.

### No se puede eliminar un cliente o producto

La base de datos utiliza claves foráneas. No permite eliminar clientes que tengan ventas asociadas ni productos que estén referenciados en detalles de ventas. Esto protege el historial de operaciones.

### La base de datos no parece ser la esperada

Verificá desde qué carpeta ejecutaste el programa. Como `inventory.db` se configura con una ruta relativa, ejecutar desde otro directorio puede hacer que se utilice o cree otro archivo de base de datos.

## Consideraciones para publicar en GitHub

- No es recomendable subir el entorno virtual `.venv/`; cada persona debe crearlo e instalar las dependencias desde `requirements.txt`.
- El archivo `.gitignore` incluido excluye entornos virtuales y archivos de caché de Python.
- Antes de publicar `inventory.db`, revisá si contiene datos personales, comerciales o de prueba que no deban hacerse públicos. Si contiene información privada, no la subas al repositorio.
- Conservá una copia de seguridad de la base de datos antes de modificarla o reemplazarla.
- No se incluye en el proyecto una configuración de despliegue remoto: la aplicación está configurada para trabajar con una API local en `127.0.0.1`.

## Licencia

Este repositorio no incluye un archivo de licencia. Si se desea permitir la reutilización o distribución del código, se debe agregar una licencia y definir sus condiciones.

---

**Proyecto:** Sistema de Gestión de Inventario  
**Backend:** FastAPI + SQLite  
**Frontend:** CustomTkinter  
**Ejecución principal:** `python launcher.py`
