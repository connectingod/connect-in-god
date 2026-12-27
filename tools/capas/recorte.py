#!/usr/bin/env python3
"""Tira o fundo da foto da capa: python3 recorte.py foto.png recorte.png. MODELO aponta para isnet-general-use.onnx. Ver LEIA.md."""
import os,sys,cv2,numpy as np,onnxruntime as ort
from pymatting import estimate_foreground_ml
im=cv2.cvtColor(cv2.imread(sys.argv[1]),cv2.COLOR_BGR2RGB).astype(np.float32)/255;h,w=im.shape[:2]
x=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA)-.5
q=ort.SessionOptions();q.enable_cpu_mem_arena=False;q.enable_mem_pattern=False
s=ort.InferenceSession(os.environ.get('MODELO','isnet-general-use.onnx'),sess_options=q,providers=['CPUExecutionProvider'])
o=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0];o=(o-o.min())/(o.max()-o.min())
a=np.clip(cv2.resize(o,(w,h),interpolation=cv2.INTER_CUBIC),0,1)
k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n));L=im@np.array([.3,.59,.11],np.float32)
# parede: claridade média em volta, sem a pessoa e sem o logo do canto
bg=(cv2.dilate((a>.05).astype(np.uint8),k(41))==0).astype(np.float32);bg[:260,:260]=0
G=lambda v:cv2.GaussianBlur(v,(0,0),60);Lw=G(L*bg)/np.maximum(G(bg),1e-4)
# cabelo escuro contra parede clara: a transparência sai da claridade, e não do modelo, que deixa um halo claro
CAB=int(os.environ.get('CABELO','470'))   # até que altura da foto (px) vale a regra do cabelo: acima das orelhas
ah=np.clip(((Lw-cv2.GaussianBlur(L,(0,0),.7))/np.maximum(Lw,.05)-.22)/.5,0,1)
near=cv2.dilate((a>.5).astype(np.uint8),k(45)).astype(np.float32)
dark=cv2.dilate(cv2.erode(((L<.33)&(a>.5)).astype(np.uint8),k(5)),k(61)).astype(np.float32)
hz=cv2.GaussianBlur(near*dark*(np.mgrid[0:h,0:w][0]<CAB).astype(np.float32),(0,0),3)
core=cv2.GaussianBlur(cv2.erode((a>.9).astype(np.uint8),k(9)).astype(np.float32),(0,0),1.2)
soft=np.clip((cv2.GaussianBlur(cv2.erode(a,k(5)),(0,0),1.1)-.25)/.6,0,1)
A=np.maximum(core,hz*ah*near+(1-hz)*soft)
F=estimate_foreground_ml(im.astype(np.float64),A.astype(np.float64)).astype(np.float32)
m=(hz*(1-core))[...,None]*np.clip((F.mean(2,keepdims=True)-.10)/.12,0,1);F=F*(1-m)+np.array([.055,.06,.06],np.float32)*m
cv2.imwrite(sys.argv[2],(np.dstack([F[...,::-1],A]).clip(0,1)*255).astype(np.uint8))
