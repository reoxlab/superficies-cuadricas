"""Composición vertical con cámara ortográfica de mplot3d y trazos de Pillow."""
import hashlib, inspect, subprocess, io
from functools import lru_cache
from multiprocessing import get_context
from pathlib import Path
import numpy as np
from matplotlib.figure import Figure
from matplotlib.mathtext import math_to_image
from mpl_toolkits.mplot3d import proj3d
from PIL import Image,ImageDraw,ImageFont
from scripts.modelo import malla,medir,una_hoja

SLUG='superficies-cuadricas'
VIDEO=SLUG+'-9x16-v100.mp4'
TEMA=['epica','ambiente','pulso'][int(hashlib.md5(SLUG.encode()).hexdigest(),16)%3]
ORO='#CCA757'
VINO='#80001E'
BLANCO='#FAF8F3'
COLORES=['#ff5669','#43e6e5','#bf8bff','#ffca63','#62abff','#ff5669']
NOMBRES=['Elipsoide','Hiperboloide de una hoja','Hiperboloide de dos hojas','Paraboloide elíptico','Paraboloide hiperbólico','Cono elíptico']
NOTAS=['Se cierra en todas las direcciones.','Las secciones forman una sola hoja.','Entre los vértices queda un hueco.','Desde el vértice se sube en ambos ejes.','Se sube en x y se baja en y.','Las dos partes se tocan en el origen.']
P,Q,R=[rf'\frac{{{k}^2}}{{{j}^2}}' for k,j in zip('xyz','abc')]
FORMAS=[P+'+'+Q+'+'+R+'=1',P+'+'+Q+'-'+R+'=1',R+'-'+P+'-'+Q+'=1','z='+P+'+'+Q,'z='+P+'-'+Q,P+'+'+Q+'='+R]
DATOS=medir()
MALLAS=[malla(i) for i in range(6)]
AX=Figure().add_subplot(projection='3d',proj_type='ortho')
AX.set(xlim=(-5,5),ylim=(-5,5),zlim=(-5,5))
AX.set_box_aspect((1,1,1))
LOGO=Image.open('logo-reoxlab-v2.png').convert('RGB').crop((320,300,1280,1330)).resize((91,98),1)
FUENTE=subprocess.check_output(['fc-match','-f','%{file}','Montserrat'],text=True)

@lru_cache(None)
def fuente(n,peso):
    """Devuelve la fuente de n píxeles con peso variable o monoespaciada si peso es cero."""
    f=ImageFont.truetype(FUENTE if peso else 'DejaVuSansMono.ttf',n)
    if peso and 'Variable' in FUENTE:
        f.set_variation_by_axes([peso])
    return f

def rotulo(im,y,s,n,color=BLANCO,peso=650,x=514,ancho=896):
    """Centra s en (x,y) sobre im con tamaño n, color y peso dados, ajusta al ancho y no retorna."""
    d=ImageDraw.Draw(im)
    while d.textlength(s,font=fuente(n,peso))>ancho:
        n=min(n-1,int(n*ancho/d.textlength(s,font=fuente(n,peso))))
    d.text((x,y),s,color,font=fuente(n,peso),anchor='mm')

@lru_cache(None)
def formula(i):
    """Devuelve la máscara suavizada de la ecuación canónica i."""
    buf=io.BytesIO()
    math_to_image('$'+FORMAS[i]+'$',buf,dpi=520,format='png')
    m=Image.open(buf).convert('L').point(list(reversed(range(256))))
    return m.resize((round(m.width*108/m.height),108),1)

def fondo():
    """Sin argumentos, devuelve el fondo con retícula tenue, logotipo y cabecera."""
    y,x=np.ogrid[:1920,:1080]
    luz=np.exp(-((x-514)/470)**2-((y-940)/630)**2)
    im=Image.fromarray((np.array([19,19,21])+luz[:,:,None]*[15,15,22]).astype('uint8'))
    d=ImageDraw.Draw(im)
    for j in range(44,1060,48):
        for k in range(370,1560,48):
            d.ellipse((j,k,j+2,k+2),'#393940')
    im.paste(LOGO,(310,17))
    rotulo(im,66,'REOX LAB',51,ORO,800,563)
    d.rounded_rectangle((298,130,730,193),32,VINO)
    rotulo(im,161,'Simulado con Python',33)
    return im

BASE=fondo()

def proyectar(p,M,centro):
    """Convierte nodos xyz mediante la matriz M a píxeles dobles y profundidad respecto del centro."""
    x,y,z=proj3d.proj_transform(*p.reshape(-1,3).T,M)
    escala=18800/AX.get_box_aspect()[0]
    return np.stack((1028+escala*x,2*centro-escala*y,z),axis=-1).reshape(p.shape)

