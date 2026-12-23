"""python3 lintnomes.py NN…: variáveis que nomesNN/africaNN/zonasNN usam e ninguém define (acha em 1 s o que só pararia a divisão depois de minutos)"""
import ast,builtins,sys,os
for b in sys.argv[1:]:
    P=f'/home/user/b{b}/'; d=set(dir(builtins))|{f'{q}{k}' for q in 'fdo' for k in range(31,60)}; u={}
    for f in (f'bloco{b}.py',f'nomes{b}.py',f'africa{b}.py',f'zonas{b}.py',f'monta{b}.py','roda.py','comp.py','zonas.py','mundo.py'):
        if not os.path.exists(P+f): print(b,'falta',f); continue
        for n in ast.walk(ast.parse(open(P+f).read())):
            if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store): d.add(n.id)
            elif isinstance(n,ast.FunctionDef): d.add(n.name)
            elif isinstance(n,ast.arg): d.add(n.arg)
            elif isinstance(n,(ast.Import,ast.ImportFrom)): d|={(a.asname or a.name).split('.')[0] for a in n.names}
            elif isinstance(n,ast.Name) and f[:5] in('nomes','afric','zonas'): u.setdefault(n.id,f)
    print(b,{n:f for n,f in u.items() if n not in d})
