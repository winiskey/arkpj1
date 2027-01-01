"""Assemble a self-contained site and a separate desktop/web type kit."""
from base64 import b64encode
from html.parser import HTMLParser
from pathlib import Path
import re
import zipfile
from xml.etree import ElementTree

from PIL import Image
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parents[1]/"output"/"blackflow"
FONTS = ("index.html", "specimen.css", "specimen.js", "type.css",
         "title-bitmap.svg", "jingchu-seal.woff2", "blackflow-folia.woff2", "README.md")
SITE = ("index.html", "blackflow.css", "records.css", "blackflow.js",
        "passage.js", "atmosphere.js")
TYPEFACES = ("blackflow-folia", "jingchu-seal")
MANUSCRIPT = ("faces.css", "Voynich123.woff2", "FairfaxV101HD.ttf", "OFL.txt", "README.md")


class LocalLinks(HTMLParser):
  def __init__(self):
    super().__init__()
    self.links=set()

  def handle_starttag(self, tag, attrs):
    for key,value in attrs:
      if key in ("src","href") and value and not value.startswith("#"):
        self.links.add(value.split("#")[0])


def validate(files):
  available = {file.resolve() for file in files.values()}
  assert len(available)==len(files)
  for name,file in files.items():
    assert file.is_file() and not name.startswith("/") and ".." not in Path(name).parts
    references = set()
    if file.suffix in (".html",".css",".js"):
      value=file.read_text(encoding="utf8").replace("http://www.w3.org/2000/svg","")
      assert not re.search(r"(?:https?:)?//[a-zA-Z0-9]|[A-Za-z]:[\\/]|references/|ArknightsGameResource",value), name
      if file.suffix==".html":
        parser=LocalLinks()
        parser.feed(value)
        references=parser.links
      if file.suffix==".css":
        references.update(re.findall(r"""url\(\s*["']?([^"' #)]+)""",value))
      if file.suffix==".js":
        references.update(re.findall(r'"(art/[\w.-]+\.webp)"',value))
      if file.name=="passage.js":
        textures = re.search(r"const textures = \[(.*?)\]",value).group(1)
        references.update("art/"+item+".webp" for item in re.findall(r'"(\w+)"',textures))
      for ref in references:
        assert (file.parent/ref).resolve() in available, (name,ref)
    elif file.suffix==".webp":
      with Image.open(file) as im:
        im.load()
    elif file.suffix==".svg":
      assert ElementTree.parse(file).getroot().tag.endswith("svg")
    elif file.suffix in (".otf",".woff2",".ttf"):
      with TTFont(file,checkChecksums=2) as font:
        assert font.getBestCmap()
        if file.stem in TYPEFACES:
          assert "GSUB" in font
        else:
          assert set(map(ord,"fa19s 9hae ay Akam")) <= set(font.getBestCmap())


def embedded_type(directory, sheet):
  # Local documents can have separate opaque origins. Embed only the fonts
  # in the offline HTML and keep the reusable CSS and download files intact.
  css = (directory / sheet).read_text(encoding="utf8")
  for filename in re.findall(r'url\("([^"]+\.(?:woff2|ttf))"\)', css):
    file = directory / filename
    token = f'url("{file.name}")'
    assert css.count(token) == 1, file
    data = b64encode(file.read_bytes()).decode("ascii")
    css = css.replace(token, f'url("data:font/{file.suffix[1:]};base64,{data}")')
  return "<style>\n" + css + "</style>"


def offline_page(path, style, manuscript):
  page = path.read_text(encoding="utf8")
  # Both pages preload the external fonts for HTTP. The embedded copies
  # are available during HTML parsing, so the offline pages need no preload.
  page, preloads = re.subn(r'(?m)^ *<link rel="preload" [^>]*as="font"[^>]*>\n', "", page)
  page, sheets = re.subn(r'<link rel="stylesheet" href="(?:\.\./)?(?:fonts/)?type\.css">',
                         lambda _: style, page)
  page, extras = re.subn(r'<link rel="stylesheet" href="(?:voynich/)?faces\.css">',
                         lambda _: manuscript, page)
  assert sheets == 1 and extras == int(path.parent.name != "fonts"), path
  assert preloads == {"fonts":2, "blackflow":3, "voynich":0}[path.parent.name], path
  return page.encode("utf8")


def build(target, files):
  validate(files)
  style = embedded_type(ROOT/"fonts", "type.css")
  manuscript = embedded_type(ROOT/"voynich", "faces.css")
  contents = {name: offline_page(file, style, manuscript) if file.suffix == ".html" else file.read_bytes()
              for name, file in files.items()}
  temp = target.with_suffix(".tmp")
  with zipfile.ZipFile(temp, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=7) as archive:
    for name, data in sorted(contents.items()):
      archive.writestr(name, data)
  with zipfile.ZipFile(temp, "r") as archive:
    assert archive.testzip() is None
    assert set(archive.namelist()) == set(contents)
    assert all(archive.read(name) == data for name, data in contents.items())
  temp.replace(target)
  print(target.name,len(files),"files,",target.stat().st_size,"bytes")


if __name__=="__main__":
  OUT.mkdir(exist_ok=True,parents=True)
  kit={name:ROOT/"fonts"/name for name in FONTS}
  prototype={name:ROOT/name for name in SITE}
  prototype.update({"art/"+file.name:file for file in (ROOT/"art").iterdir()
                    if file.suffix in (".webp",".svg")})
  prototype.update({"fonts/"+name:path for name,path in kit.items()})
  for name in MANUSCRIPT:
    kit["voynich/"+name] = prototype["voynich/"+name] = ROOT/"voynich"/name
  for name in ("index.html", "study.css", "study.js"):
    prototype["voynich/"+name] = ROOT/"voynich"/name
  for stem in TYPEFACES:
    kit["desktop/"+stem+".otf"]=OUT/"type"/(stem+".otf")
  build(OUT/"荆楚歌-黑流树海-离线原型.zip",prototype)
  build(OUT/"荆楚歌-中英文字体.zip",kit)
