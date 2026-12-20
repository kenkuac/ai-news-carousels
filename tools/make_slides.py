#!/usr/bin/env python3
"""Render carousel slides for @kenkuac2026 (Instagram 4:5) and @kenkuac (TikTok 9:16).
Usage: python3 tools/make_slides.py carousels.json OUT_DIR
carousels.json: list of {key, kicker, cover ("*word*" = orange), sub, slides:[[heading, body],...], source}
Writes OUT_DIR/ig/<key>-sN.jpg (1080x1350) and OUT_DIR/tt/<key>-sN.jpg (1080x1920).
Setup if missing: pip install playwright pillow; npm i @fontsource/space-grotesk @fontsource/inter (in tools/)."""
import sys, os, json, html, asyncio, glob
from playwright.async_api import async_playwright
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__))
O="#FF7A1A"
def font_css():
    css=""
    for fam,pkg,weights in [("Space Grotesk","space-grotesk",[500,700]),("Inter","inter",[400,500,600,700])]:
        for w in weights:
            p=f"{HERE}/node_modules/@fontsource/{pkg}/files/{pkg}-latin-{w}-normal.woff2"
            if os.path.exists(p): css+=f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(file://{p})}}"
    return css
def hl(s):
    parts=s.split("*"); return "".join(f'<span style="color:{O}">{html.escape(p)}</span>' if i%2 else html.escape(p) for i,p in enumerate(parts))
ARROW=f'<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="{O}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def page(body,H,pad):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{font_css()}body{{margin:0}}</style></head><body>
<div style="width:1080px;height:{H}px;box-sizing:border-box;padding:{pad};background:#0D0D0F;color:#FAFAFA;font-family:Inter,sans-serif;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden">{body}</div></body></html>'''
def top(h,i,n): return f'<div style="display:flex;justify-content:space-between;font-size:28px;font-weight:600;color:#A1A1AA"><span>{h}</span><span>{i}/{n}</span></div>'
def dots(i,n): return '<div style="display:flex;gap:10px;align-items:center">'+"".join(f'<span style="display:block;width:{48 if k==i else 14}px;height:14px;border-radius:7px;background:{O if k==i else "#3F3F46"}"></span>' for k in range(1,n+1))+'</div>'
G="font-family:'Space Grotesk',sans-serif;font-weight:700;margin:0"
def slides(c,handle):
    n=len(c["slides"])+2; out=[]
    out.append(top(handle,1,n)+f'''<div style="display:flex;flex-direction:column;gap:40px"><span style="align-self:flex-start;padding:12px 24px;border-radius:999px;background:#2A1608;color:{O};font-size:26px;font-weight:700;letter-spacing:.12em">{html.escape(c["kicker"])}</span>
<h1 style="{G};font-size:104px;line-height:1.02;letter-spacing:-.02em">{hl(c["cover"])}</h1><p style="margin:0;font-size:42px;line-height:1.3;color:#D4D4D8">{html.escape(c["sub"])}</p></div>
<div style="display:flex;justify-content:space-between;align-items:center">{dots(1,n)}<span style="display:flex;align-items:center;gap:14px;font-size:34px;font-weight:700;color:{O}">Swipe {ARROW}</span></div>''')
    for k,(h,b) in enumerate(c["slides"]):
        i=k+2
        out.append(top(handle,i,n)+f'''<div style="display:flex;flex-direction:column;gap:36px"><span style="{G};font-size:150px;line-height:1;color:{O}">{i-1:02d}</span>
<h2 style="{G};font-size:76px;line-height:1.05">{html.escape(h)}</h2><p style="margin:0;font-size:46px;line-height:1.36;color:#D4D4D8">{html.escape(b)}</p></div>
<div style="display:flex;justify-content:space-between;align-items:center">{dots(i,n)}{ARROW}</div>''')
    out.append(top(handle,n,n)+f'''<div style="display:flex;flex-direction:column;gap:40px"><h2 style="{G};font-size:96px;line-height:1.04;letter-spacing:-.02em">Get AI news <span style="color:{O}">in plain English</span>, every day.</h2>
<p style="margin:0;font-size:44px;line-height:1.35;color:#D4D4D8">Follow <b style="color:#FAFAFA">{handle}</b> and save this post for later.</p>
<div style="display:flex;gap:20px"><span style="padding:18px 32px;border-radius:999px;background:{O};color:#0D0D0F;font-size:32px;font-weight:700">Follow</span><span style="padding:18px 32px;border-radius:999px;border:2px solid #52525B;font-size:32px;font-weight:600">Share with a friend</span></div></div>
<div style="display:flex;flex-direction:column;gap:28px"><p style="margin:0;font-size:24px;line-height:1.4;color:#A1A1AA">Source: {html.escape(c["source"])}</p>{dots(n,n)}</div>''')
    return out
FORMATS=[("ig","@kenkuac2026",1350,"72px 88px"),("tt","@kenkuac",1920,"140px 170px 420px 88px")]
async def main(spec,outdir):
    cs=json.load(open(spec)); exe=None
    for p in ["/usr/bin/google-chrome","/usr/bin/chromium","/usr/bin/chromium-browser"]:
        if os.path.exists(p): exe=p; break
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path=exe) if exe else await pw.chromium.launch()
        for fmt,handle,H,pad in FORMATS:
            os.makedirs(f"{outdir}/{fmt}",exist_ok=True)
            pg=await b.new_page(viewport={"width":1080,"height":H})
            for c in cs:
                for i,body in enumerate(slides(c,handle),1):
                    tmp=f"/tmp/slide_{fmt}.html"; open(tmp,"w").write(page(body,H,pad))
                    await pg.goto("file://"+tmp); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(100)
                    png=f"/tmp/slide.png"; await pg.screenshot(path=png,clip={"x":0,"y":0,"width":1080,"height":H})
                    Image.open(png).convert("RGB").save(f"{outdir}/{fmt}/{c['key']}-s{i}.jpg","JPEG",quality=88,optimize=True)
        await b.close()
    print("rendered",len(glob.glob(outdir+"/*/*.jpg")),"slides")
if __name__=="__main__": asyncio.run(main(sys.argv[1],sys.argv[2]))
