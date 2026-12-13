#!/bin/sh
# Publish full-size JPEGs from existing studio PNGs. Requires ImageMagick.
set -eu
cd "$(dirname "$0")/.."
mkdir -p Media
if command -v magick >/dev/null 2>&1; then
    converter=magick
else
    converter=convert
fi

publish_render() {
    "$converter" "Renders/One-$1.png" -strip -sampling-factor 4:4:4 -quality 92 "Media/$2.jpg"
}

publish_render social Lightning-Piggy-social
publish_render family Lightning-Piggy-family
publish_render piglet P1-Piglet-display
publish_render piglet-back P1-Piglet-speaker
publish_render piglet-assembly P1-Piglet-exploded
publish_render bolt P3-Daddy-display
publish_render feature P3-Daddy-speaker
publish_render assembly P3-Daddy-exploded
publish_render soles Lightning-Piggy-soles
