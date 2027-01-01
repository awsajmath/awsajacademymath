#!/bin/sh
# Builds lessons/player/wordcards/solid.min.js (three.js + solid.js). Needs npm; the packages go in a temporary folder.
set -e
HERE=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d)
cd "$T" && npm init -y >/dev/null && npm i three@0.170.0 esbuild@0.24.2 >/dev/null
cp "$HERE/solid.js" "$T/solid.js"
npx esbuild solid.js --bundle --minify --format=iife --global-name=AwsajWordModels --legal-comments=eof --outfile="$HERE/../../player/wordcards/solid.min.js"
rm -rf "$T"