def superficie(im,i,t,fraccion):
    """Traza en im la forma i al tiempo t en segundos, con fracción visible por filas. Sin retorno."""
    AX.view_init(elev=19,azim=-62+11*t)
    M=AX.get_proj()
    centro=[925,924,930,942,920,925][i]
    capa=Image.new('RGBA',(2160,3000))
    d=ImageDraw.Draw(capa)
    for j,eje in enumerate(np.eye(3)):
        p=proyectar(np.array([-eje*(3.65 if j<2 else 4.6),eje*(3.65 if j<2 else 4.6)]),M,centro)
        d.line([tuple(r[:2]) for r in p],fill='#888993',width=3)
        x,y=p[1,:2]
        d.text((x,y),'xyz'[j],BLANCO,font=fuente(66,650),anchor='mm',stroke_width=7,stroke_fill='#19191d')
    rgb=bytes.fromhex(COLORES[i][1:])
    for bloque in MALLAS[i]:
        p=proyectar(bloque,M,centro)
        if i==2 and bloque[0,0,2]<0:
            p=p[::-1]
        n=max(2,round(fraccion*len(p)))
        p=p[:n]
        # Se separan los tramos cercanos y lejanos para distinguir ambas caras.
        for cerca in (False,True):
            for lineas in (p[::2],p.transpose(1,0,2)[::4]):
                for linea in lineas:
                    mask=linea[:,2]<1
                    for trozo in np.split(linea,np.flatnonzero(np.diff(mask))+1):
                        if len(trozo)<1 or (trozo[0,2]<1)!=cerca:
                            continue
                        k=len(trozo)
                        inicio=(trozo.ctypes.data-linea.ctypes.data)//linea.strides[0]
                        puntos=linea[max(0,inicio-1):inicio+k+1,:2]
                        color=tuple(int(v*(1 if cerca else .49)) for v in rgb)
                        d.line(list(map(tuple,puntos)),color,5 if cerca else 3)
        if fraccion<1:
            d.line(list(map(tuple,p[-1,:,:2])),BLANCO,6)
    if 3<=t<10:
        for eje,nombre in zip(np.diag([2,3,4]),'abc'):
            p=proyectar(np.array([0*eje,eje]),M,centro)
            d.line(list(map(tuple,p[:,:2])),BLANCO,7)
            x,y=p[1,:2]
            d.ellipse((x-10,y-10,x+10,y+10),fill=BLANCO)
            d.text((x+30,y+28),nombre,ORO,font=fuente(78,800),anchor='mm',stroke_width=8,stroke_fill='#131315')
    capa=capa.resize((1080,1500),Image.Resampling.BILINEAR)
    im.paste(capa,(0,0),capa)

def cuadro(f):
    """Devuelve el fotograma RGB f a 30 cuadros por segundo, con cortes en segundos enteros."""
    t=f/30
    if t>=42:
        im=Image.new('RGB',(1080,1920),VINO)
        rotulo(im,790,'¡Suscríbete!',112,ORO,800)
        rotulo(im,948,'Ciencia y tecnología sin humo',54)
        rotulo(im,1130,'@reoxlab',70,ORO)
        return im
    im=BASE.copy()
    d=ImageDraw.Draw(im)
    if t>=36:
        rotulo(im,317,'Superficies cuádricas',68)
        rotulo(im,431,'¿Qué cambia en la ecuación?',45,ORO)
        for j,(s,nombre) in enumerate(zip(['+ + + = 1','+ + − = 1','− − + = 1','z = + +','z = + −','+ + − = 0'],NOMBRES)):
            y=570+117*j
            d.line((76,y-58,946,y-58),'#49474b',2)
            rotulo(im,y,s,40,COLORES[j],0,212,265)
            rotulo(im,y,nombre,40,BLANCO,600,659,565)
        rotulo(im,1260,'Signos de los términos cuadrados',37,ORO)
        if t<39:
            rotulo(im,1400,f'{DATOS["formas"]} formas de una ecuación general',52)
            rotulo(im,1500,'También cuenta el término independiente.',36)
        else:
            rotulo(im,1380,'EXAMEN DE JEFE FINAL',49,ORO,800)
            rotulo(im,1490,'5 problemas' if t<40.5 else '100 puntos',68)
            rotulo(im,1570,'¿Lo resuelves?',42)
        return im
    i=0 if t<10 else 1 if t<24 else int((t-24)//2)
    frac=min(1,.42+t/3 if t<3 else .08+(t-10)/2 if 10<=t<12 else .74+(t%2)/1.3 if t>=24 else 1)
    superficie(im,i,t,frac)
    titulo='¿Una ecuación, infinitas formas?' if t<3 else NOMBRES[i]
    rotulo(im,282,titulo,65,BLANCO,750)
    nota=NOTAS[i]
    if t<3: nota='¿Cuánto se separan las dos hojas?'
    elif t<10: nota='a, b y c son los semiejes.' if t<7 else '¿Qué pasa si se resta el término en z²?'
    elif t<20: nota='El signo de z² cambia de + a −.' if t<15 else 'La sección más angosta está en z = 0.'
    elif 24<=t<26: nota='¿Dónde se rompe la conexión?'
    elif i==2: nota=f'Los vértices distan {DATOS["distancia"]:g} unidades.'
    rotulo(im,382,nota,39,COLORES[i])
    if 20<=t<24:
        d.rounded_rectangle((58,1315,954,1580),30,'#24242a',outline=COLORES[i],width=2)
        rotulo(im,1358,'PYTHON   /   PARAMETRIZACIÓN',32,COLORES[i])
        for j,s in enumerate(inspect.getsource(una_hoja).splitlines()[2:5]):
            rotulo(im,1420+j*63,s.strip(),47,BLANCO,0,503,840)
    elif t>=3:
        m=formula(i)
        im.paste(BLANCO,(514-m.width//2,1465,514-m.width//2+m.width,1573),m)
    else:
        rotulo(im,1510,'SUPERFICIES CUÁDRICAS',46,ORO,750)
    return im

def bytes_cuadro(f):
    """Devuelve los bytes RGB del fotograma f para la entrada sin compresión de FFmpeg."""
    return cuadro(f).tobytes()

if __name__=='__main__':
    pista=Path.home()/'musica-reoxlab'/f'reoxlab-tema-{TEMA}-45s-norm.wav'
    orden=f'ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -i {pista} -t 45 -c:v libx264 -threads 4 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart {VIDEO}'
    with get_context('fork').Pool(4) as pool, subprocess.Popen(orden.split(),stdin=subprocess.PIPE) as proc:
        for j,b in enumerate(pool.imap(bytes_cuadro,range(1350))):
            proc.stdin.write(b)
            if j%150==0: print(j,flush=True)
        proc.stdin.close()
        assert proc.wait()==0
