import base64, re, io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools import subset
F="/home/claude/fonts/"
def emb(path, wght, text):
    f=TTFont(path)
    if 'fvar' in f: f=instancer.instantiateVariableFont(f,{"wght":wght})
    o=subset.Options(); o.layout_features=['kern','liga']; o.name_IDs=['*']
    s=subset.Subsetter(o); s.populate(text=text); s.subset(f)
    b=io.BytesIO(); f.save(b); return base64.b64encode(b.getvalue()).decode()
src=open('/home/claude/pv/canvas/project/Datestamp.dc.html').read()
svg=src[src.index('<svg'):src.index('</svg>')+6].replace('{{ink}}','#1f2a44')
svg=svg.replace('MISSUM','MISSVM').replace('OBLITERATUM','OBLITERATVM')
svg=re.sub(r'width="520" height="520"','width="1200" height="1200"',svg)
svg=svg.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ',1)
svg=svg.replace('font-family="EB Garamond, serif"','font-family="PV Garamond"').replace('font-family="Oswald, sans-serif"','font-family="PV Oswald"')
g=emb(F+"EBGaramond.ttf",500,"MISSVOBLITERAXNHPK·∞ ")
o=emb(F+"Oswald.ttf",500,"VOID")
style=f'<style>@font-face{{font-family:"PV Garamond";font-weight:500;src:url(data:font/ttf;base64,{g}) format("truetype")}}@font-face{{font-family:"PV Oswald";font-weight:500;src:url(data:font/ttf;base64,{o}) format("truetype")}}</style>'
svg=svg.replace('<defs>','<defs>'+style,1)
open('postmark-void-roundel.svg','w').write(svg)
