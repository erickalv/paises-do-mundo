#!/bin/bash
# salva os rascunhos (scripts e textos) das pastas dadas no branch wip/bloco1600s
set -e; W=/home/user/wt-wip; R=/home/user/paises-do-mundo; cd $R
[ -d $W ] || git worktree add -q -B wip/bloco1600s $W origin/main
cd $W; for b in "$@"; do mkdir -p wip/$b; (cd /home/user/$b; find . -maxdepth 1 -type f \( -name '*.py' -o -name '*.txt' -o -name '*.sh' -o -name '*.md' -o -name '*.mjs' \) -size -400k ! -name 'prova*' ! -name 'r2.txt' ! -name 'f*z.txt' ! -name 'fin.txt') | (cd /home/user/$b; xargs -I{} cp {} $W/wip/$b/); done
mkdir -p wip/comum; for f in relig.txt funda.txt estepe.py quadro.py segue.py remenda.py reforma.py reforma.txt textos.txt porta.py regera.sh brasil.py brvilas.txt acerta_cid.py ensaio.py nomesdoano.py salvawip.sh guardado.py vigia.sh espera.sh regentes.py compara.py formas_em.py pontos_em.py nomesdobro.py ducados.py norte.py formas_json.py semficha.py faixa_prim.sh soltos.py semficha.py faixa_prim.sh soltos.py anacro.py pubadd.py novas.py antes.py fundacao.py lintadm.py prepara.sh nasce.txt leitura.py leitura3.py zimbabue.json remendo.py docbloco.py pubdocs.sh tempos.py ler.py regentes0.py nasce.txt pontos_de.py pedacos.py funda_json.py lejson.py; do [ -f /home/user/$f ] && cp /home/user/$f wip/comum/; done; git add -A; git diff --cached --quiet && { echo nada; exit; }
git -c user.name="erickalv" -c user.email="erickalv@users.noreply.github.com" commit -qm "Rascunho: blocos de 840 a 1124 em andamento

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01YXyWoi6af5dCTPDTxJgL7S"
git -c push.negotiate=true push -q -f origin HEAD:wip/bloco1600s; git log --oneline -1; du -sh wip
