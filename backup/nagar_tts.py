# -*- coding: utf-8 -*-
import asyncio, edge_tts, os, json
m = json.load(open('nagar_clips_manifest.json'))
tasks = [(e['key'], e['audio']) for e in m]
stat = {'done':0}
errs = []
async def gen(k, text):
    out = 'nagar_audio/'+k+'.mp3'
    for attempt in range(3):
        try:
            c = edge_tts.Communicate(text, 'te-IN-MohanNeural', rate='-5%')
            await c.save(out)
            if os.path.getsize(out) < 1000: raise Exception('too small')
            return
        except Exception as ex:
            if attempt==2: errs.append((k,str(ex)[:80]))
            await asyncio.sleep(2)
async def main():
    sem = asyncio.Semaphore(6)
    async def run(k,t):
        async with sem:
            await gen(k,t); stat['done']+=1
            if stat['done']%25==0: print('progress', stat['done'], flush=True)
    await asyncio.gather(*[run(k,t) for k,t in tasks])
asyncio.run(main())
print('DONE', stat['done'], 'errors:', errs)
