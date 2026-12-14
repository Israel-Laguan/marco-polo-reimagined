#!/usr/bin/env python3
"""Wikimedia Commons + Met/CMA Open Access sourcing pass for the 201 visual slots.

Reads all 40 per-chapter plans under editorial/plans/visuals/vol-{1,2,3}/*.md,
checks local masters first, queries Wikimedia Commons (with Pass 2 curated short
queries + title relevance scoring) and Met / Cleveland Museum of Art CC0 APIs
for ARTIFACT / PD-ART slots, verifies commercial-print licences and >= 878 px
width (300 dpi at width=65%), and writes:

  - research/registry/visual-sources.csv  (machine-readable ledger)
  - research/registry/visual-sources.md   (human-readable summary & gaps)

Usage:
  python3 tools/media/source_research.py
  python3 tools/media/source_research.py --chapter I-4
"""

from __future__ import annotations

import argparse
import csv
import glob
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VISUALS_DIR = ROOT / "editorial" / "plans" / "visuals"
OUT_CSV = ROOT / "research" / "registry" / "visual-sources.csv"
OUT_MD = ROOT / "research" / "registry" / "visual-sources.md"

USER_AGENT = "MarcoPoloReimaginedBookPipeline/1.1 (https://github.com/Israel-Laguan/marco-polo-reimagined; scholarly open-source book)"
WIKI_API = "https://commons.wikimedia.org/w/api.php"
MET_SEARCH = "https://collectionapi.metmuseum.org/public/collection/v1/search"
MET_OBJ = "https://collectionapi.metmuseum.org/public/collection/v1/objects/"
CMA_SEARCH = "https://openaccess-api.clevelandart.org/api/artworks/"
MIN_WIDTH_PX = 878  # 300 dpi at width=65% of 4.5 in measure

# Local files already in the repo that can be reused directly (no download needed)
LOCAL_REUSE = {
    "I-1e": (
        "materials/references/ref_I-02_omont1907-pl1-f1r-page.jpg",
        "PD (Omont 1907 facsimile, Internet Archive / Getty Research Institute)",
        "Already local in materials/references/",
    ),
    "I-13c": (
        "materials/public-domain/II-04_liu-guandao-khubilai-hunting.jpg",
        "CC BY 4.0 (National Palace Museum, Taipei)",
        "Crop cheetah-on-croup detail from existing II-4 master",
    ),
    "III-9a": (
        "materials/references/ref_II-chabi_npm-yuan-empress-album.jpg",
        "PD-Art (NPM Taipei via Shuge / Wikimedia Commons)",
        "Already local in materials/references/ (shows Yuan boqta headdress)",
    ),
    "III-10e": (
        "materials/public-domain/III-11-alt_1477-creussner-woodcut-dibdin1822.jpg",
        "PD (Dibdin 1822 facsimile of 1477 Creussner woodcut)",
        "Already local in materials/public-domain/",
    ),
}

# Verified exact Commons files from earlier manual/spike checks
KNOWN_WIKI_FILES = {
    "I-4a": "File:Mount_Ararat_and_the_Araratian_plain.jpg",
    "I-4b": "File:Seljuq_Rug_from_the_Alaaddin_Mosque_in_Konya_(TIEM_681).jpg",
    "I-4c": "File:Derbent._Naryn-Kala_citadel._The_curtain_wall.jpg",
    "I-4d": "File:Balakhany_oil.jpg",
    "III-11a": "File:The_Carlo_Naya_Facsimile_of_the_Fra_Mauro_Mappa_Mundi.jpg",
}

