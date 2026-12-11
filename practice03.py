                        #sumar los elementos positivos de la lista
pedidos = [40.0, 150.0, -10.0, 25.0, 200.0]
total_validos = 0
for pedido in pedidos :
    if pedido > 0:
        total_validos += pedido 
print(f"Total: {total_validos:.2f}")

                        #hacer una lista nueva con los valores que sean menores que 100 y mayores o igual que cero
pedidos_pequenos = []
for pedido in pedidos :
    if pedido < 100 and  pedido >= 0:
        pedidos_pequenos.append(pedido)
print(pedidos_pequenos)

                        
facturas = [15.0, 120.0, 450.0, -5.0, 80.0]
print(facturas)
factura = 0
for factura in facturas:
    if factura < 0 :
        print("Invalido")
    elif factura < 100 :
        print("Pequeno")
    else :
        print("Grande")

numeros = [20.0, 50.0, -3.0, 90.0]
i = 0
while i < len(numeros):
    if numeros[i] < 0 :
        print("invalid")
        break
    print(numeros[i])
    i+=1

  #tupla
iva_estandar = ("Iva_General", 0.21) #tupla es una cosa parecida a la lista pero se escribe con prantesis () y una vez creado 
                                     #no se puede modificar o anadir elementos usando "append"
print(iva_estandar[0], " = ", iva_estandar[1])

   #una lista dentro de otra lista {...{...}}
inventario={
    "PROD-01" : {"NOMBRE": "Teclado mecanico", "STOCK": 12, "PRECIO": 65.0},
    "PROD-02" : {"NOMBRE": "Raton inalambrica", "STOCK": 4, "PRECIO": 25.0},
}
print(inventario["PROD-01"]["STOCK"])

    #Actualizar el inventario
inventario["PROD-02"]["STOCK"] = 10
print(inventario["PROD-02"]["STOCK"])

for codigo, datos in inventario.items(): #codigo se escribe para busca cada clave ("PROD-01","PROD-02", ...) en lalista principa "inventari"
    if datos["PRECIO"]== 25.0:
        print(datos["NOMBRE"], datos["STOCK"])

inventario = {
    "PRODE-01" : {
        "NOMBRE" : "Tecla mecanico",
        "CATEGORIA" : "Prefericos",
        "STOCK" : 12,
        "PRECIO" : 65.0,
    },
    "PRODE-02" : {
        "NOMBRE" : "Raton inalambrica",
        "CATEGORIA" : "Prefericos",
        "STOCK" : 10,
        "PRECIO" : 25.0,
    },
    "PRODE-03" : {
        "NOMBRE" : "Auriculares USB",
        "CATEGORIA" : "Audio",
        "STOCK" : 5,
        "PRECIO" : 40.0,
    },
}
#Actualizar Stock
#Se ha sido vendido 2 unidades
inventario["PRODE-01"]["STOCK"]-=2     
print(inventario["PRODE-01"]["STOCK"])

#buscar y filtrar
for codigo, datos in inventario.items():
    if datos["CATEGORIA"] == "Prefericos":
        print(f"{codigo} | {datos['NOMBRE']} | {datos['STOCK']} | {datos['PRECIO']}")

clientes = {
    "CLIENTE-01": {"Nombre" : "Tienda Norte", "Sector" : "Retail", "Pedidos" : 3},
    "CLIENTE-02": {"Nombre" : "Estudio Sol", "Sector" : "Agencia", "Pedidos" : 1},
}

for cliente_id, info in clientes.items():
    if info["Sector"] == "Retail":
        print(f"{cliente_id} --> {info['Nombre']} \n {info['Pedidos']} pedidos realizados")