import asyncio,pandas as pd
from asyncua import Server
from src.common import TAGS
async def main():
    server=Server(); await server.init(); server.set_endpoint('opc.tcp://127.0.0.1:4840/scada/'); idx=await server.register_namespace('urn:scada:demo'); machine=await server.nodes.objects.add_object(idx,'Machine101')
    rows=pd.read_csv('data/test.csv'); nodes={c:await machine.add_variable(idx,t,'L' if c=='Type' else 0.0) for c,t in TAGS.items()}
    async with server:
        print('Local read-only OPC UA replay on port 4840',flush=True)
        for _,row in rows.iterrows():
            for c,node in nodes.items(): await node.write_value(str(row[c]) if c=='Type' else float(row[c]))
            await asyncio.sleep(2)
if __name__=='__main__': asyncio.run(main())