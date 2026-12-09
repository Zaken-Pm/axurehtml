import sys
from playwright.sync_api import sync_playwright
src, out = sys.argv[1], sys.argv[2]
foot = '<div style="width:100%;text-align:center;font-size:7.5pt;color:#555;font-family:Noto Sans CJK SC">充值配置（新） · 运营/一线操作手册 V2 · <span class="pageNumber"></span> / <span class="totalPages"></span></div>'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.goto('file://' + src); pg.wait_for_timeout(800)
    pg.pdf(path=out, format='A4', print_background=True, display_header_footer=True,
           header_template='<div></div>', footer_template=foot,
           margin={'top':'16mm','bottom':'16mm','left':'15mm','right':'15mm'}, prefer_css_page_size=False)
    b.close()
