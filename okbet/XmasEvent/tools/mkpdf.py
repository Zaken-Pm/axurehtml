"""操作手册 HTML → PDF（A4、各章换页、页尾页码、图片转 JPEG 压缩）"""
import asyncio, base64, io, re, sys
from PIL import Image
from playwright.async_api import async_playwright
SRC, OUT, FOOT = sys.argv[1], sys.argv[2], sys.argv[3]
html = open(SRC, encoding='utf-8').read()
def to_jpeg(m):
    raw = base64.b64decode(m.group(2)); im = Image.open(io.BytesIO(raw))
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[-1]); im = bg
    else: im = im.convert('RGB')
    b = io.BytesIO(); im.save(b, 'JPEG', quality=82); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
html = re.sub(r'data:image/(webp|png|jpeg);base64,([A-Za-z0-9+/=]+)', to_jpeg, html)
PRINT = '''<style>
@page{size:A4;margin:14mm 12mm 16mm;}
html,body{background:#fff!important;}
.wrap{max-width:none!important;padding:0!important;box-shadow:none!important;}
.chapter{break-before:page;margin-top:0!important;}
figure{break-inside:avoid;}
.phone{width:250px!important;} .phone.wide{width:520px!important;}
.phone img{width:auto!important;max-width:100%;max-height:770px;}
h2,h3,h4{break-after:avoid;}
</style>'''
html = html.replace('</head>', PRINT + '</head>', 1)
open('/tmp/_print.html', 'w', encoding='utf-8').write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(); await pg.goto('file:///tmp/_print.html'); await pg.wait_for_timeout(1500)
        await pg.pdf(path=OUT, format='A4', print_background=True, display_header_footer=True,
            header_template='<span></span>',
            footer_template=f'<div style="width:100%;text-align:center;font-size:8px;color:#8a94a0;font-family:Noto Sans CJK SC,sans-serif">{FOOT} · <span class="pageNumber"></span> / <span class="totalPages"></span></div>',
            margin={'top': '14mm', 'bottom': '16mm', 'left': '12mm', 'right': '12mm'})
        await b.close()
asyncio.run(main())
