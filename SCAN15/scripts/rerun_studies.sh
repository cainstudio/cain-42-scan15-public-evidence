#!/bin/bash
# Full published commands, unmodified frozen code, idle CPU priority. New output folders only.
PY=WORK/venv_studies/bin/python; R=WORK/run/studies; O=WORK/evidence/scientific-reproduction
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
run(){ n=$1; d=$2; shift 2; cd $R/$d-2026-12-28; echo "$(date -u +%FT%TZ) START $n: python $*" >> $O/commands.log
 chrt -i 0 $PY "$@" >> $O/$n/stdout.txt 2>> $O/$n/stderr.txt; echo "$(date -u +%FT%TZ) EXIT $? $n: python $*" >> $O/commands.log; }
run feedback feedback-study cycles.py $O/feedback/rerun
run archive archive-study run.py evolve $O/archive/rerun
run archive archive-study run.py test $O/archive/rerun
run scaling scaling-study scale.py $O/scaling/rerun
run improver-lines improver-lines lines.py evolve $O/improver-lines/rerun
run improver-lines improver-lines lines.py test $O/improver-lines/rerun
