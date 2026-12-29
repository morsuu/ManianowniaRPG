"""Rysuje wlasne ikony 16x16 przedmiotow endgame."""
from PIL import Image
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); O='kubejs/assets/kubejs/textures/item/'; os.makedirs(O,exist_ok=True)
def rys(n,mapa,kol):
    im=Image.new('RGBA',(16,16),(0,0,0,0))
    for y,r in enumerate(mapa):
        for x,c in enumerate(r):
            if c!='.': im.putpixel((x,y),kol[c]+(255,))
    im.save(O+n+'.png')
ODL=['................','..........aa....','.........abca...','........abcca...','.......abccba...','......abccba....','.....abdcba.....','....abddca......','....acddba......','...abcdca..a....','...accdba.aca...','...abcca.abba...','....abba..aa....','.....aa.........','................','................']
rys('odlamek_duszy',ODL,{'a':(18,58,74),'b':(38,140,158),'c':(96,214,214),'d':(214,255,250)})
ES=['................','.......aa.......','......abba......','.....abccba.....','....abccccba....','...abccddccba...','..abccdeedccba..','..abcdeeeedcba..','..abcdeeeedcba..','..abccdeedccba..','...abccddccba...','....abccccba....','.....abccba.....','......abba......','.......aa.......','................']
rys('esencja_mityczna',ES,{'a':(58,14,86),'b':(124,34,168),'c':(190,72,226),'d':(240,160,255),'e':(255,240,255)})
P=['................','.....aaaaaa.....','...aabbbbbbaa...','..abbccccccbba..','..abccddddccba..','.abccdXXXXdccba.','.abcdXXeeXXdcba.','.abcdXeXXeXdcba.','.abcdXeXXeXdcba.','.abcdXXeeXXdcba.','.abccdXXXXdccba.','..abccddddccba..','..abbccccccbba..','...aabbbbbbaa...','.....aaaaaa.....','................']
for n,(c,x,e) in {'lich':((70,120,190),(20,30,60),(150,220,255)),'paladyn':((190,170,90),(60,40,20),(255,240,170)),'ignis':((210,90,30),(70,15,5),(255,210,80)),'zwiastun':((150,40,50),(40,10,15),(255,110,110)),'straznik':((130,60,180),(30,10,50),(230,150,255)),'kolos':((60,60,90),(12,10,25),(180,90,255))}.items():
    d=lambda k:tuple(int(v*k) for v in c)
    rys('pieczec_'+n,P,{'a':d(.3),'b':d(.6),'c':d(.85),'d':c,'X':x,'e':e})
KL=['................','................','................','..aaaa..........','.abccba.........','abcaacbaaaaaaaa.','aca..acbccccccca','aca..acbbbbbbbca','abcaacbaaaaacbca','.abccba....acaca','..aaaa.....aaaa.','................','................','................','................','................']
rys('klucz_domu',KL,{'a':(70,44,12),'b':(196,140,40),'c':(246,208,96)})
# zwoje klasowe: pergamin z kolorem klasy, trzy znaki
ZWM=['................','..aaaaaaaaaaa...','.abccccccccbca..','.abcaaaaaaabca..','..aapppppppaa...','...appppppqa....','...apXXXXXqa....','...apXXXXXqa....','...apXXXXXqa....','...apXXXXXqa....','...apXXXXXqa....','...appppppqa....','..aaqqqqqqqaa...','.abccccccccbca..','.abbbbbbbbbbba..','..aaaaaaaaaaa...']
ZNAKI=[['..X..','.XXX.','XXXXX','.XXX.','..X..'],['X...X','.X.X.','..X..','.X.X.','X...X'],['..X..','.X.X.','X.X.X','.X.X.','..X..']]
from importlib import import_module
import re,json as _j
_z=re.findall(r"^  (\w+): \{ k: '(\w+)'",open('kubejs/startup_scripts/zwoje.js',encoding='utf-8').read(),re.M); _n={}
_K={'mag':'3fb8d9','paladyn':'e2b93b','kaplan':'b9bcd0','wojownik':'c0392f','lotrzyk':'2f8f5b','lucznik':'7fb13c','wiedzmin':'b9772c'}
for i,k in _z:
    n=_n[k]=_n.get(k,-1)+1; c=tuple(int(_K[k][j:j+2],16) for j in(0,2,4)); m=[list(r) for r in ZWM]
    for y in range(5):
        for x in range(5): m[6+y][5+x]='X' if ZNAKI[n][y][x]=='X' else 'p'
    d=lambda t:tuple(int(v*t) for v in c); rys('zwoj_'+i,[''.join(r) for r in m],{'a':(44,28,18),'b':d(.6),'c':c,'p':(236,218,176),'q':(200,176,130),'X':d(.7)})
print('zwoje',len(_z))
