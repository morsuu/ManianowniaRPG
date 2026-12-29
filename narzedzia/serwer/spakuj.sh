#!/bin/sh
# sklada instalacja/ManianowniaRPG-serwer.zip
cd "$(dirname "$0")"; T=$(mktemp -d); mkdir "$T/mods"; cp packwiz-installer-bootstrap.jar packwiz-installer.jar server-icon.png server.properties "$T/"; cp manianownia-aktualizator-1.0.0.jar "$T/mods/"
Z="$PWD/../../instalacja/ManianowniaRPG-serwer.zip"; rm -f "$Z"; cd "$T" && zip -qr "$Z" .
