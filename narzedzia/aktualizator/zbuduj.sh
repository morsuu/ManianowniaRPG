#!/bin/sh
# uzycie: zbuduj.sh <katalog libraries serwera NeoForge>
cd "$(dirname "$0")"; T=$(mktemp -d); CP=$(find "$1" -name '*.jar' | tr '\n' ':')
javac --release 21 -cp "$CP" -d "$T" $(find src -name '*.java') || exit 1
mkdir -p "$T/META-INF/services"; echo pl.manianownia.aktualizator.Aktualizator > "$T/META-INF/services/net.neoforged.neoforgespi.locating.IModFileCandidateLocator"
printf 'FMLModType: LIBRARY\nAutomatic-Module-Name: manianownia.aktualizator\nImplementation-Version: 1.0.0\n' > "$T/M"
jar cfm ../serwer/manianownia-aktualizator-1.0.0.jar "$T/M" -C "$T" pl -C "$T" META-INF
