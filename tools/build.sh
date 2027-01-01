#!/bin/sh
# Build the full site in build/. Needs mdBook.
set -eu
cd "$(dirname "$0")/.."
rm -rf build
mdbook build
cp -R site/. build/
cp build/docs/404.html build/404.html
