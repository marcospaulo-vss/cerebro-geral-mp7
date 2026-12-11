#!/bin/zsh
# uso: render.sh <produto> <story|feed>
S=${0:A:h}; p=$1; f=$2
[[ $f == story ]] && H=1920 || H=1350
mkdir -p $S/out
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
 --force-device-scale-factor=2 --window-size=1080,$H --virtual-time-budget=9000 \
 --screenshot=$S/out/$p-$f.png "file://$S/peca.html?p=$p&f=$f" >/dev/null 2>&1
