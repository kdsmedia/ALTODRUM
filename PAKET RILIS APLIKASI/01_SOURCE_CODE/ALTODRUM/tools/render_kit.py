#!/usr/bin/env python3
"""Membuat gambar drum/simbal (tampak atas) tiap kit dan KitData.java."""
import math, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
RES='android-app/app/src/main/res/drawable-nodpi/'
N=448; C=N/2
# nama, ring, kulit, logam, pita simbal, gaya ring, dua kick
KITS=[("ACOUSTIC ROCK",'1b7f95','6b6250','d99a62','c8402f',0,False),
("HARD ROCK",'c0262c','1d1d20','d8b25a','3a3a3a',1,False),
("HEAVY METAL",'b9c0c8','0f1012','aab0b8','101010',2,False),
("JAZZ",'8a5a2b','d8ceb4','c9a14e','7a4a1e',3,False),
("POP",'e8559a','e9e6ee','e6c27a','d8438a',4,False),
("FUNK",'8b45d6','2b2038','e0a03c','6a2fb0',5,False),
("ELECTRONIC",'18e0ff','0a1622','5f7f99','18e0ff',6,False),
("LATIN",'f08a1d','8a4b24','c97f45','1f8a70',7,False),
("DANGDUT",'1fa84f','e4d9a8','e8c33c','157a3a',8,False),
("STUDIO CUSTOM",'2b56c9','3a3d44','c9ccd2','2b56c9',9,False)]
def rgb(h): return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
y,x=np.mgrid[0:N,0:N]-C+.5; R=np.hypot(x,y); A=np.arctan2(y,x)
rng=np.random.default_rng(7)
def paint(img,col,mask):
    m=np.clip(mask,0,1)[...,None]; return img*(1-m)+col*m
def band(a,b): return np.clip(R-a,0,1)*np.clip(b-R,0,1)
def disc(r): return np.clip(r-R,0,1)
def out(rgbimg,alpha,name):
    Image.fromarray(np.dstack([np.clip(rgbimg,0,255),np.clip(alpha,0,1)*255]).astype(np.uint8),'RGBA').save(RES+name+'.webp',quality=90)
def drum(k,ring,head,style,name=None,hoop=None):
    img=np.zeros((N,N,3))
    chrome=(170+75*np.cos(2*A+2.3)+25*np.cos(6*A))[...,None]*np.array([.97,.99,1.02])
    img=paint(img,chrome if hoop is None else rgb(hoop)*(chrome/200),disc(214))
    img=paint(img,rgb(ring)*.45,disc(202)); img=paint(img,(60+40*np.cos(2*A+2.3))[...,None]*np.ones(3),band(196,202))
    h=rgb(head)*(1.08-.22*(R/190)**2)[...,None]+rng.normal(0,5,(N,N))[...,None]
    img=paint(img,h,disc(192))
    T=2*math.pi
    m={0:band(132,170),1:band(160,174)+band(132,146),2:band(140,170)*(np.sin(A*24)>0),3:band(166,172)+band(150,156)+band(134,140),
       4:disc(12)*0+((np.hypot(R-152,((A*16/T)%1-.5)*152*T/16))<13),5:band(130,172)*(np.sin(A*8+R*.09)>0),
       6:band(150,162)+band(120,124),7:band(132,170)*((np.abs((A*14/T)%1-.5)*2)>(R-132)/38),
       8:band(150,172)+band(132,142)*(np.sin(A*40)>0),9:band(128,172)*(np.cos(A*2)>-.35)}[style]
    img=paint(img,rgb(ring),m)
    if style==6: img+=(np.exp(-((R-156)/14)**2)*.45)[...,None]*rgb(ring)
    for i in range(8):
        a=i*T/8+.39; d=np.hypot(x-208*math.cos(a),y-208*math.sin(a))
        img=paint(img,np.full(3,70.),np.clip(15-d,0,1)); img=paint(img,np.full(3,225.),np.clip(9-d,0,1))
    img+=(np.exp(-((x+70)**2+(y+90)**2)/9000)*28*disc(192))[...,None]
    out(img,np.maximum(disc(214),sum(np.clip(16-np.hypot(x-208*math.cos(i*T/8+.39),y-208*math.sin(i*T/8+.39)),0,1) for i in range(8))),name or f'kit{k}_drum')
def cymbal(k,metal,acc,name=None,strength=.8):
    r=R; groove=np.repeat(rng.normal(0,1,N),1)[np.clip(r.astype(int),0,N-1)]
    sheen=55*np.cos(2*(A+.9))**6*np.sign(1)+28*np.cos(2*(A-.3))
    img=rgb(metal)*(.88+.0*r)[...,None]+(sheen+groove*9)[...,None]
    img=paint(img,rgb(acc)*.75+img*.25,band(150,188)*strength)
    img=paint(img,img*.62,band(216,222)); img=paint(img,img*1.18+12,disc(52)); img=paint(img,img*.7,band(50,55))
    img=paint(img,np.full(3,60.),disc(17)); img=paint(img,np.full(3,215.),disc(11))
    out(img,disc(222),name or f'kit{k}_cym')
for k,(n,ring,head,metal,acc,st,tw) in enumerate(KITS):
    drum(k,ring,head,st); cymbal(k,metal,acc)
# kit utama: gaya mengikuti contoh dari pengguna
drum(0,'177a8c','5f5848',0)
drum(0,'d9d8d2','5f5848',0,'kit0_snare')
drum(0,'5f5848','5f5848',0,'kit0_kick','b9824a')
cymbal(0,'e0a070','d0402c')
cymbal(0,'d9bc4e','8a9a20','kit0_splash')
cymbal(0,'eeb04a','d98a10','kit0_ride')
cymbal(0,'c28a60','c28a60','kit0_hh',0)
def col(h): return '0xFF'+h.upper()
def arr(t,vals): return ', '.join(vals)
open('android-app/app/src/main/java/com/altomedia/altodrum/KitData.java','w').write(f'''package com.altomedia.altodrum;

/** Dibuat oleh tools/render_kit.py; jangan diubah manual. */
final class KitData {{
    static final String[] NAMES = {{{', '.join('"'+k[0]+'"' for k in KITS)}}};
    static final int[] DRUM = {{{', '.join(f'R.drawable.kit{i}_drum' for i in range(10))}}};
    static final int[] CYMBAL = {{{', '.join(f'R.drawable.kit{i}_cym' for i in range(10))}}};
    static final int[] RING = {{{', '.join(col(k[1]) for k in KITS)}}};
    static final boolean[] TWIN = {{{', '.join(str(k[6]).lower() for k in KITS)}}};
}}
''')
