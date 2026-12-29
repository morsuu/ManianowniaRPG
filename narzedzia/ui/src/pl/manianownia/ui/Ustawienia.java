package pl.manianownia.ui;

import java.io.Reader;
import java.io.Writer;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Properties;
import net.neoforged.fml.loading.FMLPaths;

final class Ustawienia {
    static final String[] TRYBY = {"wyłączone", "sam pasek", "pasek i liczby", "pasek i procenty"};
    static final int[] ZASIEGI = {12, 20, 32, 48};
    static int moby = 2, gracze = 2, zasieg = 20, klawisze = 0;
    static boolean tylkoRanne = false, nazwy = true, discord = true;
    private static Path plik() { return FMLPaths.CONFIGDIR.get().resolve("manianownia-ui.properties"); }

    static void wczytaj() {
        Properties p = new Properties();
        try (Reader r = Files.newBufferedReader(plik())) { p.load(r); } catch (Exception e) { return; }
        moby = liczba(p, "moby", moby, 3); gracze = liczba(p, "gracze", gracze, 3); zasieg = liczba(p, "zasieg", zasieg, 64); klawisze = liczba(p, "klawisze", 0, 99);
        tylkoRanne = Boolean.parseBoolean(p.getProperty("tylkoRanne", "false")); nazwy = Boolean.parseBoolean(p.getProperty("nazwy", "true")); discord = Boolean.parseBoolean(p.getProperty("discord", "true"));
    }
    private static int liczba(Properties p, String k, int d, int max) { try { return Math.max(0, Math.min(max, Integer.parseInt(p.getProperty(k)))); } catch (Exception e) { return d; } }

    static void zapisz() {
        Properties p = new Properties();
        p.setProperty("moby", "" + moby); p.setProperty("gracze", "" + gracze); p.setProperty("zasieg", "" + zasieg); p.setProperty("klawisze", "" + klawisze); p.setProperty("tylkoRanne", "" + tylkoRanne); p.setProperty("nazwy", "" + nazwy); p.setProperty("discord", "" + discord);
        try (Writer w = Files.newBufferedWriter(plik())) { p.store(w, "ManianowniaRPG UI"); } catch (Exception e) { System.err.println("manianownia-ui: " + e); }
    }
    private Ustawienia() {}
}
