"""Buduje mods/*.pw.toml, index.toml i pack.toml z narzedzia/lock.json (packwiz)."""
import json,os,hashlib,sys,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
VER=open('narzedzia/wersja.txt').read().strip(); q=json.dumps
os.makedirs('mods',exist_ok=True)
for f in glob.glob('mods/*.pw.toml'): os.remove(f)
for pid,v in json.load(open('narzedzia/lock.json')).items():
    side=v.get('side') or ('client' if v['server']=='unsupported' else 'both')
    t=f'name = {q(v["title"],ensure_ascii=False)}\nfilename = {q(v["file"])}\nside = "{side}"\n\n[download]\nurl = {q(v["url"])}\nhash-format = "sha512"\nhash = "{v["sha"]}"\n'
    open(f'mods/{v["slug"]}.pw.toml','w',encoding='utf-8',newline='\n').write(t)
PRES={'options.txt'}
files=['options.txt'] if os.path.exists('options.txt') else []
for d in ('mods','config','kubejs','resourcepacks','shaderpacks','defaultconfigs'):
    for r,_,fs in os.walk(d): files+=[os.path.join(r,f).replace(os.sep,'/') for f in fs]
o='hash-format = "sha256"\n'
for f in sorted(files):
    o+=f'\n[[files]]\nfile = {q(f,ensure_ascii=False)}\nhash = "{hashlib.sha256(open(f,"rb").read()).hexdigest()}"\n'
    if f.endswith('.pw.toml'): o+='metafile = true\n'
    if f in PRES: o+='preserve = true\n'
open('index.toml','w',encoding='utf-8',newline='\n').write(o)
h=hashlib.sha256(o.encode()).hexdigest()
open('pack.toml','w',newline='\n').write(f'name = "ManianowniaRPG"\nauthor = "Manianownia"\nversion = "{VER}"\npack-format = "packwiz:1.1.0"\n\n[index]\nfile = "index.toml"\nhash-format = "sha256"\nhash = "{h}"\n\n[versions]\nminecraft = "1.21.1"\nneoforge = "21.1.269"\n')
print(VER,len(files),'plikow')
