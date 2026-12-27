# create-reactor brand illustration

The original scene depicts the generator's actual conceptual flow: terminal choices (preset or flags), project files and configuration, then a React app. It is a product illustration, not a screenshot of a generated project or proof of a successful build.

The reproducible Blender scene is [render-hero.py](render-hero.py). All geometry, materials, lighting and camera are built locally; there are no downloaded models, texture maps, fonts or customer data.

From the repository root, with Blender 4.3.2 and Python Pillow installed:

```sh
blender -b -t 2 -P docs/brand/render-hero.py
python3 -c 'from PIL import Image, ImageFilter; a=Image.open("docs/brand/hero-render.png").convert("RGBA"); b=Image.new("RGBA",a.size,(0,0,0,255)); b.alpha_composite(a); b.convert("RGB").crop((0,100,1440,620)).filter(ImageFilter.GaussianBlur(.45)).resize((1200,433),Image.Resampling.LANCZOS).save("docs/brand/scaffold-flow.webp",quality=90,method=6)'
```

The original 1440 × 720 transparent Cycles output uses 80 samples. The web export uses slight downsampling and a subpixel smoothing filter to preserve the rounded, glossy surfaces without visible film grain. The intermediate PNG is not shipped. Different Blender or CPU versions may produce subtly different pixels.

The artwork and source are documentation-only: no package dependencies, CLI behavior, generated starter files, versions, or publishing configuration change.
