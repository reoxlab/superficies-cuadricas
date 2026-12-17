"""Validación independiente por sustitución y por integración de las secciones."""
import numpy as np
import pytest
from scripts.modelo import examen,medir,malla

def test_mallas():
    """Sin entradas ni retorno, comprueba residuos y distancia euclidiana mínima entre vértices."""
    assert max(medir()['residuos'])<1e-12
    assert medir()['semiejes']==[2,3,4]
    assert medir()['distancia']==8

@pytest.mark.parametrize('i',range(5))
def test_examen(i):
    """Verifica el problema i por sustitución sobre el contorno, sin devolver valores."""
    e=examen()
    t=np.linspace(0,2*np.pi,10001)
    u,v=np.cos(t),np.sin(t)
    if i==0:
        h,k,l=e['centro']
        a,b,c=e['semiejes']
        x,y,z=h+a*u,k+b*v,l
        assert 16*(l+c)**2+4*h*h+9*k*k-16*h+18*k==119
        residuos=[4*x*x+9*y*y+16*z*z-16*x+18*y-119]
    elif i==1:
        residuos=[]
        for j,s in [(1,1),(2,-1)]:
            z=e['alturas'][j]
            r=np.sqrt(e['areas_sobre_pi'][j]/6)
            x,y=3*r*u,2*r*v
            residuos.append(s*(x*x/9+y*y/4-z*z/16)-1)
            assert np.isclose(np.sum(x[:-1]*np.diff(y)),6*np.pi*r*r)
        assert np.allclose(np.square(e['vertices_z'][0]),16)
    elif i==2:
        x,y=2*np.sqrt(2)*u,3*np.sqrt(2)*v
        residuos=[x*x/4+y*y/9-2]
        assert e['vertices_z'][1]==-2
    elif i==3:
        assert e['areas_sobre_pi'][4] is None
        residuos=[t*t/4-(s*1.5*t)**2/9 for s in (-1,1)]
    else:
        x,y=2*u,3*v
        residuos=[x*x/4+y*y/9-e['alturas'][5]**2/16]
    assert np.max(np.abs(residuos))<1e-10
    if i in (0,2,4):
        assert np.isclose(np.sum(x[:-1]*np.diff(y)),np.pi*e['areas_sobre_pi'][i+(i>0)])