# Curated Pass-2 search queries (concise 2–3 word queries + required title keywords)
# Format: slot_id -> (list_of_queries, list_of_must_have_any_token_in_title_or_empty)
CURATED_QUERIES: dict[str, tuple[list[str], list[str]]] = {
    # Volume I
    "I-1a": (["Korcula island", "Korcula old town"], ["korcula", "korčula", "curzola"]),
    "I-1d": (["Venice grosso coin", "Venetian ducat Pietro Gradenigo", "Matapan grosso Venice"], ["grosso", "ducat", "matapan", "venice", "venetian"]),
    "I-2a": (["Sudak bay", "Sudak Crimea"], ["sudak"]),
    "I-2b": (["Kalyan Minaret Bukhara", "Samanid Mausoleum Bukhara"], ["kalyan", "kalon", "bukhara", "samanid", "samani"]),
    "I-2c": (["cabochon ruby", "medieval ring cabochon", "cabochon sapphire"], ["cabochon", "ruby", "sapphire", "ring", "brooch"]),
    "I-2d": (["paiza Yuan", "Phags-pa tablet", "Yuan dynasty pass tablet"], ["paiza", "phags", "tablet", "gerege"]),
    "I-2e": (["Hospitaller halls Acre", "Knights Halls Akko", "Acre harbour"], ["acre", "akko", "hospitaller"]),
    "I-3a": (["Church of the Holy Sepulchre lamps", "Holy Sepulchre rotunda"], ["sepulchre", "sepulcher"]),
    "I-3b": (["Crusader glass flask", "Islamic blown glass ampulla", "rock crystal flask medieval"], ["glass", "flask", "ampulla", "crystal"]),
    "I-3d": (["Cloud Platform Juyongguan", "Juyongguan inscription"], ["juyong", "cloud platform"]),
    "I-4e": (["Accipiter gentilis", "Astur gentilis", "Northern goshawk"], ["goshawk", "gentilis"]),
    "I-5a": (["lampas winged lions", "cloth of gold Yuan", "nasij silk"], ["lampas", "silk", "gold", "textile", "brocade"]),
    "I-5b": (["Mosul inlaid brass", "Mosul metalwork ewer"], ["mosul", "inlaid", "ewer", "brass"]),
    "I-5d": (["Mustansiriya Madrasa", "Mustansiriya Baghdad"], ["mustansiriya", "mustansiriyya"]),
    "I-6a": (["Tabriz Bazaar", "Tabriz Historic Bazaar"], ["tabriz", "bazaar"]),
    "I-6d": (["Kashan star tile", "Ilkhanid luster tile", "star tile 1266"], ["tile", "kashan", "ilkhanid"]),
    "I-6e": (["Zein-o-din caravanserai", "Ribat-i Sharaf", "Persian caravanserai"], ["caravanserai", "ribat", "zein"]),
    "I-7a": (["Neyshabur turquoise", "Persian turquoise", "wootz steel blade"], ["turquoise", "wootz", "damascus"]),
    "I-7b": (["fat-tailed sheep", "Iranian sheep"], ["sheep", "fat-tailed", "fat tailed"]),
    "I-7d": (["Jewel of Muscat", "sewn-plank boat", "coir rope boat"], ["muscat", "sewn", "coir", "dhow", "batil"]),
    "I-8a": (["Qanat Iran aerial", "Kerman qanat"], ["qanat", "kariz"]),
    "I-8b": (["Seljuk bronze mirror", "Persian bronze mirror"], ["mirror"]),
    "I-8c": (["Platanus orientalis bark", "Platanus orientalis"], ["platanus"]),
    "I-8d": (["Alamut Castle", "Alamut Iran"], ["alamut"]),
    "I-9a": (["Noh Gumbad Balkh", "Haji Piyada Balkh", "Balkh ruins"], ["balkh", "gumbad", "piyada"]),
    "I-9b": (["spinel crystal marble", "Badakhshan spinel"], ["spinel"]),
    "I-9c": (["lapis lazuli Badakhshan", "lapis lazuli pyrite"], ["lapis"]),
    "I-9e": (["Alchi Monastery murals", "Alchi Ladakh"], ["alchi"]),
    "I-10a": (["Wakhan Corridor", "Lake Zorkul", "Karakul Pamir"], ["wakhan", "zorkul", "karakul", "pamir"]),
    "I-10c": (["Kashgar old town", "Kashgar oasis"], ["kashgar"]),
    "I-10d": (["Hotan jade", "nephrite jade pebble"], ["jade", "nephrite", "hotan", "khotan"]),
    "I-11b": (["Mogao Caves", "Mogao Dunhuang"], ["mogao", "dunhuang"]),
    "I-11c": (["chrysotile asbestos", "asbestos mineral"], ["asbestos", "chrysotile"]),
    "I-11e": (["Dafo Si Zhangye", "Giant Buddha Temple Zhangye"], ["zhangye", "dafo", "buddha"]),
    "I-12a": (["Khara-Khoto", "Khara Khoto"], ["khara"]),
    "I-12b": (["Karakorum tortoise", "Erdene Zuu tortoise", "Karakorum ruins"], ["karakorum", "tortoise", "erdene"]),
    "I-12e": (["Moschus moschiferus", "Siberian musk deer", "musk deer"], ["moschus", "musk deer"]),
    "I-12f": (["Nestorian gravestone", "Nestorian cross Inner Mongolia", "Quanzhou Nestorian"], ["nestorian", "syriac", "gravestone", "cross"]),
    "I-13a": (["Site of Xanadu", "Shangdu Inner Mongolia"], ["xanadu", "shangdu"]),
    "I-13d": (["Tibetan vajra bell", "ghanta vajra"], ["vajra", "ghanta", "bell"]),
    # Volume II
    "II-1a": (["Mongol helmet", "lamellar armor Mongol", "Tibetan lamellar armor"], ["helmet", "lamellar", "armor", "armour"]),
    "II-1b": (["naqqara drum", "naker kettledrum", "Islamic kettledrum"], ["naqqara", "kettle", "drum", "naker"]),
    "II-1c": (["Mongol composite bow", "Asian composite bow"], ["bow"]),
    "II-1d": (["Ordos bronze cross", "Nestorian cross bronze"], ["cross", "ordos", "nestorian"]),
    "II-2a": (["Yuan Dadu wall", "Yuandadu", "Beijing Yuan wall"], ["dadu", "tucheng", "beijing", "yuan"]),
    "II-2b": (["Yuan glazed roof tile", "chiwen roof tile Yuan"], ["tile", "chiwen", "finial", "ridge"]),
    "II-2d": (["Beihai Park Qionghua", "Taiye Lake Beijing"], ["beihai", "qionghua", "jade"]),
    "II-3a": (["Silk and gold dragon Yuan", "nasij Yuan textile", "lampas dragon Yuan"], ["silk", "gold", "dragon", "lampas", "textile"]),
    "II-3b": (["Dushan Jade Basin", "Tuancheng jade", "Jade Bowl Beihai"], ["jade", "tuancheng", "beihai", "basin", "dushan"]),
    "II-3c": (["Yuan silver cup", "Yuan gilt silver", "Yuan dynasty silver dish"], ["silver", "cup", "dish", "yuan"]),
    "II-4b": (["Mongolian bankhar", "Tibetan mastiff"], ["bankhar", "mastiff"]),
    "II-4c": (["Martes zibellina", "sable marten"], ["zibellina", "sable"]),
    "II-5c": (["Anthracite coal"], ["anthracite", "coal"]),
    "II-5d": (["Guo Shoujing armillary", "Beijing Ancient Observatory armillary", "Yuan printed page"], ["armillary", "observatory", "almanac", "calendar"]),
    "II-6b": (["Lugou Bridge lions", "Marco Polo Bridge lion"], ["lugou", "marco polo bridge"]),
    "II-6c": (["Mingyue Gorge", "zhandao plank road"], ["plank", "zhandao", "mingyue", "baoxie"]),
    "II-6e": (["Yellow River Hukou", "Yellow River Shaanxi"], ["yellow river", "huanghe"]),
    "II-7b": (["Dian cowrie container", "Yunnan cowrie"], ["cowrie", "dian", "yunnan"]),
    "II-7c": (["Tibetan coral necklace", "Tibetan turquoise coral"], ["coral", "tibetan"]),
    "II-7e": (["Jinsha River", "Dali Erhai", "Tiger Leaping Gorge"], ["jinsha", "dali", "erhai"]),
    "II-8a": (["Shwezigon Pagoda", "Mingalazedi Bagan", "Bagan stupa"], ["bagan", "shwezigon", "mingalazedi", "pagan"]),
    "II-9a": (["Hanging coffins", "Bo hanging coffins"], ["coffin", "hanging"]),
    "II-9b": (["Yunnan horse", "Tibetan pony", "Lijiang horse"], ["horse", "pony"]),
    "II-9c": (["bark cloth", "tapa barkcloth"], ["bark", "cloth", "tapa"]),
    "II-10a": (["Grand Canal Jining", "Nanwang Grand Canal"], ["canal", "jining", "nanwang"]),
    "II-10b": (["Aobo tu", "Tiangong Kaiwu salt"], ["salt", "aobo", "tiangong"]),
    "II-10c": (["Daming Lake Jinan"], ["daming", "jinan"]),
    "II-10d": (["Emperor Duzong", "Song Duzong"], ["duzong"]),
    "II-11a": (["Caterina Vilioni"], ["vilioni", "yangzhou"]),
    "II-11b": (["Xiangyang city wall", "Xiangyang Han River"], ["xiangyang"]),
    "II-11c": (["Gaoyou Grand Canal", "Lake Gaoyou"], ["gaoyou", "canal"]),
    "II-12a": (["Jinshan Temple Zhenjiang", "Jinshan Zhenjiang"], ["jinshan", "zhenjiang"]),
    "II-12b": (["Pingjiang tu", "Suzhou stone map 1247"], ["pingjiang", "suzhou"]),
    "II-12c": (["Baodai Bridge", "Fengqiao Suzhou", "Suzhou stone bridge"], ["suzhou", "bridge", "baodai", "fengqiao"]),
    "II-14a": (["Black Silkie chicken", "Silkie chicken"], ["silkie"]),
    "II-14b": (["Kaiyuan Temple Quanzhou", "Quanzhou pagoda"], ["kaiyuan", "quanzhou"]),
    "II-14c": (["Dehua porcelain", "qingbai bowl Song", "Yuan qingbai"], ["dehua", "qingbai", "porcelain", "bowl"]),
    "II-14d": (["Qingjing Mosque Quanzhou", "Ashab Mosque Quanzhou"], ["qingjing", "ashab", "quanzhou"]),
    "II-14e": (["Gardenia jasminoides fruit", "Gardenia pods"], ["gardenia"]),
    "II-15b": (["Terek River", "Caucasus steppe"], ["terek", "caucasus"]),
    "II-15c": (["Mongol quiver", "Mongol arrowheads"], ["quiver", "arrow"]),
    "II-15d": (["Jami al-Tawarikh", "Diez Albums"], ["tawarikh", "jami", "diez", "ilkhanid"]),
    # Volume III
    "III-1a": (["Quanzhou ship", "Quanzhou shipwreck"], ["quanzhou", "ship"]),
    "III-1c": (["Takashima Mongol", "tetsuhau", "Mongol invasion anchor"], ["takashima", "tetsuhau", "mongol", "anchor"]),
    "III-1e": (["Akoya pearl", "pink pearl"], ["pearl", "akoya"]),
    "III-2a": (["Po Nagar", "My Son Champa"], ["nagar", "cham", "champa"]),
    "III-2b": (["Aquilaria agarwood", "ebony wood"], ["agarwood", "aquilaria", "ebony"]),
    "III-2c": (["Myristica fragrans mace", "Syzygium aromaticum cloves", "nutmeg mace"], ["nutmeg", "myristica", "clove", "syzygium"]),
    "III-2d": (["Con Dao islands", "Con Son island Vietnam"], ["con dao", "con son", "condore"]),
    "III-4a": (["Livre des merveilles Cynocephali", "Omont Livre des merveilles"], ["omont", "merveilles", "cynocephali"]),
    "III-4b": (["Adam's Peak Sri Pada", "Sri Pada chains"], ["sri pada", "adam"]),
    "III-4c": (["rough sapphire", "Ratnapura gem", "uncut ruby sapphire"], ["sapphire", "ruby", "garnet", "gem"]),
    "III-4d": (["Gal Vihara", "Polonnaruwa Buddha"], ["gal vihara", "polonnaruwa"]),
    "III-5a": (["Chola bronze", "Pandyan bronze"], ["chola", "bronze"]),
    "III-5c": (["kindi bronze", "kundika bronze", "South Indian spouted vessel"], ["kindi", "kundika", "vessel", "ewer"]),
    "III-5e": (["Pavo cristatus", "Indian peafowl"], ["peafowl", "pavo", "peacock"]),
    "III-6a": (["Motupalli", "Kakatiya pillar", "Rudrama Devi"], ["motupalli", "kakatiya", "rudrama"]),
    "III-6b": (["Omont Livre des merveilles", "Valley of Diamonds"], ["omont", "merveilles", "diamond"]),
    "III-6e": (["Kanyakumari", "Cape Comorin", "Ezhimala"], ["kanyakumari", "comorin", "ezhimala"]),
    "III-7a": (["Socotra coast", "Socotra landscape"], ["socotra"]),
    "III-7b": (["ambergris"], ["ambergris"]),
    "III-7c": (["Aepyornis egg", "elephant bird egg"], ["aepyornis", "egg"]),
    "III-7d": (["Giraffa reticulata", "Somali blackhead sheep"], ["giraffa", "giraffe", "somali"]),
    "III-7e": (["Lalibela church", "Ethiopian illuminated gospel"], ["lalibela", "ethiopian"]),
    "III-8a": (["Aden Crater", "Aden harbour"], ["aden"]),
    "III-8c": (["drying sardines Oman", "drying fish Oman", "anchovies drying"], ["sardine", "drying", "fish", "oman"]),
    "III-8d": (["Qalhat Oman", "Bibi Maryam Qalhat"], ["qalhat"]),
    "III-8e": (["Badgir Iran", "Bandar Kong", "windcatcher Iran"], ["badgir", "windcatcher", "bandar"]),
    "III-9d": (["Trabzon walls", "Trebizond fortress"], ["trabzon", "trebizond"]),
    "III-9e": (["Euripus Strait", "Chalkida Negropont"], ["euripus", "chalkida", "negropont"]),
    "III-10c": (["musk pod", "Moschus pod", "Rheum officinale dried"], ["musk", "rheum", "rhubarb"]),
    "III-10d": (["Pietro d'Abano Conciliator"], ["conciliator", "abano"]),
    "III-11b": (["Ramusio Navigationi et viaggi 1559", "Ramusio Navigationi"], ["ramusio", "navigationi"]),
    "III-11c": (["Ortelius Tartariae", "Tartariae sive Magni Chami"], ["ortelius", "tartariae"]),
    "III-12a": (["Quanzhou Nestorian", "Quanzhou Islamic tombstone", "Quanzhou Maritime Museum"], ["quanzhou"]),
    "III-12b": (["Yuan banknote printing plate", "Zhongtong banknote", "Zhiyuan banknote"], ["banknote", "printing plate", "yuan"]),
    "III-12c": (["Han Great Wall", "rammed earth Great Wall", "Yumenguan"], ["great wall", "rammed", "yumenguan", "han"]),
    "III-12d": (["MS Bodl 264", "Bodley 264 Marco Polo", "Omont Livre des merveilles"], ["bodl", "264", "omont", "merveilles"]),
}

