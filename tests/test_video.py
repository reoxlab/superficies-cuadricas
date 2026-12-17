"""Controles del archivo entregado y de la composición."""
import json
import subprocess
import numpy as np
import pytest
from scripts.render import VIDEO,cuadro

def test_formato():
    """Sin parámetros ni retorno, verifica duración, muestreo, dimensiones y códecs."""
    datos=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',VIDEO]))
    video,audio=datos['streams']
    assert (video['width'],video['height'],video['r_frame_rate'])==(1080,1920,'30/1')
    assert int(video['nb_frames'])==1350
    assert video['codec_name']=='h264' and audio['codec_name']=='aac'
    assert float(video['duration'])==float(audio['duration'])==45

@pytest.mark.parametrize('i',range(6))
def test_contraste(i):
    """Renderiza la superficie i y exige píxeles en la ecuación y en la geometría. Sin retorno."""
    a=np.asarray(cuadro(750+60*i))
    assert (a[1465:1573,:,0]>200).sum()>1000
    assert (a[450:1400].max(axis=2)>130).sum()>5000

def test_secuencia():
    """Sin entradas ni retorno, comprueba movimiento, revelado y corte exacto al vino en el MP4."""
    proceso=subprocess.Popen(['ffmpeg','-v','error','-i',VIDEO,'-vf','scale=108:192','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
    cuadros=np.frombuffer(proceso.communicate()[0],dtype=np.uint8).reshape(1350,192,108,3)
    assert proceso.returncode==0
    region=cuadros[:100,45:140,:,0]
    assert 0<(region[0]>80).sum()<(region[95]>80).sum()
    assert np.abs(region[0].astype(int)-region[1]).sum()>1000
    vino=np.abs(cuadros[:,0,0].astype(int)-[128,0,30]).max(axis=1)<6
    assert np.array_equal(vino,np.arange(1350)>=1260)
