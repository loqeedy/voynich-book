#!/usr/bin/env python3
"""Standalone Public-Domain Yale Beinecke MS 408 IIIF Scan Downloader (Version 1.0).

Downloads all 227 folio plates of Beinecke MS 408 from Yale University Library's
public-domain IIIF Image API v2 into `./scans/<folio>.jpg` (stripping EXIF metadata)
so `voynich_ms408_complete_bilingual_translation.tex` compiles out of the box.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import io
from pathlib import Path
import time
import urllib.request

from PIL import Image

YALE_IIIF_FOLIO_URLS = {
  "f1r": "https://collections.library.yale.edu/iiif/2/1006076/full/!1600,2200/0/default.jpg",
  "f1v": "https://collections.library.yale.edu/iiif/2/1006077/full/!1600,2200/0/default.jpg",
  "f2r": "https://collections.library.yale.edu/iiif/2/1006078/full/!1600,2200/0/default.jpg",
  "f2v": "https://collections.library.yale.edu/iiif/2/1006079/full/!1600,2200/0/default.jpg",
  "f3r": "https://collections.library.yale.edu/iiif/2/1006080/full/!1600,2200/0/default.jpg",
  "f3v": "https://collections.library.yale.edu/iiif/2/1006081/full/!1600,2200/0/default.jpg",
  "f4r": "https://collections.library.yale.edu/iiif/2/1006082/full/!1600,2200/0/default.jpg",
  "f4v": "https://collections.library.yale.edu/iiif/2/1006083/full/!1600,2200/0/default.jpg",
  "f5r": "https://collections.library.yale.edu/iiif/2/1006084/full/!1600,2200/0/default.jpg",
  "f5v": "https://collections.library.yale.edu/iiif/2/1006085/full/!1600,2200/0/default.jpg",
  "f6r": "https://collections.library.yale.edu/iiif/2/1006086/full/!1600,2200/0/default.jpg",
  "f6v": "https://collections.library.yale.edu/iiif/2/1006087/full/!1600,2200/0/default.jpg",
  "f7r": "https://collections.library.yale.edu/iiif/2/1006088/full/!1600,2200/0/default.jpg",
  "f7v": "https://collections.library.yale.edu/iiif/2/1006089/full/!1600,2200/0/default.jpg",
  "f8r": "https://collections.library.yale.edu/iiif/2/1006090/full/!1600,2200/0/default.jpg",
  "f8v": "https://collections.library.yale.edu/iiif/2/1006091/full/!1600,2200/0/default.jpg",
  "f9r": "https://collections.library.yale.edu/iiif/2/1006092/full/!1600,2200/0/default.jpg",
  "f9v": "https://collections.library.yale.edu/iiif/2/1006093/full/!1600,2200/0/default.jpg",
  "f10r": "https://collections.library.yale.edu/iiif/2/1006094/full/!1600,2200/0/default.jpg",
  "f10v": "https://collections.library.yale.edu/iiif/2/1006095/full/!1600,2200/0/default.jpg",
  "f11r": "https://collections.library.yale.edu/iiif/2/1006096/full/!1600,2200/0/default.jpg",
  "f11v": "https://collections.library.yale.edu/iiif/2/1006097/full/!1600,2200/0/default.jpg",
  "f13r": "https://collections.library.yale.edu/iiif/2/1006098/full/!1600,2200/0/default.jpg",
  "f13v": "https://collections.library.yale.edu/iiif/2/1006099/full/!1600,2200/0/default.jpg",
  "f14r": "https://collections.library.yale.edu/iiif/2/1006100/full/!1600,2200/0/default.jpg",
  "f14v": "https://collections.library.yale.edu/iiif/2/1006101/full/!1600,2200/0/default.jpg",
  "f15r": "https://collections.library.yale.edu/iiif/2/1006102/full/!1600,2200/0/default.jpg",
  "f15v": "https://collections.library.yale.edu/iiif/2/1006103/full/!1600,2200/0/default.jpg",
  "f16r": "https://collections.library.yale.edu/iiif/2/1006104/full/!1600,2200/0/default.jpg",
  "f16v": "https://collections.library.yale.edu/iiif/2/1006105/full/!1600,2200/0/default.jpg",
  "f17r": "https://collections.library.yale.edu/iiif/2/1006106/full/!1600,2200/0/default.jpg",
  "f17v": "https://collections.library.yale.edu/iiif/2/1006107/full/!1600,2200/0/default.jpg",
  "f18r": "https://collections.library.yale.edu/iiif/2/1006108/full/!1600,2200/0/default.jpg",
  "f18v": "https://collections.library.yale.edu/iiif/2/1006109/full/!1600,2200/0/default.jpg",
  "f19r": "https://collections.library.yale.edu/iiif/2/1006110/full/!1600,2200/0/default.jpg",
  "f19v": "https://collections.library.yale.edu/iiif/2/1006111/full/!1600,2200/0/default.jpg",
  "f20r": "https://collections.library.yale.edu/iiif/2/1006112/full/!1600,2200/0/default.jpg",
  "f20v": "https://collections.library.yale.edu/iiif/2/1006113/full/!1600,2200/0/default.jpg",
  "f21r": "https://collections.library.yale.edu/iiif/2/1006114/full/!1600,2200/0/default.jpg",
  "f21v": "https://collections.library.yale.edu/iiif/2/1006115/full/!1600,2200/0/default.jpg",
  "f22r": "https://collections.library.yale.edu/iiif/2/1006116/full/!1600,2200/0/default.jpg",
  "f22v": "https://collections.library.yale.edu/iiif/2/1006117/full/!1600,2200/0/default.jpg",
  "f23r": "https://collections.library.yale.edu/iiif/2/1006118/full/!1600,2200/0/default.jpg",
  "f23v": "https://collections.library.yale.edu/iiif/2/1006119/full/!1600,2200/0/default.jpg",
  "f24r": "https://collections.library.yale.edu/iiif/2/1006120/full/!1600,2200/0/default.jpg",
  "f24v": "https://collections.library.yale.edu/iiif/2/1006121/full/!1600,2200/0/default.jpg",
  "f25r": "https://collections.library.yale.edu/iiif/2/1006122/full/!1600,2200/0/default.jpg",
  "f25v": "https://collections.library.yale.edu/iiif/2/1006123/full/!1600,2200/0/default.jpg",
  "f26r": "https://collections.library.yale.edu/iiif/2/1006124/full/!1600,2200/0/default.jpg",
  "f26v": "https://collections.library.yale.edu/iiif/2/1006125/full/!1600,2200/0/default.jpg",
  "f27r": "https://collections.library.yale.edu/iiif/2/1006126/full/!1600,2200/0/default.jpg",
  "f27v": "https://collections.library.yale.edu/iiif/2/1006127/full/!1600,2200/0/default.jpg",
  "f28r": "https://collections.library.yale.edu/iiif/2/1006128/full/!1600,2200/0/default.jpg",
  "f28v": "https://collections.library.yale.edu/iiif/2/1006129/full/!1600,2200/0/default.jpg",
  "f29r": "https://collections.library.yale.edu/iiif/2/1006130/full/!1600,2200/0/default.jpg",
  "f29v": "https://collections.library.yale.edu/iiif/2/1006131/full/!1600,2200/0/default.jpg",
  "f30r": "https://collections.library.yale.edu/iiif/2/1006132/full/!1600,2200/0/default.jpg",
  "f30v": "https://collections.library.yale.edu/iiif/2/1006133/full/!1600,2200/0/default.jpg",
  "f31r": "https://collections.library.yale.edu/iiif/2/1006134/full/!1600,2200/0/default.jpg",
  "f31v": "https://collections.library.yale.edu/iiif/2/1006135/full/!1600,2200/0/default.jpg",
  "f32r": "https://collections.library.yale.edu/iiif/2/1006136/full/!1600,2200/0/default.jpg",
  "f32v": "https://collections.library.yale.edu/iiif/2/1006137/full/!1600,2200/0/default.jpg",
  "f33r": "https://collections.library.yale.edu/iiif/2/1006138/full/!1600,2200/0/default.jpg",
  "f33v": "https://collections.library.yale.edu/iiif/2/1006139/full/!1600,2200/0/default.jpg",
  "f34r": "https://collections.library.yale.edu/iiif/2/1006140/full/!1600,2200/0/default.jpg",
  "f34v": "https://collections.library.yale.edu/iiif/2/1006141/full/!1600,2200/0/default.jpg",
  "f35r": "https://collections.library.yale.edu/iiif/2/1006142/full/!1600,2200/0/default.jpg",
  "f35v": "https://collections.library.yale.edu/iiif/2/1006143/full/!1600,2200/0/default.jpg",
  "f36r": "https://collections.library.yale.edu/iiif/2/1006144/full/!1600,2200/0/default.jpg",
  "f36v": "https://collections.library.yale.edu/iiif/2/1006145/full/!1600,2200/0/default.jpg",
  "f37r": "https://collections.library.yale.edu/iiif/2/1006146/full/!1600,2200/0/default.jpg",
  "f37v": "https://collections.library.yale.edu/iiif/2/1006147/full/!1600,2200/0/default.jpg",
  "f38r": "https://collections.library.yale.edu/iiif/2/1006148/full/!1600,2200/0/default.jpg",
  "f38v": "https://collections.library.yale.edu/iiif/2/1006149/full/!1600,2200/0/default.jpg",
  "f39r": "https://collections.library.yale.edu/iiif/2/1006150/full/!1600,2200/0/default.jpg",
  "f39v": "https://collections.library.yale.edu/iiif/2/1006151/full/!1600,2200/0/default.jpg",
  "f40r": "https://collections.library.yale.edu/iiif/2/1006152/full/!1600,2200/0/default.jpg",
  "f40v": "https://collections.library.yale.edu/iiif/2/1006153/full/!1600,2200/0/default.jpg",
  "f41r": "https://collections.library.yale.edu/iiif/2/1006154/full/!1600,2200/0/default.jpg",
  "f41v": "https://collections.library.yale.edu/iiif/2/1006155/full/!1600,2200/0/default.jpg",
  "f42r": "https://collections.library.yale.edu/iiif/2/1006156/full/!1600,2200/0/default.jpg",
  "f42v": "https://collections.library.yale.edu/iiif/2/1006157/full/!1600,2200/0/default.jpg",
  "f43r": "https://collections.library.yale.edu/iiif/2/1006158/full/!1600,2200/0/default.jpg",
  "f43v": "https://collections.library.yale.edu/iiif/2/1006159/full/!1600,2200/0/default.jpg",
  "f44r": "https://collections.library.yale.edu/iiif/2/1006160/full/!1600,2200/0/default.jpg",
  "f44v": "https://collections.library.yale.edu/iiif/2/1006161/full/!1600,2200/0/default.jpg",
  "f45r": "https://collections.library.yale.edu/iiif/2/1006162/full/!1600,2200/0/default.jpg",
  "f45v": "https://collections.library.yale.edu/iiif/2/1006163/full/!1600,2200/0/default.jpg",
  "f46r": "https://collections.library.yale.edu/iiif/2/1006164/full/!1600,2200/0/default.jpg",
  "f46v": "https://collections.library.yale.edu/iiif/2/1006165/full/!1600,2200/0/default.jpg",
  "f47r": "https://collections.library.yale.edu/iiif/2/1006166/full/!1600,2200/0/default.jpg",
  "f47v": "https://collections.library.yale.edu/iiif/2/1006167/full/!1600,2200/0/default.jpg",
  "f48r": "https://collections.library.yale.edu/iiif/2/1006168/full/!1600,2200/0/default.jpg",
  "f48v": "https://collections.library.yale.edu/iiif/2/1006169/full/!1600,2200/0/default.jpg",
  "f49r": "https://collections.library.yale.edu/iiif/2/1006170/full/!1600,2200/0/default.jpg",
  "f49v": "https://collections.library.yale.edu/iiif/2/1006171/full/!1600,2200/0/default.jpg",
  "f50r": "https://collections.library.yale.edu/iiif/2/1006172/full/!1600,2200/0/default.jpg",
  "f50v": "https://collections.library.yale.edu/iiif/2/1006173/full/!1600,2200/0/default.jpg",
  "f51r": "https://collections.library.yale.edu/iiif/2/1006174/full/!1600,2200/0/default.jpg",
  "f51v": "https://collections.library.yale.edu/iiif/2/1006175/full/!1600,2200/0/default.jpg",
  "f52r": "https://collections.library.yale.edu/iiif/2/1006176/full/!1600,2200/0/default.jpg",
  "f52v": "https://collections.library.yale.edu/iiif/2/1006177/full/!1600,2200/0/default.jpg",
  "f53r": "https://collections.library.yale.edu/iiif/2/1006178/full/!1600,2200/0/default.jpg",
  "f53v": "https://collections.library.yale.edu/iiif/2/1006179/full/!1600,2200/0/default.jpg",
  "f54r": "https://collections.library.yale.edu/iiif/2/1006180/full/!1600,2200/0/default.jpg",
  "f54v": "https://collections.library.yale.edu/iiif/2/1006181/full/!1600,2200/0/default.jpg",
  "f55r": "https://collections.library.yale.edu/iiif/2/1006182/full/!1600,2200/0/default.jpg",
  "f55v": "https://collections.library.yale.edu/iiif/2/1006183/full/!1600,2200/0/default.jpg",
  "f56r": "https://collections.library.yale.edu/iiif/2/1006184/full/!1600,2200/0/default.jpg",
  "f56v": "https://collections.library.yale.edu/iiif/2/1006185/full/!1600,2200/0/default.jpg",
  "f57r": "https://collections.library.yale.edu/iiif/2/1006186/full/!1600,2200/0/default.jpg",
  "f57v": "https://collections.library.yale.edu/iiif/2/1006187/full/!1600,2200/0/default.jpg",
  "f58r": "https://collections.library.yale.edu/iiif/2/1006188/full/!1600,2200/0/default.jpg",
  "f58v": "https://collections.library.yale.edu/iiif/2/1006189/full/!1600,2200/0/default.jpg",
  "f65r": "https://collections.library.yale.edu/iiif/2/1006190/full/!1600,2200/0/default.jpg",
  "f65v": "https://collections.library.yale.edu/iiif/2/1006191/full/!1600,2200/0/default.jpg",
  "f66r": "https://collections.library.yale.edu/iiif/2/1006192/full/!1600,2200/0/default.jpg",
  "f66v": "https://collections.library.yale.edu/iiif/2/1006193/full/!1600,2200/0/default.jpg",
  "f67r1": "https://collections.library.yale.edu/iiif/2/1006194/pct:0,0,52,100/!1600,2200/0/default.jpg",
  "f67r2": "https://collections.library.yale.edu/iiif/2/1006194/pct:48,0,52,100/!1600,2200/0/default.jpg",
  "f67v2": "https://collections.library.yale.edu/iiif/2/1006195/pct:0,0,52,100/!1600,2200/0/default.jpg",
  "f67v1": "https://collections.library.yale.edu/iiif/2/1006195/pct:48,0,52,100/!1600,2200/0/default.jpg",
  "f68r1": "https://collections.library.yale.edu/iiif/2/1006196/pct:0,0,35,100/!1600,2200/0/default.jpg",
  "f68r2": "https://collections.library.yale.edu/iiif/2/1006196/pct:32,0,36,100/!1600,2200/0/default.jpg",
  "f68r3": "https://collections.library.yale.edu/iiif/2/1006196/pct:65,0,34,100/!1600,2200/0/default.jpg",
  "f68v3": "https://collections.library.yale.edu/iiif/2/1006197/pct:0,0,35,100/!1600,2200/0/default.jpg",
  "f68v2": "https://collections.library.yale.edu/iiif/2/1006197/pct:32,0,36,100/!1600,2200/0/default.jpg",
  "f68v1": "https://collections.library.yale.edu/iiif/2/1006197/pct:65,0,34,100/!1600,2200/0/default.jpg",
  "f69r": "https://collections.library.yale.edu/iiif/2/1006198/full/!1600,2200/0/default.jpg",
  "f69v": "https://collections.library.yale.edu/iiif/2/1006199/pct:0,0,35,100/!1600,2200/0/default.jpg",
  "f70r1": "https://collections.library.yale.edu/iiif/2/1006199/pct:32,0,36,100/!1600,2200/0/default.jpg",
  "f70r2": "https://collections.library.yale.edu/iiif/2/1006199/pct:65,0,34,100/!1600,2200/0/default.jpg",
  "f70v2": "https://collections.library.yale.edu/iiif/2/1006200/full/!1600,2200/0/default.jpg",
  "f70v1": "https://collections.library.yale.edu/iiif/2/1006201/full/!1600,2200/0/default.jpg",
  "f71r": "https://collections.library.yale.edu/iiif/2/1006202/full/!1600,2200/0/default.jpg",
  "f71v": "https://collections.library.yale.edu/iiif/2/1006203/pct:0,0,26,100/!1600,2200/0/default.jpg",
  "f72r1": "https://collections.library.yale.edu/iiif/2/1006203/pct:24,0,27,100/!1600,2200/0/default.jpg",
  "f72r2": "https://collections.library.yale.edu/iiif/2/1006203/pct:49,0,27,100/!1600,2200/0/default.jpg",
  "f72r3": "https://collections.library.yale.edu/iiif/2/1006203/pct:74,0,26,100/!1600,2200/0/default.jpg",
  "f72v3": "https://collections.library.yale.edu/iiif/2/1006204/pct:0,0,52,100/!1600,2200/0/default.jpg",
  "f72v2": "https://collections.library.yale.edu/iiif/2/1006204/pct:48,0,52,100/!1600,2200/0/default.jpg",
  "f72v1": "https://collections.library.yale.edu/iiif/2/1006205/full/!1600,2200/0/default.jpg",
  "f73r": "https://collections.library.yale.edu/iiif/2/1006206/full/!1600,2200/0/default.jpg",
  "f73v": "https://collections.library.yale.edu/iiif/2/1006207/full/!1600,2200/0/default.jpg",
  "f75r": "https://collections.library.yale.edu/iiif/2/1006208/full/!1600,2200/0/default.jpg",
  "f75v": "https://collections.library.yale.edu/iiif/2/1006209/full/!1600,2200/0/default.jpg",
  "f76r": "https://collections.library.yale.edu/iiif/2/1006210/full/!1600,2200/0/default.jpg",
  "f76v": "https://collections.library.yale.edu/iiif/2/1006211/full/!1600,2200/0/default.jpg",
  "f77r": "https://collections.library.yale.edu/iiif/2/1006212/full/!1600,2200/0/default.jpg",
  "f77v": "https://collections.library.yale.edu/iiif/2/1006213/full/!1600,2200/0/default.jpg",
  "f78r": "https://collections.library.yale.edu/iiif/2/1006214/full/!1600,2200/0/default.jpg",
  "f78v": "https://collections.library.yale.edu/iiif/2/1006215/full/!1600,2200/0/default.jpg",
  "f79r": "https://collections.library.yale.edu/iiif/2/1006216/full/!1600,2200/0/default.jpg",
  "f79v": "https://collections.library.yale.edu/iiif/2/1006217/full/!1600,2200/0/default.jpg",
  "f80r": "https://collections.library.yale.edu/iiif/2/1006218/full/!1600,2200/0/default.jpg",
  "f80v": "https://collections.library.yale.edu/iiif/2/1006219/full/!1600,2200/0/default.jpg",
  "f81r": "https://collections.library.yale.edu/iiif/2/1006220/full/!1600,2200/0/default.jpg",
  "f81v": "https://collections.library.yale.edu/iiif/2/1006221/full/!1600,2200/0/default.jpg",
  "f82r": "https://collections.library.yale.edu/iiif/2/1006222/full/!1600,2200/0/default.jpg",
  "f82v": "https://collections.library.yale.edu/iiif/2/1006223/full/!1600,2200/0/default.jpg",
  "f83r": "https://collections.library.yale.edu/iiif/2/1006224/full/!1600,2200/0/default.jpg",
  "f83v": "https://collections.library.yale.edu/iiif/2/1006225/full/!1600,2200/0/default.jpg",
  "f84r": "https://collections.library.yale.edu/iiif/2/1006226/full/!1600,2200/0/default.jpg",
  "f84v": "https://collections.library.yale.edu/iiif/2/1006227/full/!1600,2200/0/default.jpg",
  "f85r1": "https://collections.library.yale.edu/iiif/2/1006228/full/!1600,2200/0/default.jpg",
  "f85r2": "https://collections.library.yale.edu/iiif/2/1006229/pct:0,0,35,100/!1600,2200/0/default.jpg",
  "fRos": "https://collections.library.yale.edu/iiif/2/1006231/full/!2200,2200/0/default.jpg",
  "f86v4": "https://collections.library.yale.edu/iiif/2/1006229/pct:32,0,36,100/!1600,2200/0/default.jpg",
  "f86v6": "https://collections.library.yale.edu/iiif/2/1006230/pct:0,0,52,100/!1600,2200/0/default.jpg",
  "f86v5": "https://collections.library.yale.edu/iiif/2/1006230/pct:48,0,52,100/!1600,2200/0/default.jpg",
  "f86v3": "https://collections.library.yale.edu/iiif/2/1006229/pct:65,0,34,100/!1600,2200/0/default.jpg",
  "f87r": "https://collections.library.yale.edu/iiif/2/1006232/full/!1600,2200/0/default.jpg",
  "f87v": "https://collections.library.yale.edu/iiif/2/1043429/full/!1600,2200/0/default.jpg",
  "f88r": "https://collections.library.yale.edu/iiif/2/1037112/full/!1600,2200/0/default.jpg",
  "f88v": "https://collections.library.yale.edu/iiif/2/1006233/pct:0,0,35,100/!1600,2200/0/default.jpg",
  "f89r1": "https://collections.library.yale.edu/iiif/2/1006233/pct:32,0,36,100/!1600,2200/0/default.jpg",
  "f89r2": "https://collections.library.yale.edu/iiif/2/1006233/pct:65,0,34,100/!1600,2200/0/default.jpg",
  "f89v2": "https://collections.library.yale.edu/iiif/2/1006234/full/!1600,2200/0/default.jpg",
  "f89v1": "https://collections.library.yale.edu/iiif/2/1006235/pct:0,0,36,100/!1600,2200/0/default.jpg",
  "f90r1": "https://collections.library.yale.edu/iiif/2/1006236/full/!1600,2200/0/default.jpg",
  "f90r2": "https://collections.library.yale.edu/iiif/2/1006235/pct:64,0,35,100/!1600,2200/0/default.jpg",
  "f90v2": "https://collections.library.yale.edu/iiif/2/1006237/full/!1600,2200/0/default.jpg",
  "f90v1": "https://collections.library.yale.edu/iiif/2/1006237/full/!1600,2200/0/default.jpg",
  "f93r": "https://collections.library.yale.edu/iiif/2/1006238/full/!1600,2200/0/default.jpg",
  "f93v": "https://collections.library.yale.edu/iiif/2/1006239/full/!1600,2200/0/default.jpg",
  "f94r": "https://collections.library.yale.edu/iiif/2/1006240/full/!1600,2200/0/default.jpg",
  "f94v": "https://collections.library.yale.edu/iiif/2/1006241/pct:0,0,35,100/!1600,2200/0/default.jpg",
  "f95r1": "https://collections.library.yale.edu/iiif/2/1006241/pct:32,0,36,100/!1600,2200/0/default.jpg",
  "f95r2": "https://collections.library.yale.edu/iiif/2/1006241/pct:65,0,34,100/!1600,2200/0/default.jpg",
  "f95v2": "https://collections.library.yale.edu/iiif/2/1006242/full/!1600,2200/0/default.jpg",
  "f95v1": "https://collections.library.yale.edu/iiif/2/1006243/full/!1600,2200/0/default.jpg",
  "f96r": "https://collections.library.yale.edu/iiif/2/1006244/full/!1600,2200/0/default.jpg",
  "f96v": "https://collections.library.yale.edu/iiif/2/1006245/full/!1600,2200/0/default.jpg",
  "f99r": "https://collections.library.yale.edu/iiif/2/1006246/full/!1600,2200/0/default.jpg",
  "f99v": "https://collections.library.yale.edu/iiif/2/1006247/full/!1600,2200/0/default.jpg",
  "f100r": "https://collections.library.yale.edu/iiif/2/1006248/full/!1600,2200/0/default.jpg",
  "f100v": "https://collections.library.yale.edu/iiif/2/1006249/pct:0,0,36,100/!1600,2200/0/default.jpg",
  "f101r": "https://collections.library.yale.edu/iiif/2/1006249/pct:33,0,66,100/!1600,2200/0/default.jpg",
  "f101v": "https://collections.library.yale.edu/iiif/2/1006250/full/!1600,2200/0/default.jpg",
  "f102r1": "https://collections.library.yale.edu/iiif/2/1006251/pct:32,0,36,100/!1600,2200/0/default.jpg",
  "f102r2": "https://collections.library.yale.edu/iiif/2/1006251/pct:65,0,34,100/!1600,2200/0/default.jpg",
  "f102v2": "https://collections.library.yale.edu/iiif/2/1006252/full/!1600,2200/0/default.jpg",
  "f102v1": "https://collections.library.yale.edu/iiif/2/1006253/full/!1600,2200/0/default.jpg",
  "f103r": "https://collections.library.yale.edu/iiif/2/1006254/full/!1600,2200/0/default.jpg",
  "f103v": "https://collections.library.yale.edu/iiif/2/1006255/full/!1600,2200/0/default.jpg",
  "f104r": "https://collections.library.yale.edu/iiif/2/1006256/full/!1600,2200/0/default.jpg",
  "f104v": "https://collections.library.yale.edu/iiif/2/1006257/full/!1600,2200/0/default.jpg",
  "f105r": "https://collections.library.yale.edu/iiif/2/1006258/full/!1600,2200/0/default.jpg",
  "f105v": "https://collections.library.yale.edu/iiif/2/1006259/full/!1600,2200/0/default.jpg",
  "f106r": "https://collections.library.yale.edu/iiif/2/1006260/full/!1600,2200/0/default.jpg",
  "f106v": "https://collections.library.yale.edu/iiif/2/1006261/full/!1600,2200/0/default.jpg",
  "f107r": "https://collections.library.yale.edu/iiif/2/1006262/full/!1600,2200/0/default.jpg",
  "f107v": "https://collections.library.yale.edu/iiif/2/1006263/full/!1600,2200/0/default.jpg",
  "f108r": "https://collections.library.yale.edu/iiif/2/1006264/full/!1600,2200/0/default.jpg",
  "f108v": "https://collections.library.yale.edu/iiif/2/1006265/full/!1600,2200/0/default.jpg",
  "f111r": "https://collections.library.yale.edu/iiif/2/1006266/full/!1600,2200/0/default.jpg",
  "f111v": "https://collections.library.yale.edu/iiif/2/1006267/full/!1600,2200/0/default.jpg",
  "f112r": "https://collections.library.yale.edu/iiif/2/1006268/full/!1600,2200/0/default.jpg",
  "f112v": "https://collections.library.yale.edu/iiif/2/1006269/full/!1600,2200/0/default.jpg",
  "f113r": "https://collections.library.yale.edu/iiif/2/1006270/full/!1600,2200/0/default.jpg",
  "f113v": "https://collections.library.yale.edu/iiif/2/1006271/full/!1600,2200/0/default.jpg",
  "f114r": "https://collections.library.yale.edu/iiif/2/1006272/full/!1600,2200/0/default.jpg",
  "f114v": "https://collections.library.yale.edu/iiif/2/1006273/full/!1600,2200/0/default.jpg",
  "f115r": "https://collections.library.yale.edu/iiif/2/1006274/full/!1600,2200/0/default.jpg",
  "f115v": "https://collections.library.yale.edu/iiif/2/1006275/full/!1600,2200/0/default.jpg",
  "f116r": "https://collections.library.yale.edu/iiif/2/1006276/full/!1600,2200/0/default.jpg",
  "f116v": "https://collections.library.yale.edu/iiif/2/1006277/full/!1600,2200/0/default.jpg"
}


def fetch_one(fid: str, url: str, out_dir: Path, web_mode: bool = False) -> tuple[str, bool, str]:
    dst = out_dir / f"{fid}.jpg"
    if dst.exists() and dst.stat().st_size > 8000:
        return fid, True, "cached"
    use_url = url.replace('!1600,2200', '!1100,1500') if web_mode else url
    err = ""
    for attempt in range(4):
        try:
            req = urllib.request.Request(use_url, headers={"User-Agent": "Mozilla/5.0 (Academic Facsimile)"})
            with urllib.request.urlopen(req, timeout=40.0) as resp:
                raw = resp.read()
            with Image.open(io.BytesIO(raw)) as im:
                rgb = im.convert("RGB")
                clean = Image.frombytes("RGB", rgb.size, rgb.tobytes())
                tmp = dst.with_suffix(".part.jpg")
                q = 78 if web_mode else 90
                clean.save(tmp, format="JPEG", quality=q, optimize=True, progressive=True)
                tmp.replace(dst)
            return fid, True, "ok"
        except Exception as exc:
            err = str(exc)
            time.sleep(1.2 * (attempt + 1))
    return fid, False, err


def main() -> None:
    ap = argparse.ArgumentParser(description='Download public-domain Beinecke MS 408 scans into ./scans/')
    ap.add_argument('--out', type=str, default='scans', help='Output directory (default: ./scans)')
    ap.add_argument('--workers', type=int, default=6, help='Parallel download threads')
    ap.add_argument('--web', action='store_true', help='Download compact 1200px plates for smaller PDF size')
    args = ap.parse_args()
    out_d = Path(args.out)
    out_d.mkdir(parents=True, exist_ok=True)
    items = list(YALE_IIIF_FOLIO_URLS.items())
    done = 0
    failed = []
    with ThreadPoolExecutor(max_workers=max(1, min(8, args.workers))) as pool:
        futs = [pool.submit(fetch_one, fid, u, out_d, args.web) for fid, u in items]
        for fut in as_completed(futs):
            fid, ok, msg = fut.result()
            done += 1
            if not ok:
                failed.append((fid, msg))
            if done % 25 == 0 or done == len(items):
                print(f'  [{done}/{len(items)}] {fid}: {msg}', flush=True)
    if failed:
        raise SystemExit(f'Failed folios: {failed[:5]}')
    print(f'Ready: {len(items)} plates in {out_d}/')


if __name__ == '__main__':
    main()
