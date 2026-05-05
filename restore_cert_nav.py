from pathlib import Path
from bs4 import BeautifulSoup
root=Path('/mnt/data/restore_cert_work/fablab-training')
STYLE='''\n<style id="ls-cert-bridge-style">\n  .ls-cert-bridge{font-family:Arial,Helvetica,sans-serif;background:#003399;color:#fff;padding:10px 16px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;position:relative;z-index:9999}\n  .ls-cert-bridge a{color:#fff;text-decoration:none;font-weight:700;border-radius:999px;padding:7px 10px}\n  .ls-cert-bridge a:hover{background:rgba(255,255,255,.16)}\n  .ls-cert-bridge .ls-cert-brand{display:flex;align-items:center;gap:8px;font-weight:900}\n  .ls-cert-bridge .ls-cert-links{display:flex;gap:6px;flex-wrap:wrap;align-items:center}\n  .ls-cert-bridge .ls-cert-chip{background:#33cc66;color:#072512}\n  @media (max-width:760px){.ls-cert-bridge{align-items:flex-start}.ls-cert-bridge .ls-cert-links{width:100%}}\n</style>\n'''
for p in root.rglob('*.html'):
    rel=p.relative_to(root)
    depth=len(rel.parts)-1
    up='../'*depth
    main_up='../'*(depth+1)
    # from fablab-training/tools/foo.html main_up = ../../ ; from root = ../
    cert_home=f'{up}index.html' if up else 'index.html'
    tool_dir=f'{up}tool-directory.html' if up else 'tool-directory.html'
    level1=f'{up}level-1.html' if up else 'level-1.html'
    fablab=f'{main_up}fablab.html'
    courses=f'{main_up}courses.html'
    home=f'{main_up}index.html'
    fabrication=f'{main_up}fabrication-request.html'
    nav=f'''\n<div class="ls-cert-bridge" role="navigation" aria-label="Lockwood STEM site navigation">\n  <div class="ls-cert-brand">Lockwood STEM</div>\n  <div class="ls-cert-links">\n    <a href="{home}">Main Home</a>\n    <a href="{courses}">Courses</a>\n    <a href="{fablab}">FabLab</a>\n    <a class="ls-cert-chip" href="{cert_home}">Certification Home</a>\n    <a href="{tool_dir}">Tool Directory</a>\n    <a href="{level1}">Start Level 1</a>\n    <a href="{fabrication}">Submit Fabrication Request</a>\n  </div>\n</div>\n'''
    txt=p.read_text(encoding='utf-8',errors='ignore')
    # Remove any previous bridge/fallback/site enhancement if accidentally present
    import re
    txt=re.sub(r'<style id="ls-cert-bridge-style">.*?</style>\s*','',txt,flags=re.S)
    txt=re.sub(r'<div class="ls-cert-bridge".*?</div>\s*</div>\s*','',txt,flags=re.S)
    # Use soup safe insertion
    soup=BeautifulSoup(txt,'html.parser')
    head=soup.find('head')
    if head and not soup.find(id='ls-cert-bridge-style'):
        head.append(BeautifulSoup(STYLE,'html.parser'))
    body=soup.find('body')
    if body:
        body.insert(0, BeautifulSoup(nav,'html.parser'))
    p.write_text(str(soup),encoding='utf-8')
