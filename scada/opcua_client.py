import asyncio,httpx
from asyncua import Client
from src.common import TAGS
async def main():
    async with Client('opc.tcp://127.0.0.1:4840/scada/') as client, httpx.AsyncClient() as http:
        idx=await client.get_namespace_index('urn:scada:demo'); machine=await client.nodes.objects.get_child(f'{idx}:Machine101'); nodes=[await machine.get_child(f'{idx}:{t}') for t in TAGS.values()]
        for _ in range(20):
            payload=dict(zip(TAGS.values(),await client.read_values(nodes))); response=await http.post('http://127.0.0.1:8000/predict',json=payload); response.raise_for_status(); print(payload,response.json(),flush=True); await asyncio.sleep(2)
if __name__=='__main__': asyncio.run(main())