import io
from pathlib import Path
import cairosvg
from PIL import Image
source=Path('assets/pwa-icon.svg').read_bytes()
mark=Path('assets/catalogo-splash-mark.svg').read_bytes()
for size in (180,192,512):
    png=cairosvg.svg2png(bytestring=source,output_width=size*3,output_height=size*3)
    image=Image.open(io.BytesIO(png)).convert('RGBA').resize((size,size),Image.Resampling.LANCZOS)
    image.save(f'assets/catalogo-{size}-v4.png',optimize=True)
for size in (192,512):
    # Fill the entire maskable canvas; the complete mark stays within the safe circle.
    canvas=Image.new('RGBA',(size,size),(100,0,168,255))
    width=round(size*.70)
    png=cairosvg.svg2png(bytestring=mark,output_width=width*3)
    safe=Image.open(io.BytesIO(png)).convert('RGBA')
    safe=safe.resize((width,round(safe.height/3)),Image.Resampling.LANCZOS)
    canvas.alpha_composite(safe,((size-safe.width)//2,(size-safe.height)//2))
    canvas.save(f'assets/catalogo-maskable-{size}-v4.png',optimize=True)
