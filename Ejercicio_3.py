from pyDatalog import pyDatalog

pyDatalog.create_terms('Producto, Productos, Disponible, ID, NAME, PRICE, SALES, STOCK')

+Producto(1, 'Laptop', '$15000', 120, 5)
+Producto(2, 'Mouse', '$250', 350, 0)
+Producto(3, 'Teclado', '$700', 220, 10)
+Producto(4, 'Monitor', '$3000', 150, 2)
+Producto(5, 'USB 32GB', '$120', 500, 0)
+Producto(6, 'Audífonos', '$400', 280, 6)

Productos(ID, NAME, PRICE, SALES, STOCK) <= Producto(ID, NAME, PRICE, SALES, STOCK)

Disponible(ID, NAME, PRICE, SALES, STOCK) <= Producto(ID, NAME, PRICE, SALES, STOCK) & (STOCK > 0)

print("\n=== Todos los productos ===")
print(Productos(ID, NAME, PRICE, SALES, STOCK))

print("\n=== Productos con stock disponible ===")
print(Disponible(ID, NAME, PRICE, SALES, STOCK))

print("\n=== Productos más vendidos ===")
resultado = Productos(ID, NAME, PRICE, SALES, STOCK)

lista = resultado.data

ordenados = sorted(lista, key=lambda x: x[3], reverse=True)

print("ID | NAME       | PRICE   | SALES | STOCK")
print("---|------------|---------|-------|------")

for r in ordenados:
    print(f"{r[0]:<3}| {r[1]:<10} | {r[2]:<7} | {r[3]:<5} | {r[4]}")
