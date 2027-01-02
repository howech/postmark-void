import re,qrcode
t=open('dl/storyv.txt').read()
i=t.index("The ceremonious routine of the days")
txt=' '.join(t[i:i+6000].split()).replace('_','')
txt=re.sub(r'(^|[\s(\[-])"',lambda m:m.group(1)+'“',txt).replace('"','”').replace("'",'’')
q=qrcode.QRCode(border=4,box_size=6,error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data("https://www.gutenberg.org/ebooks/14857"); q.make(fit=True)
img=q.make_image(fill_color="#3e2238",back_color="#efe5cc"); img.save('qr-isle.png'); css=img.size[0]/2; print(q.version,css)
s=open('back-field.py').read()
s=re.sub(r'^ramus = .*$', lambda m:'ramus = '+repr(txt), s, flags=re.M)
s=s.replace("<span>HENRY VIII.</span><span>141</span>","<span>THE STORY OF VERSAILLES.</span><span>112</span>")
s=s.replace("width:123.0px;height:123.0px",f"width:{css}px;height:{css}px").replace("left:40px;top:0;width:123.0px",f"left:40px;top:0;width:{css}px")
rows=[("Spring","on a Spanish horse"),("Summer","on an elephant"),("Autumn","on a camel"),("Winter","on a bear")]
tr=''.join(f"<tr><td>{a}</td><td class='r'>{b}</td></tr>" for a,b in rows)
slip=f'''<div class="slip">
 <div class="t1">ORDER OF THE PROCESSION.</div>
 <div class="t2">The first day. Versailles, the 7th of May, 1664.</div>
 <div class="o" style="text-align:center;text-indent:0">The Chariot of Apollo, followed by the Seasons:</div>
 <table style="width:100%">{tr}</table>
 <div class="g">The 12th of May: Tartuffe, by M. de Molière. Banned shortly after.</div>
</div>'''
s=re.sub(r'<div class="slip">.*?\n</div>\n', lambda m:slip+'\n', s, flags=re.S)
s=s.replace("The English camp at Guînes, and the dragon.","Alcina’s palace, as the spell broke.")
s=s.replace("THE FIELD OF THE CLOTH OF GOLD, 1520","THE ENCHANTED ISLAND, VERSAILLES, 1664")
s=s.replace("qr-field.png","qr-isle.png").replace("READ ALL ABOUT IT!","READ THE STORY!")
s=s.replace("back-field.html","back-isle.html").replace("field-back.png","isle-back.png")
open('back-isle.py','w').write(s)
