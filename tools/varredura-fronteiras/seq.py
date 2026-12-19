import json, numpy as np, sys
A=np.load("R_ours_840_1945.npy"); N=json.load(open("names_ours_840_1945.json"))["names"]
C=np.load("R_clio_840_2026.npy", mmap_mode='r'); NC=json.load(open("names_clio_840_2026.json"))["names"]
O=np.load("R_ohm_840_2026.npy", mmap_mode='r'); NO=json.load(open("names_ohm_840_2026.json"))["names"]
idx=np.load("land.npy"); W=720
pos={int(c):i for i,c in enumerate(idx)}
lon,lat=map(float,sys.argv[1].split(",")); y0,y1=map(int,sys.argv[2].split("-"))
c=pos[int((90-lat)//.5)*W+int((lon+180)//.5)]
nm=lambda NN,i,v: NN[i][v-1] if v else "-"
prev=None
for y in range(y0,y1+1):
  i=y-840; t=(nm(N,i,A[i,c]),nm(NC,i,C[i,c]),nm(NO,i,O[i,c]))
  if t!=prev: print(y,"|",t[0],"| clio:",t[1],"| ohm:",t[2]); prev=t