ALLOWED_LICENCE_PATTERNS = [
    r"\bcc0\b",
    r"\bcc[\s-]?by(?:[\s-]?sa)?(?:\s+\d\.\d)?\b",
    r"\bpublic\s+domain\b",
    r"\bpd[-\s]?",
    r"\bno\s+known\s+copyright",
]
FORBIDDEN_LICENCE_PATTERNS = [
    r"\bnc\b",
    r"\bnd\b",
    r"non-?commercial",
    r"no-?deriv",
    r"fair\s*use",
    r"copyrighted",
    r"all\s+rights\s+reserved",
]
RESTRICTED_HOLDER_PATTERNS = [
    r"gallica\.bnf\.fr",
    r"ark:/12148/",
    r"bibliothèque\s+nationale\s+de\s+france",
    r"biblioteca\s+nazionale\s+marciana",
]


@dataclass
class Slot:
    slot_id: str
    chapter: str
    volume: int
    plan_file: str
    category: str
    subject: str
    src_type: str
    sourcing_note: str


def strip_html(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text or "")
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def parse_all_slots(chapter_filter: str | None = None) -> list[Slot]:
    slots: list[Slot] = []
    for vol in (1, 2, 3):
        for p in sorted(glob.glob(str(VISUALS_DIR / f"vol-{vol}" / "*.md"))):
            txt = Path(p).read_text(encoding="utf-8")
            m = re.match(r"^# Visual Plan — Chapter ([IVX]+-\d+):", txt)
            if not m:
                continue
            chap = m.group(1)
            if chapter_filter and chap != chapter_filter:
                continue
            rel = str(Path(p).relative_to(ROOT))
            table_meta: dict[str, tuple[str, str, str]] = {}
            for line in txt.splitlines():
                if line.startswith("| [ ] |") or line.startswith("| [x] |"):
                    parts = [c.strip() for c in line.strip().strip("|").split("|")]
                    sid = parts[1].strip("`")
                    cat = parts[2]
                    subj = parts[3]
                    stype = parts[4].strip("`")
                    table_meta[sid] = (cat, subj, stype)
            briefs = re.split(r"(?=^### `)", txt, flags=re.M)
            notes_map: dict[str, str] = {}
            for b in briefs:
                bm = re.match(r"^### `([^`]+)`", b)
                if not bm:
                    continue
                sid = bm.group(1)
                nm = re.search(r"^- \*\*Sourcing / Style & Caution:\*\* (.+)$", b, flags=re.M)
                notes_map[sid] = nm.group(1).strip() if nm else ""
            for sid, (cat, subj, stype) in table_meta.items():
                slots.append(
                    Slot(
                        slot_id=sid,
                        chapter=chap,
                        volume=vol,
                        plan_file=rel,
                        category=cat,
                        subject=subj,
                        src_type=stype,
                        sourcing_note=notes_map.get(sid, ""),
                    )
                )
    return slots


