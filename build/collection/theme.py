# -*- coding: utf-8 -*-
"""Theme commun — collection Abacus Mental Math (charte-graphique.md)."""
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def reg(name, fname):
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, fname)))

reg("Serif", "DejaVuSerif.ttf")
reg("Serif-Bold", "DejaVuSerif-Bold.ttf")
reg("Serif-Italic", "DejaVuSerif.ttf")  # no italic in DejaVu set we carry
reg("Sans", "DejaVuSans.ttf")
reg("Sans-Bold", "DejaVuSans-Bold.ttf")
reg("Mono", "DejaVuSansMono.ttf")
reg("Mono-Bold", "DejaVuSansMono-Bold.ttf")

INK      = HexColor("#22303A")
TEAL     = HexColor("#155E75")
PETROL   = HexColor("#123F3C")
SUN      = HexColor("#F2A104")
TERRA    = HexColor("#C8442C")
CORAL    = HexColor("#FF6B4A")
CREAM    = HexColor("#FBF7EF")
PARCH    = HexColor("#EDE6D6")
CREAM_L  = HexColor("#FFFDF6")
STONE    = HexColor("#8A8A7A")
FOREST   = HexColor("#2E8B57")
PAPER_LN = HexColor("#C9C0AC")

LEVEL_DOM = {1:"#FFD23F",2:"#FF9F1C",3:"#FF6B4A",4:"#E84A5F",5:"#C44569",6:"#9B5DE5",7:"#6A4C93",8:"#2A9D8F",9:"#1D6F73",10:"#123F3C"}

ACCENT_LIGHT = {1:"#FFF3BE",2:"#FFE8C7",3:"#FFD9CE",4:"#FBD3D7",5:"#F3CBD6",6:"#E6D4FB",7:"#DCD0EE",8:"#CBEDE7",9:"#C3DEDE",10:"#BFD8D6"}

A4 = (595.276, 841.890)  # A4 portrait in points
PAGE_W, PAGE_H = A4

def c(hexstr):
    return HexColor(hexstr)
