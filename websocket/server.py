import asyncio
import websockets

clientes = set()

async def handler(websocket):
    clientes.add(websocket)
    print("Cliente connectado")

    try:
        async for message in websocket:
            print("recibido:", message)

            #Enviamos el mensaje
            for cliente in list(clientes):
                try:
                    await cliente.send(f"Servidor recibió: {message}")
                except websockets.ConnectionClosed:
                    clientes.discard(cliente)
                    print("Cliente desconectado")

    except websockets.ConnectionClosed:
        print("Cliente desconectado")
    finally:
        clientes.discard(websockets)


async def main():
    async with websockets.serve(handler, "localhost", 8765):
        print("Servidor WebSocket escuchando en ws://localhost: 8765")
        await asyncio.Future() #Mantiene el servidor activo


asyncio.run(main())