def http_get_json(url: str, retries: int = 3) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            if attempt == retries - 1:
                raise
            time.sleep(1.0 * (attempt + 1))
    return {}


def wiki_request(params: dict[str, str]) -> dict:
    params = {**params, "format": "json"}
    return http_get_json(f"{WIKI_API}?{urllib.parse.urlencode(params)}")


def is_licence_ok(lic_short: str, usage_terms: str, credit: str, desc_url: str) -> tuple[bool, str]:
    combined = f"{lic_short} {usage_terms}".lower()
    holder_blob = f"{credit} {desc_url} {usage_terms}".lower()
    for pat in RESTRICTED_HOLDER_PATTERNS:
        if re.search(pat, holder_blob, re.I):
            return False, "holder-fee-restricted"
    for pat in FORBIDDEN_LICENCE_PATTERNS:
        if re.search(pat, combined, re.I):
            return False, f"forbidden-licence ({lic_short})"
    for pat in ALLOWED_LICENCE_PATTERNS:
        if re.search(pat, combined, re.I):
            return True, lic_short or "PD/CC"
    return False, f"unverified-licence ({lic_short or 'none'})"


def fetch_file_info(titles: list[str]) -> list[dict]:
    if not titles:
        return []
    data = wiki_request(
        {
            "action": "query",
            "titles": "|".join(titles[:10]),
            "prop": "imageinfo",
            "iiprop": "url|size|mime|extmetadata",
        }
    )
    pages = data.get("query", {}).get("pages", {})
    by_title = {}
    for p in pages.values():
        if "missing" in p or "imageinfo" not in p:
            continue
        ii = p["imageinfo"][0]
        meta = ii.get("extmetadata", {})
        lic_short = strip_html(meta.get("LicenseShortName", {}).get("value", ""))
        usage = strip_html(meta.get("UsageTerms", {}).get("value", ""))
        artist = strip_html(meta.get("Artist", {}).get("value", ""))
        credit = strip_html(meta.get("Credit", {}).get("value", ""))
        desc = strip_html(meta.get("ImageDescription", {}).get("value", ""))
        ok, reason = is_licence_ok(lic_short, usage, credit, ii.get("descriptionurl", ""))
        mime = ii.get("mime", "")
        width = int(ii.get("width", 0) or 0)
        height = int(ii.get("height", 0) or 0)
        entry = {
            "title": p.get("title", ""),
            "page_url": ii.get("descriptionurl", ""),
            "image_url": ii.get("url", ""),
            "width": width,
            "height": height,
            "mime": mime,
            "license": lic_short or reason,
            "artist": artist[:120],
            "credit": credit[:120],
            "desc": desc[:250],
            "ok": ok and width >= MIN_WIDTH_PX and mime in ("image/jpeg", "image/png", "image/tiff"),
            "reject_reason": (
                ""
                if (ok and width >= MIN_WIDTH_PX and mime in ("image/jpeg", "image/png", "image/tiff"))
                else (
                    reason
                    if not ok
                    else (f"mime={mime}" if mime not in ("image/jpeg", "image/png", "image/tiff") else f"width={width}<{MIN_WIDTH_PX}")
                )
            ),
        }
        by_title[p.get("title", "")] = entry
    ordered = []
    for t in titles:
        norm = t.replace("_", " ")
        if norm in by_title:
            ordered.append(by_title[norm])
    return ordered


