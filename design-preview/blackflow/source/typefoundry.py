"""Build local cubic OpenType and WOFF2 fonts for the Jingchu site."""
from pathlib import Path
from shutil import copyfile
from xml.etree import ElementTree
from fontTools.fontBuilder import FontBuilder
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "fonts"
DESKTOP = ROOT.parents[1] / "output" / "blackflow" / "type"
ORIGINAL = ROOT.parents[1] / "public" / "title-bitmap.svg"


def emit(family, stem, em, up, down, glyphs, cmap, features, height, xheight):
  """glyphs maps each glyph name to (horizontal advance, recorded cubic outline)."""
  fb = FontBuilder(em, isTTF=False)
  ps_name = family.replace(" ", "") + "-Regular"
  fb.setupGlyphOrder(list(glyphs))
  fb.setupCharacterMap(cmap)
  metrics, cs = {}, {}
  for name, (advance, outline) in glyphs.items():
    bounds = BoundsPen(None)
    outline.replay(bounds)
    metrics[name] = (advance, round(bounds.bounds[0]) if bounds.bounds else 0)
    char = T2CharStringPen(advance, None, roundTolerance=0 if stem == "jingchu-seal" else .5)
    outline.replay(char)
    # Keep even the intermediate points of collinear SVG segments.
    cs[name] = char.getCharString(optimize=stem != "jingchu-seal")
  fb.setupCFF(ps_name, {"FullName":family, "FamilyName":family, "Weight":"Regular",
                        "version":"1.000", "Notice":"Jingchu Song tournament identity."}, cs, {})
  fb.setupHorizontalMetrics(metrics)
  fb.setupHorizontalHeader(ascent=up, descent=down, lineGap=0)
  fb.setupNameTable({
    "familyName":family, "styleName":"Regular", "uniqueFontIdentifier":"1.000;JCGT;"+ps_name,
    "fullName":family, "psName":ps_name, "version":"Version 1.000",
    "designer":"Jingchu Song", "copyright":"Jingchu Song tournament project"
  })
  fb.setupOS2(sTypoAscender=up, sTypoDescender=down, sTypoLineGap=0, usWinAscent=up,
              usWinDescent=-down, usWeightClass=400, fsType=0, sxHeight=xheight,
              sCapHeight=height, achVendID="JCGT", fsSelection=0xC0, version=4)
  fb.setupPost()
  fb.setupMaxp()
  addOpenTypeFeaturesFromString(fb.font, "languagesystem DFLT dflt; languagesystem latn dflt; languagesystem hani dflt;\n"+features)
  fb.font.recalcTimestamp = False
  fb.font["head"].created = fb.font["head"].modified = 3850070400
  DESKTOP.mkdir(parents=True, exist_ok=True)
  OUT.mkdir(exist_ok=True)
  fb.font.save(DESKTOP/(stem+".otf"))
  fb.font.flavor="woff2"
  fb.font.save(OUT/(stem+".woff2"))
  print(f"{family}: {len(cmap)} encoded characters, {(OUT/(stem+'.woff2')).stat().st_size} bytes (WOFF2)")


def seal():
  # Preserve the Inkscape control points. Only units, baseline and Y direction change.
  original=ElementTree.parse(ORIGINAL).getroot()
  assert original.get("viewBox")=="24 98 166 70"
  source=RecordingPen()
  parse_path(original.find(".//{*}path").get("d"),source)
  pieces=[]
  for opname,args in source.value:
    if opname=="moveTo": current=RecordingPen()
    getattr(current,opname)(*args)
    if opname=="closePath":
      b=BoundsPen(None)
      current.replay(b)
      pieces.append((b.bounds,current))
  assert len(pieces)==82
  # The knot and the tower are ornaments, never assigned to Chinese characters.
  parts=[
    (0xE000,"tower",24,66.52), (ord("荆"),"uni8346",66.52,94.40),
    (ord("楚"),"uni695A",94.40,122.22), (ord("歌"),"uni6B4C",122.22,150.36),
    (0x00B7,"knot",150.36,164.30), (ord("贰"),"uni8D30",164.30,192.40),
  ]
  glyphs={".notdef":(1750,RecordingPen()),"space":(875,RecordingPen())}
  cmap={32:"space"}
  # The Windows browser clipped this particularly wide CFF glyph at 7000 UPM.
  # At 3500 UPM the 166-unit viewBox fits without rounding its Bezier handles.
  unit=50
  assigned=0
  for code,name,left,right in parts+[(0xE001,"fullmark",24,192.40)]:
    rec=RecordingPen()
    pen=TransformPen(rec,(unit,0,0,-unit,-left*unit,160*unit))
    for (x1,_,x2,_),contour in pieces:
      if left<=x1 and x2<=right:
        contour.replay(pen)
        if name!="fullmark":assigned+=1
    assert rec.value
    # The original lockup has a 166 x 70 viewport. Keep the untrimmed curves.
    glyphs[name]=(166*unit if name=="fullmark" else round((right-left)*unit),rec)
    cmap[code]=name
  assert assigned==len(pieces)
  emit("Jingchu Seal","jingchu-seal",3500,3100,-400,glyphs,cmap,
       "feature liga { sub uni8346 uni695A uni6B4C uni8D30 by fullmark; } liga;",3000,2200)
  copyfile(ORIGINAL, OUT/"title-bitmap.svg")


if __name__=="__main__":
  import sys
  seal()
  if "--seal-only" not in sys.argv:
    from folia import write_latin
    write_latin(emit)
