"""Lê uma lista JSON grande um item de cada vez: a lista inteira em objetos do Python ocupa ~7 GB; assim, só o texto (~330 MB) e o item da vez."""
import json
def itens(arquivo):
    t=open(arquivo,encoding='utf-8').read(); d=json.JSONDecoder(); i=t.index('[')+1
    while True:
        while i<len(t) and t[i] in ' \n\r\t,': i+=1
        if i>=len(t) or t[i]==']': return
        o,i=d.raw_decode(t,i); yield o
