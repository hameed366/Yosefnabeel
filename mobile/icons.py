import json,sys
from pathlib import Path
# Relaunch inside the preparation virtual environment.
import os
root=Path(__file__).resolve().parent.parent
build=root/'mobile/build'
venv=build/'.iconenv/bin/python'
if sys.prefix==sys.base_prefix:
    os.execv(str(venv),[str(venv),__file__,*sys.argv[1:]])
from PIL import Image
image=Image.open(root/'icon-512.png').convert('RGB')
if sys.argv[1]=='android':
    res=build/'android/app/src/main/res'
    for p in res.glob('mipmap-*/*.png'):
        if p.stem.startswith('ic_launcher'):
            size=Image.open(p).size
            image.resize(size,Image.Resampling.LANCZOS).save(p)
    # Use the full original compass rather than the default Capacitor adaptive art.
    for p in res.glob('mipmap-anydpi-v26/ic_launcher*.xml'):
        p.unlink()
elif sys.argv[1]=='ios':
    iconset=build/'ios/App/App/Assets.xcassets/AppIcon.appiconset'
    iconset.mkdir(parents=True,exist_ok=True)
    image.resize((1024,1024),Image.Resampling.LANCZOS).save(iconset/'AppIcon-1024.png')
    (iconset/'Contents.json').write_text(json.dumps({"images":[{"filename":"AppIcon-1024.png","idiom":"universal","platform":"ios","size":"1024x1024"}],"info":{"author":"xcode","version":1}},indent=2))
else:
    raise SystemExit('Unknown platform')
