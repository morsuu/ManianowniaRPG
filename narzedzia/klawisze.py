"""Test konfliktow klawiszy: domyslne skroty modow + nadpisania z options.txt.
Po dodaniu modow odswiez klawisze_domyslne.txt liniami key_ z options.txt swiezej instancji."""
import collections,os,sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
m={}
for f in ('narzedzia/klawisze_domyslne.txt','options.txt'):
    for l in open(f,encoding='utf-8'):
        if l.startswith('key_'): k,v=l.strip()[4:].split(':',1); m[k]=v
# dzialaja tylko w swoim oknie albo celowo dziela klawisz (jedna czesc zbroi naraz)
GUI=('key.ftbquests.gui',); OK={'c':'helm','x':'buty','y':'napiersnik','v':'bron','space':'skok','left.shift':'kucanie'}
DOZW=('ability','key.jump','key.sneak','key.jade.show_details')
d=collections.defaultdict(list)
for k,v in m.items():
    if not v.endswith('.unknown') and not k.startswith(GUI): d[v.replace('key.keyboard.','')].append(k)
zle={v:k for v,k in d.items() if len(k)>1 and not (v in OK and all(any(x in n for x in DOZW) for n in k))}
for v,k in zle.items(): print('KONFLIKT',v,k)
print('klawisze:',len(m),'konflikty:',len(zle)); sys.exit(bool(zle))
