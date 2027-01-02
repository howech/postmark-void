import re,qrcode
t=open('dl/vf.txt').read()
i=t.index("There never was, since the days of Darius")
txt=' '.join(t[i:i+6000].split()).replace('_','')
txt=re.sub(r'(^|[\s(\[-])"',lambda m:m.group(1)+'\u201c',txt).replace('"','\u201d').replace("'",'\u2019')
q=qrcode.QRCode(border=4,box_size=6,error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data("https://www.gutenberg.org/ebooks/599"); q.make(fit=True)
img=q.make_image(fill_color="#3e2238",back_color="#efe5cc"); img.save('qr-ball.png'); css=img.size[0]/2; print(q.version,css)
s=open('back-isle.py').read()
s=re.sub(r'^ramus = .*$', lambda m:'ramus = '+repr(txt), s, flags=re.M)
s=s.replace("<span>THE STORY OF VERSAILLES.</span><span>112</span>","<span>VANITY FAIR.</span><span>287</span>")
rows=["Quadrille","Waltz","Country dance","Reels, by the Gordon Highlanders","The sword dance, by the same","Supper"]
tr=''.join(f"<tr><td>{a}</td><td class='r'>&nbsp;</td></tr>" for a in rows)
slip=f'''<div class="slip">
 <div class="t1">THE DUCHESS OF RICHMOND.</div>
 <div class="t2">At home. Brussels, Thursday, the 15th of June.</div>
 <table style="width:100%">{tr}</table>
 <div class="g">Officers are requested to rejoin their regiments at once.</div>
</div>'''
s=re.sub(r'<div class="slip">.*?\n</div>\n', lambda m:slip+'\n', s, flags=re.S)
s=s.replace("Alcina’s palace, as the spell broke.","“Napoleon has humbugged me, by God!”")
s=s.replace("THE ENCHANTED ISLAND, VERSAILLES, 1664","THE DUCHESS OF RICHMOND’S BALL, 1815")
s=s.replace("qr-isle.png","qr-ball.png").replace("READ THE STORY!","READ THE NOVEL!")
s=s.replace("back-isle.html","back-ball.html").replace("isle-back.png","ball-back.png")
open('back-ball.py','w').write(s)
