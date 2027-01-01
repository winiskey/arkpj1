"""Verify the four original ideographs, the lockup and the Latin character set."""
from math import dist
from xml.etree import ElementTree
from io import BytesIO
import re
import string

from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
import uharfbuzz as hb

from typefoundry import ORIGINAL, OUT, DESKTOP


def shaping(font, text, features=None):
  buffer = BytesIO()
  font.flavor = None
  font.save(buffer)
  face = hb.Face(buffer.getvalue())
  buf = hb.Buffer()
  buf.add_str(text)
  buf.guess_segment_properties()
  hb.shape(hb.Font(face), buf, features or {})
  glyphs = [font.getGlyphName(i.codepoint) for i in buf.glyph_infos]
  return glyphs, sum(p.x_advance for p in buf.glyph_positions)


def geometry(outline):
  # A CFF charstring may omit the final straight segment back to its start.
  parts = []
  segment = []
  for kind, args in outline.value:
    if kind != "closePath":
      segment.append((kind, args))
      continue
    if segment[-1][0] == "lineTo" and dist(segment[-1][1][0], segment[0][1][0]) < .0001:
      segment.pop()
    parts.append(segment)
    segment = []
  assert not segment
  return sorted(parts, key=lambda p: (round(p[0][1][0][0],4),round(p[0][1][0][1],4)))


def compare(a, b):
  assert len(a) == len(b) == 82
  delta = 0
  for contour, ref in zip(a, b):
    assert len(contour) == len(ref)
    for (kind,points),(other,expected) in zip(contour,ref):
      assert kind == other and len(points) == len(expected)
      delta = max(delta, *(dist(p,q) for p,q in zip(points,expected)))
  assert delta < .0001, delta
  return delta


def check_seal(f):
  src = ElementTree.parse(ORIGINAL).getroot()
  pen = RecordingPen()
  parse_path(src.find(".//{*}path").get("d"),pen)
  source = geometry(pen)
  chars = f.getBestCmap()
  assert {chr(cp) for cp in chars if 0x4E00 <= cp < 0xA000} == set("荆楚歌贰")
  assert shaping(f,"荆楚歌贰") == (["fullmark"],8300)
  assert shaping(f,"荆楚歌贰",{"liga":False})[0] == [chars[ord(c)] for c in "荆楚歌贰"]
  assert shaping(f,"荆楚歌")[0] == [chars[ord(c)] for c in "荆楚歌"]
  assert (OUT/"title-bitmap.svg").read_bytes() == ORIGINAL.read_bytes()
  # Compare all cubic control points, both as a single mark and as individual glyphs.
  for text in ("\uE001", "\uE000荆楚歌·贰"):
    pen = RecordingPen()
    offset = 24
    for letter in text:
      name = chars[ord(letter)]
      outline = f.getGlyphSet()[name]
      outline.draw(TransformPen(pen,(.02,0,0,-.02,offset,160)))
      offset += f["hmtx"][name][0] / 50
    delta=compare(geometry(pen),source)
    print("    82 contours. Maximum point deviation in SVG units:",round(delta,8))


def check_latin(f):
  chars = f.getBestCmap()
  assert set(map(ord,string.ascii_letters + string.digits + string.punctuation + " ")) <= set(chars)
  assert len(chars)==105
  for ch in string.ascii_letters+string.digits+string.punctuation:
    name = chars[ord(ch)]
    pen = RecordingPen()
    f.getGlyphSet()[name].draw(pen)
    assert pen.value, ch
    assert f["hmtx"][name][0]>0
  for pair in ["tt","ff","fl","fi","th"]:
    assert shaping(f,pair)[0] == ["_".join(pair)]
    assert shaping(f,pair,{"liga":False})[0] == list(pair)
  assert shaping(f,"JSg",{"ss01":True})[0] == ["J.ss01","S.ss01","g.ss01"]
  assert shaping(f,"AV")[1] < shaping(f,"AV",{"kern":False})[1]
  for phrase in ["Jingchu Song III","The Blackflow of Drowning Seekers","Live Broadcast","Field Manual",
                 "Field Notes","Schedule","Teams","Archives","Lotus nocturna","03 · Field Manual"]:
    assert ".notdef" not in shaping(f,phrase)[0]
  print("    105 characters, 5 ligatures, 3 alternate forms and kerning passed")


def check_manuscript():
  root = OUT.parent
  folder = root / "voynich"
  page = (root / "index.html").read_text(encoding="utf8")
  rings = re.findall(r"<textPath[^>]*>([^<]+)", page)
  notes = re.findall(r"<text [^>]*>([^<]+)</text>", page)
  proof = (folder / "index.html").read_text(encoding="utf8")
  assert len(rings) == 6 and len(notes) == 4
  assert rings == re.findall(r"<textPath[^>]*>([^<]+)", proof)
  assert "SIL Open Font License" in (folder / "OFL.txt").read_text(encoding="utf8")
  for file, notice, samples in [
    ("Voynich123.woff2", "public domain", rings),
    ("FairfaxV101HD.ttf", "Open Font License", notes),
  ]:
    with TTFont(folder / file,checkChecksums=2,recalcTimestamp=False) as face:
      assert notice in face["name"].getDebugName(0)
      for sample in samples + ["Jingchu Song"]:
        assert ".notdef" not in shaping(face,sample)[0], (file,sample)
      print(file, "verified", len(samples), "inscriptions and licensing metadata")


if __name__ == "__main__":
  check_manuscript()
  for stem,check in [("jingchu-seal",check_seal),("blackflow-folia",check_latin)]:
    for path in (OUT/(stem+".woff2"),DESKTOP/(stem+".otf")):
      print(path.name)
      with TTFont(path,checkChecksums=2,recalcTimestamp=False) as f:
        assert f["head"].unitsPerEm == (3500 if stem=="jingchu-seal" else 1000)
        assert "CFF " in f and "GSUB" in f
        check(f)
