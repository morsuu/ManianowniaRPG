package pl.manianownia.ui;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.components.PlayerFaceRenderer;
import net.minecraft.client.multiplayer.PlayerInfo;
import net.neoforged.neoforge.client.event.RenderGuiLayerEvent;
import net.neoforged.neoforge.client.gui.VanillaGuiLayers;

/** Lista graczy pod TAB. Dane co 2 s z kubejs/server_scripts/tab.js; bez nich (inny serwer) zostaje zwykla lista. */
public final class TabLista {
    record Gracz(UUID id, String nick, String klasa, int kolor, int poziom, String tytul, int kolorTytulu, String akt, int hp, int maxHp, String gdzie) {}
    static volatile List<Gracz> gracze = List.of();
    static volatile int maks = 0;
    private static volatile String tps = "", czas = "";
    private static volatile long kiedy = 0;
    private static final int NOC = 0xF017121F, FIO = 0xF02A2138, LILA = 0xFF4A3A63, ZL = 0xFFD8A441, ZJ = 0xFFF2C86B, ZC = 0xFF7A5320, CI = 0xFF0C0911, JASNY = 0xFFECE6F5, SZARY = 0xFFA99FBD;

    public static void ustaw(String json) {
        JsonObject o = JsonParser.parseString(json).getAsJsonObject(); List<Gracz> l = new ArrayList<>();
        for (JsonElement e : o.getAsJsonArray("g")) {
            JsonObject g = e.getAsJsonObject();
            l.add(new Gracz(UUID.fromString(s(g, "u")), s(g, "n"), s(g, "k"), 0xFF000000 | hex(s(g, "kk")), g.get("l").getAsInt(), s(g, "t"), 0xFF000000 | hex(s(g, "tk")), s(g, "a"), g.get("h").getAsInt(), Math.max(1, g.get("m").getAsInt()), s(g, "w")));
        }
        maks = o.get("max").getAsInt(); tps = s(o, "tps"); czas = s(o, "czas"); gracze = l; kiedy = System.currentTimeMillis();
    }
    private static String s(JsonObject o, String k) { return o.has(k) ? o.get(k).getAsString() : ""; }
    private static int hex(String s) { try { return Integer.parseInt(s, 16); } catch (Exception e) { return 0xECE6F5; } }
    static Gracz ja(UUID u) { for (Gracz g : gracze) if (g.id().equals(u)) return g; return null; }
    static void wyczysc() { gracze = List.of(); }

    static void warstwa(RenderGuiLayerEvent.Pre e) {
        if (!e.getName().equals(VanillaGuiLayers.TAB_LIST)) return;
        Minecraft mc = Minecraft.getInstance(); List<Gracz> l = gracze;
        if (l.isEmpty() || System.currentTimeMillis() - kiedy > 15000 || mc.getConnection() == null) return;
        e.setCanceled(true);
        if (mc.options.keyPlayerList.isDown() && !mc.options.hideGui) rysuj(e.getGuiGraphics(), mc, l);
    }

