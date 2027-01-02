import re,qrcode
t=open('dl/perley.txt').read()
i=t.index("When Jefferson was President, the agricultural town")
txt=' '.join(t[i:i+6000].split()).replace('_','')
txt=re.sub(r'(^|[\s(\[-])"',lambda m:m.group(1)+'\u201c',txt).replace('"','\u201d').replace("'",'\u2019')
q=qrcode.QRCode(border=4,box_size=6,error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data("https://www.gutenberg.org/ebooks/20290"); q.make(fit=True)
img=q.make_image(fill_color="#3e2238",back_color="#efe5cc"); img.save('qr-cheese.png'); print(q.version,img.size[0]/2)
s=open('back-ball.py').read()
s=re.sub(r'^ramus = .*$', lambda m:'ramus = '+repr(txt), s, flags=re.M)
s=s.replace("<span>VANITY FAIR.</span><span>287</span>","<span>PERLEY’S REMINISCENCES.</span><span>196</span>")
rows=[("Weight","fourteen hundred pounds"),("Across","four feet"),("Thick","two feet"),("Milk","four days, a hundred and fifty cows"),("Aged","in the vestibule, about two years")]
tr=''.join(f"<tr><td>{a}</td><td class='r'>{b}</td></tr>" for a,b in rows)
slip=f'''<div class="slip">
 <div class="t1">THE MAMMOTH CHEESE.</div>
 <div class="t2">From the dairy of Col. Thomas Meacham, Sandy Creek, New York.</div>
 <table style="width:100%">{tr}</table>
 <div class="g">Saved for the President’s use: a small piece.</div>
</div>'''
s=re.sub(r'<div class="slip">.*?\n</div>\n', lambda m:slip+'\n', s, flags=re.S)
s=s.replace("“Napoleon has humbugged me, by God!”","Poll, attending to what was left.")
s=s.replace("THE DUCHESS OF RICHMOND’S BALL, 1815","THE PRESIDENT’S CHEESE, 1837")
s=s.replace("qr-ball.png","qr-cheese.png").replace("READ THE NOVEL!","SAY CHEESE!")
s=s.replace("back-ball.html","back-cheese.html").replace("ball-back.png","cheese-back.png")
open('back-cheese.py','w').write(s)
