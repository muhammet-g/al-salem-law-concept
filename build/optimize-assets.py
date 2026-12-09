"""Reproducible subsets and AVIF derivatives from the project's existing licensed assets."""

from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image

fonts = Path("public/fonts")
source = Path(
    "docs/design/art-direction/assets/fonts/ibmplexsans/IBMPlexSans[wdth,wght].ttf"
)
font = TTFont(source)
options = subset.Options()
options.flavor = "woff2"
options.layout_features = ["*"]
subsetter = subset.Subsetter(options=options)
subsetter.populate(
    unicodes=list(range(0x0000, 0x0250))
    + list(range(0x2000, 0x2150))
    + list(range(0x2190, 0x2200))
    + [0x2212]
)
subsetter.subset(font)
font = instantiateVariableFont(font, {"wdth": 100}, inplace=False)
font.flavor = "woff2"
font.save(fonts / "ibm-plex-sans-latin.woff2")
for weight in [400, 600]:
    font = TTFont(fonts / f"ibm-plex-arabic-{weight}.woff2")
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(text="العربية")
    subsetter.subset(font)
    font.flavor = "woff2"
    font.save(fonts / f"ibm-plex-arabic-ui-{weight}.woff2")
image = Image.open("docs/design/assets/hero-architecture-v2.png").convert("RGB")
for width in [480, 800, 1024]:
    derivative = image.resize(
        (width, round(image.height * width / image.width)), Image.Resampling.LANCZOS
    )
    derivative.save(
        f"public/images/hero-architecture-v2-{width}.avif", quality=55, speed=6
    )
print([(p.name, p.stat().st_size) for p in fonts.glob("*.woff2")])
print([(p.name, p.stat().st_size) for p in Path("public/images").glob("*.avif")])