    private static void rysuj(GuiGraphics g, Minecraft mc, List<Gracz> l) {
        Font f = mc.font; int W = Math.min(364, g.guiWidth() - 8), ile = Math.min(l.size(), Math.max(1, (g.guiHeight() - 70) / 24)), H = 26 + ile * 24 + 18, x = (g.guiWidth() - W) / 2, y = 10;
        g.pose().pushPose(); g.pose().translate(0, 0, 300);
        int[] k = {CI, ZC, ZL, CI}; for (int i = 0; i < 4; i++) g.fill(x + i, y + i, x + W - i, y + H - i, k[i]);
        g.fillGradient(x + 4, y + 4, x + W - 4, y + H - 4, FIO, NOC); g.fill(x + 4, y + 4, x + W - 4, y + 21, 0xFFB98A3A); g.fill(x + 4, y + 21, x + W - 4, y + 22, ZC);
        g.drawString(f, "Manianownia RPG", x + 10, y + 9, 0xFF2A1A08, false);
        String on = l.size() + " z " + maks + " graczy"; g.drawString(f, on, x + W - 10 - f.width(on), y + 9, 0xFF2A1A08, false);
        int c2 = x + W * 39 / 100, c3 = x + W - 92;
        for (int i = 0; i < ile; i++) {
            Gracz p = l.get(i); int ry = y + 25 + i * 24; boolean ja = mc.player != null && p.id().equals(mc.player.getUUID());
            g.fill(x + 7, ry, x + W - 7, ry + 22, ja ? 0x50D8A441 : i % 2 == 0 ? 0x40000000 : 0x204A3A63);
            PlayerInfo in = mc.getConnection().getPlayerInfo(p.id());
            g.fill(x + 9, ry + 2, x + 27, ry + 20, CI); if (in != null) PlayerFaceRenderer.draw(g, in.getSkin(), x + 10, ry + 3, 16);
            boolean t = !p.tytul().isEmpty();
            g.drawString(f, skroc(f, p.nick(), c2 - x - 36), x + 32, t ? ry + 2 : ry + 7, ja ? ZJ : JASNY, true);
            if (t) g.drawString(f, skroc(f, p.tytul(), c2 - x - 36), x + 32, ry + 12, p.kolorTytulu(), false);
            if (p.klasa().isEmpty()) g.drawString(f, "wybiera klasę", c2, ry + 7, SZARY, false);
            else { g.drawString(f, skroc(f, p.klasa() + " " + p.poziom(), c3 - c2 - 6), c2, ry + 2, p.kolor(), true); g.drawString(f, skroc(f, p.akt(), c3 - c2 - 6), c2, ry + 12, SZARY, false); }
            int bw = 56, px = Math.round(bw * Math.min(1F, p.hp() / (float) p.maxHp())); float il = p.hp() / (float) p.maxHp();
            g.fill(c3 - 1, ry + 2, c3 + bw + 1, ry + 11, ZC); g.fill(c3, ry + 3, c3 + bw, ry + 10, 0xFF241A2E); g.fill(c3, ry + 3, c3 + px, ry + 10, il > 0.5F ? 0xFF4FB05A : il > 0.25F ? ZL : 0xFFC93B3B);
            String hp = p.hp() <= 0 ? "nie żyje" : p.hp() + "/" + p.maxHp(); g.pose().pushPose(); g.pose().translate(c3 + bw / 2F, ry + 4, 0); g.pose().scale(0.75F, 0.75F, 1); g.drawString(f, hp, -f.width(hp) / 2, 0, 0xFFFFFFFF, true); g.pose().popPose();
            g.drawString(f, skroc(f, p.gdzie(), bw + 4), c3, ry + 13, SZARY, false);
            int ms = in == null ? 0 : in.getLatency(), kr = ms < 80 ? 4 : ms < 150 ? 3 : ms < 300 ? 2 : 1, kp = kr >= 3 ? 0xFF7FD88A : kr == 2 ? ZL : 0xFFE07070;
            for (int b = 0; b < 4; b++) g.fill(x + W - 28 + b * 4, ry + 9 - b * 2, x + W - 25 + b * 4, ry + 11, b < kr ? kp : LILA);
            String m = "" + ms; g.pose().pushPose(); g.pose().translate(x + W - 12, ry + 13, 0); g.pose().scale(0.75F, 0.75F, 1); g.drawString(f, m, -f.width(m), 0, SZARY, false); g.pose().popPose();
        }
        int fy = y + H - 15; g.fill(x + 7, fy - 2, x + W - 7, fy - 1, LILA);
        g.drawString(f, "TPS ", x + 10, fy + 1, SZARY, false); double tp = 20; try { tp = Double.parseDouble(tps); } catch (Exception ex) { /* brak */ }
        g.drawString(f, tps, x + 10 + f.width("TPS "), fy + 1, tp >= 18 ? 0xFF7FD88A : tp >= 13 ? ZL : 0xFFE07070, false);
        g.drawCenteredString(f, czas, x + W * 37 / 100, fy + 1, SZARY); String pod = "P karta   U questy   /sklep"; g.drawString(f, pod, x + W - 10 - f.width(pod), fy + 1, ZL, false);
        g.pose().popPose();
    }
    private static String skroc(Font f, String s, int w) { return f.width(s) <= w ? s : f.plainSubstrByWidth(s, w - 6) + "..."; }
    private TabLista() {}
}