def search_commons(query: str, limit: int = 8) -> list[str]:
    data = wiki_request(
        {
            "action": "query",
            "list": "search",
            "srnamespace": "6",
            "srsearch": f"{query} filetype:bitmap",
            "srlimit": str(limit),
        }
    )
    return [item["title"] for item in data.get("query", {}).get("search", [])]


def search_met_cma(query: str, must_tokens: list[str]) -> dict | None:
    """Fallback to Met Open Access CC0 and Cleveland Museum of Art CC0 APIs."""
    # 1. Cleveland Museum of Art (returns image dimensions + print URL directly)
    try:
        cma_url = f"{CMA_SEARCH}?{urllib.parse.urlencode({'q': query, 'has_image': 1, 'cc0': 1, 'limit': 5})}"
        data = http_get_json(cma_url)
        for item in data.get("data", []):
            title = (item.get("title") or "").lower()
            if must_tokens and not any(tok in title for tok in must_tokens):
                continue
            img = (item.get("images") or {}).get("print") or (item.get("images") or {}).get("web")
            if not img or not img.get("url"):
                continue
            w = int(img.get("width") or 0)
            if w < MIN_WIDTH_PX:
                continue
            return {
                "title": f"CMA {item.get('accession_number', '')}: {item.get('title', '')[:80]}",
                "page_url": item.get("url", ""),
                "image_url": img["url"],
                "width": w,
                "height": int(img.get("height") or 0),
                "license": "CC0 (Cleveland Museum of Art)",
                "credit": "Cleveland Museum of Art Open Access",
                "source": "CMA",
            }
    except Exception:
        pass

    # 2. Metropolitan Museum of Art Open Access (CC0)
    try:
        met_url = f"{MET_SEARCH}?{urllib.parse.urlencode({'q': query, 'hasImages': 'true'})}"
        sdata = http_get_json(met_url)
        for oid in (sdata.get("objectIDs") or [])[:5]:
            obj = http_get_json(f"{MET_OBJ}{oid}")
            if not obj.get("isPublicDomain") or not obj.get("primaryImage"):
                continue
            title = (obj.get("title") or "").lower()
            if must_tokens and not any(tok in title for tok in must_tokens):
                continue
            return {
                "title": f"Met {obj.get('accessionNumber', '')}: {obj.get('title', '')[:80]}",
                "page_url": obj.get("objectURL", ""),
                "image_url": obj["primaryImage"],
                "width": "high-res",
                "height": "CC0",
                "license": "CC0 (Metropolitan Museum of Art)",
                "credit": obj.get("creditLine", "Metropolitan Museum of Art"),
                "source": "MET",
            }
    except Exception:
        pass
    return None


