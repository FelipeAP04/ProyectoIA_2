import asyncio
import aiohttp
import sys
from pathlib import Path

async def test_api():
    """Test basico de conectividad con la API."""
    base_url = "http://localhost:8000/api"
    
    async with aiohttp.ClientSession() as session:
        # Test 1: Health check
        print("1. Verificando salud de la API...")
        try:
            async with session.get(f"{base_url}/health") as resp:
                if resp.status == 200:
                    print("   ✓ API está respondiendo")
                else:
                    print("   ✗ API respondió con error")
                    return False
        except Exception as e:
            print(f"   ✗ No se puede conectar a la API: {e}")
            return False
        
        # Test 2: Get algorithms
        print("2. Obteniendo lista de algoritmos...")
        try:
            async with session.get(f"{base_url}/algorithms") as resp:
                if resp.status == 200:
                    data = await resp.json()
                    count = len(data.get("algorithms", []))
                    print(f"   ✓ Se obtuvieron {count} algoritmos")
                else:
                    print("   ✗ Error al obtener algoritmos")
                    return False
        except Exception as e:
            print(f"   ✗ Error: {e}")
            return False
        
        # Test 3: Solve con archivo de ejemplo
        print("3. Prueba con ejemplo de laberinto...")
        maze_file = Path("examples/maze_ejemplo.txt")
        if not maze_file.exists():
            print(f"   ✗ Archivo no encontrado: {maze_file}")
            return False
        
        try:
            with open(maze_file, "rb") as f:
                data = aiohttp.FormData()
                data.add_field("file", f, filename="maze_ejemplo.txt")
                
                async with session.post(f"{base_url}/solve", data=data) as resp:
                    if resp.status == 200:
                        result = await resp.json()
                        if result.get("success"):
                            result_count = len(result.get("results", []))
                            print(f"   ✓ Laberinto resuelto con {result_count} algoritmos")
                        else:
                            print("   ✗ La API no procesó correctamente")
                            return False
                    else:
                        print(f"   ✗ Error HTTP {resp.status}")
                        return False
        except Exception as e:
            print(f"   ✗ Error: {e}")
            return False
    
    return True

if __name__ == "__main__":
    print("Prueba de conectividad con API\n")
    result = asyncio.run(test_api())
    if result:
        print("\n✅ Todos los tests pasaron correctamente")
        sys.exit(0)
    else:
        print("\n❌ Algunos tests fallaron")
        sys.exit(1)
