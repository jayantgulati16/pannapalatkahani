# Devanagari textures (sign board, wedding card front/back, CCTV overlay)
from playwright.sync_api import sync_playwright
import os; E=os.path.dirname(os.path.abspath(__file__)); FD=E+'/../baarish-wali-chitthi/fonts'
F=f"""@font-face{{font-family:K;font-weight:700;src:url(file://{FD}/kalam-devanagari-700-normal.woff2);unicode-range:U+0900-097F,U+200C-200D}}@font-face{{font-family:K;font-weight:700;src:url(file://{FD}/kalam-latin-700-normal.woff2)}}*{{box-sizing:border-box}}body{{margin:0;font-family:K;font-weight:700}}"""
S={
'sign':(1600,360,"<div style='width:1600px;height:360px;background:linear-gradient(#5d0d12,#3b070b);color:#f0c05a;text-align:center;border:16px solid #b98a35'><div style='font-size:150px;line-height:200px;margin-top:14px'>शुभ मंगल गार्डन</div><div style='font-size:62px;line-height:80px;color:#e9d9b0'>विवाह · बारात · रिसेप्शन</div></div>"),
'band':(900,420,"<div style='width:900px;height:420px;background:#e8dcc0;color:#7a1414;text-align:center;border:12px solid #7a1414;padding-top:26px'><div style='font-size:104px;line-height:130px'>खरमास</div><div style='font-size:60px;line-height:86px;color:#222'>14 जनवरी तक<br>गार्डन बंद है</div></div>"),
'card':(900,1200,"""<div style='width:900px;height:1200px;background:radial-gradient(circle at 50% 35%,#a5161f,#6d0a12);color:#f3cb6b;text-align:center;border:22px solid #d9a441;outline:5px solid #f3cb6b;outline-offset:-48px;padding-top:90px'><div style='font-size:64px;color:#f8dd98'>॥ शुभ विवाह ॥</div>
<div style='font-size:46px;margin-top:44px;color:#ecd3a0'>दूल्हा</div><div style='font-size:190px;line-height:240px;color:#ffe7ac'>रमेश</div><div style='font-size:46px;color:#ecd3a0;margin-top:20px'>तारीख़</div><div style='font-size:120px;line-height:160px;color:#ffe7ac'>15 जनवरी</div><div style='font-size:52px;margin-top:36px;color:#f3cb6b'>रात 2 बजे · शुभ मंगल गार्डन</div></div>"""),
'back':(900,1200,"<div style='width:900px;height:1200px;background:#7a0d14;color:#1a0204;text-align:center;border:22px solid #b98a35;padding-top:360px'><div style='font-size:230px;line-height:330px;transform:rotate(-7deg)'>हम<br>आएँगे</div></div>"),
}
with sync_playwright() as p:
    b=p.chromium.launch(); 
    for k,(w,h,html) in S.items():
        g=b.new_page(viewport={'width':w,'height':h}); open(f'/tmp/_{k}.html','w').write(f"<meta charset=utf-8><style>{F}</style>{html}"); g.goto(f'file:///tmp/_{k}.html'); g.evaluate('()=>document.fonts.ready'); g.wait_for_timeout(300); g.screenshot(path=f'{E}/tex/{k}.png')
    b.close()