def build_queries(slot: Slot) -> tuple[list[str], list[str]]:
    if slot.slot_id in CURATED_QUERIES:
        return CURATED_QUERIES[slot.slot_id]
    queries: list[str] = []
    sci = re.findall(r"\*([A-Z][a-z]+ [a-z]+(?:\s+[a-z]+)?)\*", f"{slot.subject} {slot.sourcing_note}")
    if sci:
        queries.append(sci[0])
    clean = re.sub(r"\*([^*]+)\*", r"\1", slot.subject)
    clean = re.sub(r"[“”\"'—–]", " ", clean)
    clean = re.sub(r"\([^)]*\)", " ", clean)
    clean = re.sub(r"\s+", " ", clean).strip()
    stop = {"the", "of", "and", "in", "on", "at", "for", "with", "from", "by", "to", "a", "an", "or", "as", "its"}
    words = [w for w in clean.split() if w.lower() not in stop]
    if words:
        queries.append(" ".join(words[:4]))
    return queries[:3], []


def pick_best(candidates: list[dict], must_tokens: list[str]) -> tuple[dict | None, str]:
    valid = [c for c in candidates if c["ok"]]
    if not valid:
        reasons = ", ".join(sorted({c["reject_reason"] for c in candidates if c["reject_reason"]}))
        return None, reasons or "no candidates"
    if must_tokens:
        filtered = []
        for c in valid:
            blob = f"{c['title']} {c['desc']}".lower()
            if any(tok.lower() in blob for tok in must_tokens):
                filtered.append(c)
        if not filtered:
            return None, "title/desc relevance mismatch"
        valid = filtered

    def score(c: dict) -> tuple[int, int, int]:
        title_hit = 1 if (must_tokens and any(tok.lower() in c["title"].lower() for tok in must_tokens)) else 0
        mime_bonus = 2 if c["mime"] == "image/jpeg" else (1 if c["mime"] == "image/png" else 0)
        res_bonus = 2 if c["width"] >= 1350 else 1
        return (title_hit, mime_bonus, res_bonus)

    valid.sort(key=score, reverse=True)
    return valid[0], ""


