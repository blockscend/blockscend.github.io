#!/bin/bash
# Renderiza todos os trechos de gameplay novo (720x1280, 30 fps) com o Movie Maker do Godot.
cd /home/claude/cap/proj; O=/home/claude/cap/clips; mkdir -p $O
run(){ n=$1; shift; [ -f $O/$n.avi ] && return; timeout 300 xvfb-run -a -s "-screen 0 1280x1280x24" godot --rendering-driver opengl3 --fixed-fps 30 --write-movie $O/$n.avi res://tools/capture_social.tscn -- "$@" > $O/$n.log 2>&1; echo done $n; }
run f1 theme=forja cam=chase dur=3.2 seed=71 from=2 skin=ninja
run f2 theme=forja cam=fall dur=3.6 seed=71 from=5 skin=ninja
run p1 theme=cyber cam=pov dur=3.5 seed=33 from=1 skin=robot
run p2 theme=forja cam=pov dur=3.0 seed=91 from=2 skin=lava
run r1 theme=pastel cam=side dur=2.2 seed=12 from=1 preset=1
run r2 theme=cristal cam=chase dur=2.2 seed=21 from=2 skin=ice
run r3 theme=selva cam=orbit dur=2.2 seed=31 from=1 skin=scout
run r4 theme=dourada cam=side dur=2.2 seed=41 from=2 skin=king
run r5 theme=orbital cam=chase dur=2.2 seed=51 from=1 skin=astro
run r6 theme=cyber cam=orbit dur=2.2 seed=61 from=2 skin=mecha
run r7 theme=forja cam=chase dur=2.2 seed=81 from=3 skin=titan
run l1 theme=selva cam=loop dur=4.0 seed=9 from=1 skin=skyknight
run c1 theme=cristal cam=chase dur=9.5 seed=27 from=1 preset=7
run b1 theme=pastel cam=chase dur=2.6 seed=5 from=1 skin=explorer
run b2 theme=dourada cam=orbit dur=3.0 seed=45 from=1 skin=legend
run t1 theme=pastel cam=crane dur=3.0 seed=14 from=1 preset=4
run t2 theme=orbital cam=crane dur=3.0 seed=54 from=1 skin=astro
run t3 theme=cyber cam=crane dur=3.0 seed=64 from=1 skin=ninja
run t4 theme=forja cam=crane dur=3.0 seed=84 from=1 skin=lava
echo ALLDONE
