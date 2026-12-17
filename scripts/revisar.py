"""Extrae PNG del archivo codificado y prepara la portada para revisión."""
import subprocess
from pathlib import Path
from PIL import Image,ImageDraw
from scripts.render import VIDEO,SLUG,rotulo,ORO

if __name__=='__main__':
    Path('frames').mkdir(exist_ok=True)
    for t in [0,6,22,30,39,43.5,30.9]:
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',VIDEO,'-frames:v','1',f'frames/{t}.png'],check=True)
    im=Image.open('frames/30.9.png').convert('RGB')
    ImageDraw.Draw(im).rectangle((0,210,1080,430),'#131315')
    rotulo(im,277,'Superficies cuádricas',72,ORO,800)
    rotulo(im,380,'¿Cómo se reconoce un paraboloide?',42)
    im.save(SLUG+'-portada.png')