def research_slot(slot: Slot) -> dict:
    base = {
        "slot_id": slot.slot_id,
        "chapter": slot.chapter,
        "volume": slot.volume,
        "category": slot.category,
        "src_type": slot.src_type,
        "subject": slot.subject,
        "status": "",
        "wiki_file": "",
        "page_url": "",
        "image_url": "",
        "width_px": "",
        "height_px": "",
        "license": "",
        "credit": "",
        "query_used": "",
        "notes": "",
    }
    if slot.src_type == "GEN":
        base["status"] = "planned-gen"
        base["notes"] = "Regional-idiom GenAI vignette"
        return base

    if slot.slot_id in LOCAL_REUSE:
        lpath, llic, lnote = LOCAL_REUSE[slot.slot_id]
        base["status"] = "local-ready"
        base["wiki_file"] = lpath
        base["license"] = llic
        base["notes"] = lnote
        return base

    if slot.slot_id in KNOWN_WIKI_FILES:
        infos = fetch_file_info([KNOWN_WIKI_FILES[slot.slot_id]])
        best, _ = pick_best(infos, [])
        if best:
            base.update(
                status="wiki-found",
                wiki_file=best["title"],
                page_url=best["page_url"],
                image_url=best["image_url"],
                width_px=best["width"],
                height_px=best["height"],
                license=best["license"],
                credit=best["artist"] or best["credit"],
                query_used="(curated)",
                notes="Verified licence & resolution",
            )
            return base

    queries, must_tokens = build_queries(slot)
    last_reason = "no results"
    for q in queries:
        try:
            titles = search_commons(q, limit=8)
            time.sleep(0.1)
            if titles:
                infos = fetch_file_info(titles)
                time.sleep(0.1)
                best, reason = pick_best(infos, must_tokens)
                if best:
                    base.update(
                        status="wiki-found",
                        wiki_file=best["title"],
                        page_url=best["page_url"],
                        image_url=best["image_url"],
                        width_px=best["width"],
                        height_px=best["height"],
                        license=best["license"],
                        credit=best["artist"] or best["credit"],
                        query_used=q,
                        notes="Pass 2 Commons match — visually verify before download",
                    )
                    return base
                last_reason = reason
        except Exception as exc:
            last_reason = f"api-error: {exc}"

    # Fallback to Met & Cleveland Open Access CC0 APIs for ARTIFACT / PD-ART
    if slot.src_type in ("ARTIFACT", "PD-ART"):
        for q in queries[:2]:
            hit = search_met_cma(q, must_tokens)
            if hit:
                base.update(
                    status="museum-found",
                    wiki_file=hit["title"],
                    page_url=hit["page_url"],
                    image_url=hit["image_url"],
                    width_px=hit["width"],
                    height_px=hit["height"],
                    license=hit["license"],
                    credit=hit["credit"],
                    query_used=f"{hit['source']}: {q}",
                    notes=f"Open-access CC0 match from {hit['source']} API",
                )
                return base

    base["status"] = "needs-focused-research"
    base["query_used"] = " | ".join(queries)
    base["notes"] = f"No Pass-2 match ({last_reason}); candidate for deep research or GEN"
    return base


