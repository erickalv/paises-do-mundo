"""bruto.pkl -> divisão com o nome do OHM em cada peça, para ver no mapa31.py"""
import pickle
B=pickle.load(open('bruto.pkl','rb')); N={r['id']:r['n'] for r in pickle.load(open('ohm.pkl','rb'))}
pickle.dump({'D':{y:{a:[[N.get(i,'— '+a),g,''] for i,g in f[o[y]].items()] for a,(o,f) in B.items()} for y in range(1800,1840)}},open('crud.pkl','wb'))
