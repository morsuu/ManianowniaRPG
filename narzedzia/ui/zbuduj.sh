#!/bin/sh
# uzycie: zbuduj.sh <katalog libraries klienta NeoForge>  -> mods/manianownia-ui-1.0.0.jar
cd "$(dirname "$0")"; T=$(mktemp -d); CP=$(find "$1" -name '*.jar' ! -name '*slim*' ! -name '*extra*' | tr '\n' ':')
javac --release 21 -nowarn -encoding UTF-8 -cp "$CP" -d "$T" $(find src -name '*.java') || exit 1
cp -r res/. "$T/"; find "$T" -exec touch -t 202601010000 {} +; rm -f ../../mods/manianownia-ui-*.jar
jar --create --date=2026-01-01T00:00:00Z --file ../../mods/manianownia-ui-1.0.0.jar -C "$T" . && ls -l ../../mods/manianownia-ui-1.0.0.jar
