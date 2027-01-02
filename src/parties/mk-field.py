import re,qrcode
t=open('dl/pollard.txt').read()
i=t.index("On the last day of May Charles took ship")
j=t.index('cordially."')+len('cordially."')
seg=t[i:j]
seg=re.sub(r'\[Footnote.*?\]\s*\n','',seg,flags=re.S)
seg=re.sub(r'\(p\. \d+\)','',seg); seg=re.sub(r'\[\d+\]','',seg)
txt=' '.join(seg.split()).replace('_','')
txt+=" "+' '.join(re.sub(r'\[\d+\]','',t[j:j+2500]).split()).replace('_','')
u="https://en.wikipedia.org/wiki/Field_of_the_Cloth_of_Gold"
q=qrcode.QRCode(border=4,box_size=6,error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(u); q.make(fit=True)
img=q.make_image(fill_color="#3e2238",back_color="#efe5cc"); img.save('qr-field.png'); css=img.size[0]/2; print(q.version,css)
s=open('back-barge.py').read()
s=re.sub(r'^ramus = .*$', lambda m:'ramus = '+repr(txt), s, flags=re.M)
s=s.replace("<span>ANTONY.</span><span>657</span>","<span>HENRY VIII.</span><span>141</span>")
s=re.sub(r'width:111\.0px;height:111\.0px',f'width:{css}px;height:{css}px',s)
s=s.replace(".qr{{position:absolute;left:40px;top:0;width:110px",f".qr{{{{position:absolute;left:40px;top:0;width:{css}px")
slip='''<div class="slip">
 <div class="t1">AT THE SIGN OF BACCHUS.</div>
 <div class="t2">The fountain before the palace at Guisnes.</div>
 <div class="m">Faicte bonne chere quy vouldra.</div>
 <div class="o" style="text-align:center;text-indent:0">Red wine, white wine and claret, free to all comers.</div>
 <div class="g">Wrestling: the King of England against the King of France. Won by France, by a fall.</div>
</div>'''
s=re.sub(r'<div class="slip">.*?\n</div>\n', lambda m:slip+'\n', s, flags=re.S)
s=s.replace(".slip > *{{opacity:.6}}",".slip .m{{font-family:'FellI';font-size:17px;text-align:center;margin:4px 0 6px}}\n.slip > *{{opacity:.6}}")
s=s.replace("The barge, as the lamps were being lit.","The English camp at Guînes, and the dragon.")
s=s.replace("CLEOPATRA AT TARSUS, 41 B.C.","THE FIELD OF THE CLOTH OF GOLD, 1520")
s=s.replace("qr-barge.png","qr-field.png").replace("READ PLUTARCH!","READ ALL ABOUT IT!")
s=s.replace("back-barge.html","back-field.html").replace("barge-back.png","field-back.png")
open('back-field.py','w').write(s)
