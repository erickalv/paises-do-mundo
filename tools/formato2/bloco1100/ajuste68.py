"""python3 ajuste68.py bNN-hist2.json: os blocos 1100, 1075 e 1050 saíram de uma montagem só; os ajustes de texto são os de bloco1050/ajuste70.py."""
import runpy,pathlib
runpy.run_path(str(next(p for p in (pathlib.Path(__file__).parent/x for x in ("ajuste70.py","../b70/ajuste70.py","../bloco1050/ajuste70.py")) if p.exists())),run_name="__main__")
