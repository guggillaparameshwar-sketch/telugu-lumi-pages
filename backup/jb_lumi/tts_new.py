# -*- coding: utf-8 -*-
import asyncio, edge_tts, os, sys
KEYS = json_keys = None
import json
tasks = json.load(open('new_tts_keys.json'))
async def gen(k, text):
    out = 'audio/'+k+'.mp3'
    c = edge_tts.Communicate(text, 'te-IN-MohanNeural', rate='-5%')
    await c.save(out)
    if os.path.getsize(out) < 1000: raise Exception('too small '+k)
async def main():
    sem = asyncio.Semaphore(6)
    async def run(k,t):
        async with sem: await gen(k,t)
    await asyncio.gather(*[run(k,t) for k,t in tasks])
asyncio.run(main())
print('generated', len(tasks))