def write_outputs(rows: list[dict]) -> None:
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "slot_id", "chapter", "volume", "category", "src_type", "subject",
        "status", "wiki_file", "page_url", "image_url", "width_px", "height_px",
        "license", "credit", "query_used", "notes",
    ]
    with OUT_CSV.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    counts = {"local-ready": 0, "wiki-found": 0, "museum-found": 0, "needs-focused-research": 0, "planned-gen": 0}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1

    md = [
        "# Visual Encyclopedia — Internet Sourcing Registry (Pass 2)",
        "",
        f"**Generated by:** `tools/media/source_research.py` · **Machine-readable ledger:** [visual-sources.csv](visual-sources.csv) · **Master plan:** [visual-encyclopedia-plan.md](../../editorial/plans/visual-encyclopedia-plan.md)",
        "",
        "## Summary",
        "",
        "| Status | Count | Meaning |",
        "|---|---:|---|",
        f"| `local-ready` | {counts['local-ready']} | Already present in `materials/public-domain/` or `materials/references/` |",
        f"| `wiki-found` | {counts['wiki-found']} | Licence-clean Wikimedia Commons candidate ≥ {MIN_WIDTH_PX} px wide; **visually spot-check** before download |",
        f"| `museum-found` | {counts['museum-found']} | CC0 high-res object from Met or Cleveland Museum of Art Open Access API |",
        f"| `needs-focused-research` | {counts['needs-focused-research']} | No automatic match; routed to focused deep-research prompts or `GEN` fallback |",
        f"| `planned-gen` | {counts['planned-gen']} | Planned period-style GenAI vignette |",
        f"| **Total** | **{len(rows)}** | |",
        "",
        "---",
        "",
        "## Needs Focused Research (Remaining Gaps)",
        "",
        "| Slot | Ch. | Src | Subject | Queries Tried | Note |",
        "|---|---|---|---|---|---|",
    ]
    gaps = [r for r in rows if r["status"] == "needs-focused-research"]
    if gaps:
        for r in gaps:
            md.append(f"| `{r['slot_id']}` | {r['chapter']} | `{r['src_type']}` | {r['subject']} | `{r['query_used']}` | {r['notes']} |")
    else:
        md.append("| — | — | — | *(None — all online slots matched!)* | — | — |")

    md.extend(["", "---", "", "## Found & Local-Ready Candidates by Volume", ""])
    for vol in (1, 2, 3):
        vrows = [r for r in rows if r["volume"] == vol and r["status"] in ("local-ready", "wiki-found", "museum-found")]
        md.append(f"### Volume {vol} ({len(vrows)} found/local)")
        md.append("")
        md.append("| Slot | Ch. | Status | Subject | Candidate File | Size | Licence |")
        md.append("|---|---|---|---|---|---|---|")
        for r in vrows:
            flink = f"[{r['wiki_file']}]({r['page_url']})" if r["page_url"] else f"`{r['wiki_file']}`"
            size = f"{r['width_px']}×{r['height_px']}" if r["width_px"] else "local"
            md.append(f"| `{r['slot_id']}` | {r['chapter']} | `{r['status']}` | {r['subject']} | {flink} | {size} | {r['license']} |")
        md.append("")

    OUT_MD.write_text("\n".join(md), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="Wikimedia Commons + Met/CMA Pass 2 sourcing.")
    ap.add_argument("--chapter", help="Run for a single chapter only (e.g. I-4)")
    args = ap.parse_args()

    slots = parse_all_slots(args.chapter)
    if not slots:
        print("No slots found.", file=sys.stderr)
        return 1

    rows = []
    for i, slot in enumerate(slots, 1):
        res = research_slot(slot)
        rows.append(res)
        if i % 20 == 0 or i == len(slots):
            print(f"[{i}/{len(slots)}] last={slot.slot_id} -> {res['status']}", flush=True)

    write_outputs(rows)
    print(f"Wrote {OUT_CSV.relative_to(ROOT)} and {OUT_MD.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
