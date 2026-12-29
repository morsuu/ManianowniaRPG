package pl.manianownia.ui;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import java.io.IOException;
import java.io.RandomAccessFile;
import java.net.StandardProtocolFamily;
import java.net.UnixDomainSocketAddress;
import java.nio.ByteBuffer;
import java.nio.ByteOrder;
import java.nio.channels.SocketChannel;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Properties;
import java.util.UUID;
import net.minecraft.client.Minecraft;
import net.neoforged.fml.loading.FMLPaths;

/** Status na Discordzie przez lokalne lacze aplikacji (IPC). Wszystko w osobnym watku; brak Discorda niczego nie psuje. */
final class Discord {
    private static volatile String szczegoly = "W menu głównym", stan = "";
    private static volatile int gracze = 0, maks = 0;
    private static final long START = System.currentTimeMillis();
    private static String id = "", obrazek = "";

    private interface Lacze extends AutoCloseable { void pisz(byte[] b) throws IOException; void czytaj(byte[] b) throws IOException; @Override void close() throws IOException; }

    static void start() {
        Properties p = new Properties();
        try (var r = Files.newBufferedReader(FMLPaths.CONFIGDIR.get().resolve("manianownia-discord.properties"))) { p.load(r); } catch (Exception e) { return; }
        id = p.getProperty("id", "").trim(); obrazek = p.getProperty("obrazek", "").trim();
        if (!id.matches("\\d{15,22}")) return;
        Thread t = new Thread(Discord::petla, "manianownia-discord"); t.setDaemon(true); t.start();
    }

    /** Z watku gry, co sekunde. */
    static void odswiez(Minecraft mc) {
        if (mc.level == null || mc.player == null) { szczegoly = "W menu głównym"; stan = ""; gracze = 0; return; }
        TabLista.Gracz ja = TabLista.ja(mc.player.getUUID());
        szczegoly = ja == null || ja.klasa().isEmpty() ? "Wybiera klasę" : ja.klasa() + ", poziom " + ja.poziom();
        stan = ja == null || ja.akt().isEmpty() ? "Zwiedza świat" : ja.akt();
        boolean serwer = mc.getSingleplayerServer() == null;
        gracze = serwer ? TabLista.gracze.size() : 0; maks = Math.max(gracze, TabLista.maks);
    }

    private static void petla() {
        while (true) {
            try (Lacze l = polacz()) {
                JsonObject h = new JsonObject(); h.addProperty("v", 1); h.addProperty("client_id", id); ramka(l, 0, h.toString()); odbierz(l);
                String ostatnio = null; int cisza = 0;
                while (true) {
                    String a = Ustawienia.discord ? aktywnosc() : "null";
                    if (!a.equals(ostatnio) || ++cisza > 20) { ostatnio = a; cisza = 0; ramka(l, 1, "{\"cmd\":\"SET_ACTIVITY\",\"args\":{\"pid\":" + ProcessHandle.current().pid() + ",\"activity\":" + a + "},\"nonce\":\"" + UUID.randomUUID() + "\"}"); odbierz(l); }
                    Thread.sleep(5000);
                }
            } catch (InterruptedException e) { return; } catch (Exception e) { /* Discord wylaczony albo zamkniety: sprobujemy pozniej */ }
            try { Thread.sleep(30000); } catch (InterruptedException e) { return; }
        }
    }

    private static String aktywnosc() {
        JsonObject a = new JsonObject(), t = new JsonObject(), g = new JsonObject();
        a.addProperty("details", szczegoly); if (!stan.isEmpty()) a.addProperty("state", stan);
        t.addProperty("start", START); a.add("timestamps", t);
        if (!obrazek.isEmpty()) { g.addProperty("large_image", obrazek); g.addProperty("large_text", "Manianownia RPG"); a.add("assets", g); }
        if (gracze > 0 && !stan.isEmpty()) { JsonObject p = new JsonObject(); JsonArray s = new JsonArray(); s.add(gracze); s.add(maks); p.addProperty("id", "manianownia"); p.add("size", s); a.add("party", p); }
        return a.toString();
    }

    private static void ramka(Lacze l, int op, String json) throws IOException {
        byte[] d = json.getBytes(StandardCharsets.UTF_8); l.pisz(ByteBuffer.allocate(8 + d.length).order(ByteOrder.LITTLE_ENDIAN).putInt(op).putInt(d.length).put(d).array());
    }
    private static void odbierz(Lacze l) throws IOException {
        byte[] n = new byte[8]; l.czytaj(n); ByteBuffer b = ByteBuffer.wrap(n).order(ByteOrder.LITTLE_ENDIAN); int op = b.getInt(), dl = b.getInt();
        if (dl < 0 || dl > 1 << 20) throw new IOException("zla ramka"); byte[] d = new byte[dl]; l.czytaj(d);
        if (op == 2) throw new IOException("Discord zamknal polaczenie: " + new String(d, StandardCharsets.UTF_8));
    }

    private static Lacze polacz() throws IOException {
        boolean win = System.getProperty("os.name", "").startsWith("Windows");
        for (int i = 0; i < 10; i++) {
            if (win) {
                try {
                    RandomAccessFile f = new RandomAccessFile("\\\\.\\pipe\\discord-ipc-" + i, "rw");
                    return new Lacze() { public void pisz(byte[] b) throws IOException { f.write(b); } public void czytaj(byte[] b) throws IOException { f.readFully(b); } public void close() throws IOException { f.close(); } };
                } catch (IOException e) { continue; }
            }
            for (String k : new String[]{"XDG_RUNTIME_DIR", "TMPDIR", "TMP", "TEMP", ""}) {
                String d = k.isEmpty() ? "/tmp" : System.getenv(k); if (d == null) continue;
                Path p = Path.of(d, "discord-ipc-" + i); if (!Files.exists(p)) continue;
                try {
                    SocketChannel c = SocketChannel.open(StandardProtocolFamily.UNIX); c.connect(UnixDomainSocketAddress.of(p));
                    return new Lacze() {
                        public void pisz(byte[] b) throws IOException { ByteBuffer x = ByteBuffer.wrap(b); while (x.hasRemaining()) c.write(x); }
                        public void czytaj(byte[] b) throws IOException { ByteBuffer x = ByteBuffer.wrap(b); while (x.hasRemaining()) if (c.read(x) < 0) throw new IOException("koniec"); }
                        public void close() throws IOException { c.close(); }
                    };
                } catch (IOException e) { /* nastepny */ }
            }
        }
        throw new IOException("brak Discorda");
    }
    private Discord() {}
}
