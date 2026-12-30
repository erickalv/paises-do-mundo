"""python3 ajuste71.py bNN-hist2.json: os blocos 1025 e 1000 saíram de uma montagem só; os ajustes de texto são os de bloco1000/ajuste72.py."""
import runpy,pathlib
runpy.run_path(str(next(p for p in (pathlib.Path(__file__).parent/x for x in ("ajuste72.py","../b72/ajuste72.py","../bloco1000/ajuste72.py")) if p.exists())),run_name="__main__")
