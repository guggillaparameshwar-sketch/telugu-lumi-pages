# -*- coding: utf-8 -*-
import uharfbuzz as hb, freetype, numpy as np
from PIL import Image, ImageDraw

FONTS="/workspace/.local/share/fonts/telugu/"
class Shaper:
    def __init__(self, fontfile, px):
        blob=hb.Blob.from_file_path(fontfile); face=hb.Face(blob)
        self.font=hb.Font(face); self.upem=face.upem
        self.ft=freetype.Face(fontfile); self.ft.set_pixel_sizes(0,px)
        self.scale=px/self.upem; self.px=px
    def shape(self,text):
        buf=hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
        hb.shape(self.font,buf,{"kern":True,"liga":True})
        return [(i.codepoint,i.cluster,p.x_offset*self.scale,p.y_offset*self.scale,p.x_advance*self.scale)
                for i,p in zip(buf.glyph_infos,buf.glyph_positions)]
    def glyphs_of(self,word):  # returns shaped glyphs for one token
        return self.shape(word)

def render_word(shaper, word, color, pad=8):
    gs=shaper.glyphs_of(word)
    px=shaper.px
    W=int(sum(g[4] for g in gs))+pad*2+int(px*0.55)
    H=int(px*2.0); base=int(px*1.30)
    mask=Image.new("L",(max(W,1),max(H,1)),0)
    mpx=mask.load()
    pen_x=float(pad)
    for gid,cl,dx,dy,adv in gs:
        shaper.ft.load_glyph(gid, freetype.FT_LOAD_RENDER)
        g=shaper.ft.glyph; bm=g.bitmap
        if bm.width>0 and bm.rows>0:
            arr=np.array(bm.buffer,dtype=np.uint8).reshape(bm.rows,bm.width)
            gx=int(round(pen_x+dx+g.bitmap_left)); gy=int(round(base-dy-g.bitmap_top))
            x0,y0=max(gx,0),max(gy,0); x1,y1=min(gx+bm.width,mask.width),min(gy+bm.rows,mask.height)
            if x1>x0 and y1>y0:
                sub=arr[y0-gy:y1-gy, x0-gx:x1-gx]
                reg=np.array(mask.crop((x0,y0,x1,y1)))
                mask.paste(Image.fromarray(np.maximum(reg,sub)), (x0,y0))
        pen_x+=adv
    sprite=Image.new("RGBA",mask.size,(0,0,0,0))
    col=Image.new("RGBA",mask.size,color+(255,))
    sprite=Image.composite(col, sprite, mask)
    return sprite, W-pad*2-20, base  # sprite, advance width, baseline offset inside sprite

def measure(shaper, text):
    gs=shaper.glyphs_of(text)
    return sum(g[4] for g in gs)
