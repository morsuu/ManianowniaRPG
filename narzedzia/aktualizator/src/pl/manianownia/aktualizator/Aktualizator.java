package pl.manianownia.aktualizator;

import java.io.*;
import java.nio.file.*;
import java.util.concurrent.TimeUnit;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.fml.loading.FMLEnvironment;
import net.neoforged.fml.loading.FMLPaths;
import net.neoforged.neoforgespi.ILaunchContext;
import net.neoforged.neoforgespi.locating.*;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/** Przed wczytaniem modow sciaga z GitHuba aktualna paczke (strona serwera). Gdy sie nie uda, serwer startuje na tym, co ma. */
public class Aktualizator implements IModFileCandidateLocator {
    private static final Logger LOG = LoggerFactory.getLogger("Manianownia Aktualizator");
    private static final String PACZKA = "https://raw.githubusercontent.com/morsuu/ManianowniaRPG/main/pack.toml";

    @Override public int getPriority() { return HIGHEST_SYSTEM_PRIORITY; }

    @Override public void findCandidates(ILaunchContext ctx, IDiscoveryPipeline pipeline) {
        if (FMLEnvironment.dist != Dist.DEDICATED_SERVER) return;
        Path dom = FMLPaths.GAMEDIR.get();
        if (Files.exists(dom.resolve("bez-aktualizacji.txt"))) { LOG.info("Wylaczony plikiem bez-aktualizacji.txt"); return; }
        try { aktualizuj(dom); } catch (Exception e) { LOG.error("Aktualizacja nie wyszla, startuje na obecnej wersji", e); }
    }

    private static void aktualizuj(Path dom) throws Exception {
        String url = System.getenv().getOrDefault("MANIANOWNIA_PACK_URL", PACZKA);
        Path boot = dom.resolve("packwiz-installer-bootstrap.jar");
        if (!Files.exists(boot)) { LOG.error("Brak pliku {}", boot.getFileName()); return; }
        LOG.info("Sprawdzam aktualizacje paczki (pierwszy raz trwa kilka minut)...");
        Process p = new ProcessBuilder(Path.of(System.getProperty("java.home"), "bin", "java").toString(), "-Xmx384M", "-jar", boot.toString(), "--bootstrap-no-update", "-g", "-s", "server", url)
            .directory(dom.toFile()).redirectErrorStream(true).start();
        p.getOutputStream().close();
        Thread t = new Thread(() -> {
            try (BufferedReader r = new BufferedReader(new InputStreamReader(p.getInputStream()))) {
                for (String l; (l = r.readLine()) != null; ) if (!l.contains("already exists") && !l.startsWith("Picked up")) LOG.info(l);
            } catch (IOException ignored) { }
        }, "manianownia-aktualizator");
        t.setDaemon(true); t.start();
        if (!p.waitFor(15, TimeUnit.MINUTES)) { p.destroyForcibly(); LOG.error("Aktualizacja trwala za dlugo, startuje na obecnej wersji"); return; }
        t.join(2000);
        if (p.exitValue() == 0) LOG.info("Paczka aktualna."); else LOG.error("Instalator zakonczyl sie bledem {}, startuje na obecnej wersji", p.exitValue());
    }
    @Override public String toString() { return "Manianownia Aktualizator"; }
}
