**Alta de Categoría (`POST /categorias/`)**

JSON

```
{
  "codigo": "MUE-01",
  "descripcion": "Muebles de Oficina",
  "activo": true
}
```

**Actualizar Categoría (`PUT /categorias/{id}`)**

JSON

```
{
  "codigo": "MUE-01",
  "descripcion": "Muebles de Oficina Premium",
  "activo": true
}
```

**Alta de Producto (`POST /productos/`)**

JSON

```
{
  "nombre": "Silla Ergonómica Premium",
  "categoria": "MUE-01",
  "precio": 250000.50,
  "stock": 20,
  "stock_minimo": 5,
  "activo": true
}
```

**Actualizar Producto (`PUT /productos/{id}`)**

JSON

```
{
  "nombre": "Silla Ergonómica Gamer",
  "categoria": "MUE-01",
  "precio": 280000.00,
  "stock": 15,
  "stock_minimo": 5,
  "activo": true
}
```

**Registrar Venta (`POST /ventas/`)**

JSON

```
{
  "producto_id": 1,
  "cantidad": 2
}
```
