"""Coordenadas adimensionales y mediciones sobre los nodos del vídeo."""
import json
from pathlib import Path
import numpy as np

a,b,c = 2,3,4
N = 49

def una_hoja(u,v):
    """Devuelve x, y, z para azimut u en radianes y parámetro hiperbólico v."""
    x = a*np.cos(u)*np.cosh(v)
    y = b*np.sin(u)*np.cosh(v)
    z = c*np.sinh(v)
    return x,y,z

def malla(i):
    """Devuelve bloques de nodos (fila, columna, xyz) de la superficie i, de 0 a 5."""
    u,v=np.meshgrid(np.linspace(0,2*np.pi,97),np.linspace(-1,1,N))
    X,Y=a*np.cos(u),b*np.sin(u)
    if i==0:
        r=np.cos(v*np.pi/2)
        datos=[(X*r,Y*r,c*np.sin(v*np.pi/2))]
    elif i==1:
        datos=[una_hoja(u,.8*v)]
    elif i==2:
        h=.24*(v+1)
        datos=[(X*np.sinh(h),Y*np.sinh(h),s*c*np.cosh(h)) for s in (-1,1)]
    elif i==3:
        r=.69*(v+1)
        datos=[(X*r,Y*r,r*r)]
    elif i==4:
        p,q=np.meshgrid(np.linspace(-1.1,1.1,97),np.linspace(-1.1,1.1,N))
        datos=[(a*p,b*q,p*p-q*q)]
    elif i==5:
        datos=[(X*v,Y*v,c*v)]
    else:
        raise ValueError(i)
    return [np.stack(d,axis=-1) for d in datos]

def medir():
    """Sin argumentos, devuelve extremos, separación y residuos máximos de las seis mallas."""
    errores=[]
    for i in range(6):
        x,y,z=np.concatenate(malla(i)).reshape(-1,3).T
        p,q,r=(x/a)**2,(y/b)**2,(z/c)**2
        errores.append(float(abs([p+q+r-1,p+q-r-1,r-p-q-1,p+q-z,p-q-z,p+q-r][i]).max()))
    inferior,superior=malla(2)
    return dict(semiejes=malla(0)[0].max(axis=(0,1)).tolist(),
                distancia=float(superior[:,:,2].min()-inferior[:,:,2].max()),
                residuos=errores,formas=len(errores))

def examen():
    """Sin argumentos, calcula centro, radios y áreas de cortes horizontales del examen."""
    D=np.diag([4,9,16])
    centro=np.linalg.solve(2*D,[16,-18,0])
    radios=np.sqrt((119+centro@D@centro)/D.diagonal())
    # Se expresa cada corte cerrado como A x² + B y² = K.
    alturas=[0,0,8,0,0,4]
    cortes=[(4,9,119+centro@D@centro),
            (1/9,1/4,1+alturas[1]**2/16),
            (1/9,1/4,alturas[2]**2/16-1),
            (1/4,1/9,alturas[3]+2),
            (1/4,-1/9,alturas[4]),
            (1/4,1/9,alturas[5]**2/16)]
    areas=[float(np.sqrt(K/A)*np.sqrt(K/B)) if A*B>0 else None for A,B,K in cortes]
    h=float(np.sqrt(1/(1/16)))
    return dict(centro=centro.tolist(),semiejes=radios.tolist(),
                areas_sobre_pi=areas,
                alturas=alturas,vertices_z=[[-h,h],-cortes[3][2],0,0])

if __name__=='__main__':
    Path('resultados/cifras.json').write_text(json.dumps(dict(mallas=medir(),examen=examen()),indent=2)+'\n')
