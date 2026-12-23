import base64
F='node_modules/@fontsource/rubik/files/rubik-hebrew-%d-normal.woff2'
ff=''.join("@font-face{font-family:R;font-weight:%d;src:url(data:font/woff2;base64,%s)}"%(w,base64.b64encode(open(F%w,'rb').read()).decode()) for w in(400,700,900))
C=[("ראובן","🌼","אחריות","ראובן הציל את יוסף","וְזֹאת","#b3423a"),("שמעון","📖","ללמד ילדים","מלמדי התינוקות באים משמעון","אֲשֶׁר","#2f7d4f"),("לוי","🎼","עבודת ה'","משרת בבית המקדש","דִּבֶּר","#6a4c93"),("יהודה","🦁","גבורה","גּוּר אַרְיֵה יְהוּדָה","לָהֶם","#1f6fa8"),("זבולון","⛵","לפרנס ולעזור","עוזר לאחרים ללמוד תורה","אֲבִיהֶם","#50738a"),("יששכר","🫏","התמדה","נושא בעול התורה","וַיְבָרֶךְ","#27408b"),("דן","⚖️","צדק","דָּן יָדִין עַמּוֹ","אוֹתָם","#93600f"),("גד","🏕️","להגן יחד","יוצא לעזור לאחים שלו","אִישׁ","#59636b"),("אשר","🍞","נדיבות","מֵאָשֵׁר שְׁמֵנָה לַחְמוֹ","אֲשֶׁר","#6d7a1e"),("נפתלי","🦌","זריזות","נַפְתָּלִי אַיָּלָה שְׁלֻחָה","כְּבִרְכָתוֹ","#a8501f"),("יוסף","🍇","להישאר טוב","גם כשקשה מאוד","בֵּרַךְ","#7a2f6b"),("בנימין","🐺","לחטוף מצווה","לא מפספס הזדמנות","אֹתָם","#3d4a5c")]
front=lambda c,i:f'<div class="c" style="--k:{c[5]}"><b class=n>{i+1}</b><div class=e>{c[1]}</div><h2>{c[0]}</h2><h3>{c[2]}</h3><p>{c[3]}</p></div>'
back=lambda c:f'<div class="c bk"><div class=w>{c[4]}</div></div>'
pg=''
for s in(0,6):
  g=C[s:s+6]
  pg+='<section class=g>'+''.join(front(c,s+i) for i,c in enumerate(g))+'</section>'
  # mirrored columns, for duplex flipped on the long edge
  pg+='<section class=g>'+''.join(back(g[j]) for j in(1,0,3,2,5,4))+'</section>'
half='<div class=h><h1>הכוחות שלי</h1><div class=nm>שם: <i></i></div><label>הכוח המיוחד שלי הוא</label><u></u><label>כוח שראיתי אצל חבר ואני רוצה לגלות גם בי</label><u></u><label>מעשה טוב אחד שאעשה איתו עד שבת</label><u></u><u></u><footer>לכל אחד כוח משלו, וכל הברכות לכולם!</footer></div>'
pg+=f'<section class=s>{half}{half}</section>'
open('cards.html','w').write(f'''<!doctype html><html lang=he dir=rtl><meta charset=utf8><title>כרטיסי השבטים</title><style>{ff}
@page{{size:A4;margin:0}}*{{box-sizing:border-box;margin:0}}body{{font-family:R,"Noto Color Emoji";color:#222;-webkit-print-color-adjust:exact}}
section{{width:210mm;height:297mm;padding:12mm;break-after:page;overflow:hidden}}section:last-child{{break-after:auto}}
.g{{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr)}}
.c{{border:1px dashed #999;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;position:relative;padding:5mm}}
.n{{position:absolute;top:5mm;right:6mm;color:var(--k);font-size:16pt}}.e{{font-size:58pt;line-height:1.15}}h2{{font-weight:900;font-size:32pt;color:var(--k);line-height:1.15}}h3{{font-size:19pt;margin-top:1mm}}p{{font-size:14pt;margin-top:1.5mm}}
.w{{font-weight:700;font-size:46pt}}
.s{{padding:0}}.h{{height:148.5mm;padding:12mm 18mm;display:flex;flex-direction:column}}.h+.h{{border-top:1px dashed #999}}h1{{font-weight:900;font-size:28pt;color:#1f6fa8}}.nm{{font-size:14pt;margin:2mm 0 4mm}}.nm i{{display:inline-block;width:60mm;border-bottom:1px solid #777}}label{{font-weight:700;font-size:15pt;margin-top:4mm}}u{{display:block;height:11mm;border-bottom:1px solid #777}}footer{{margin-top:auto;font-weight:700;font-size:14pt;color:#1f6fa8;text-align:center}}
</style>{pg}''')
