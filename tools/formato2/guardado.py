"""Contas de geometria já feitas em montagens anteriores: geometria igual, resultado igual. A maior parte das formas de um bloco
é a mesma do bloco seguinte, e refazer tudo levava 20 minutos. Apagar guardado.db refaz tudo do zero, com o mesmo resultado."""
import sqlite3,hashlib,pickle,os
ARQ=os.environ.get('GUARDADO_DB') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'guardado.db')
def h(*x):
    m=hashlib.sha1()
    for i in x: m.update(i if isinstance(i,bytes) else str(i).encode()); m.update(b'|')
    return m.digest()
def _con():
    c=sqlite3.connect(ARQ,timeout=120); c.execute('create table if not exists t(k blob primary key,v blob) without rowid'); return c
def le(ks):
    """as contas guardadas entre as chaves pedidas"""
    ks=list(set(ks)); c=_con(); o={}
    for i in range(0,len(ks),500):
        b=ks[i:i+500]; o.update((bytes(k),pickle.loads(v)) for k,v in c.execute(f"select k,v from t where k in ({','.join('?'*len(b))})",b))
    c.close(); return o
def tem(ks):
    """quais das chaves já têm conta guardada"""
    ks=list(set(ks)); c=_con(); o=set()
    for i in range(0,len(ks),500):
        b=ks[i:i+500]; o.update(bytes(k) for k, in c.execute(f"select k from t where k in ({','.join('?'*len(b))})",b))
    c.close(); return o
def grava(d):
    if not d: return
    c=_con(); c.executemany('insert or replace into t values(?,?)',((k,pickle.dumps(v,5)) for k,v in d.items())); c.commit(); c.close()
