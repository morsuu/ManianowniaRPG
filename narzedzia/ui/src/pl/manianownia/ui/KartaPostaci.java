package pl.manianownia.ui;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.client.gui.screens.inventory.InventoryScreen;
import net.minecraft.client.player.LocalPlayer;
import net.minecraft.core.Holder;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.network.chat.Component;
import net.minecraft.util.FormattedCharSequence;
import net.minecraft.world.entity.ai.attributes.Attribute;
import net.minecraft.world.entity.ai.attributes.AttributeInstance;
import net.minecraft.world.entity.ai.attributes.AttributeModifier;
import net.minecraft.world.effect.MobEffectInstance;

public class KartaPostaci extends Screen {
    private static final int NOC = 0xFF17121F, FIO = 0xFF2A2138, LILA = 0xFF4A3A63, ZL = 0xFFD8A441, ZJ = 0xFFF2C86B, ZC = 0xFF7A5320, CI = 0xFF0C0911, JASNY = 0xFFECE6F5, SZARY = 0xFFA99FBD, ZIEL = 0xFF7FD88A;
    private static final int W = 340, H = 216;
    private static int zakladka = 0;
    private double przewin = 0;
    private int x0, y0, maks = 0;
    private record Wiersz(Component nazwa, String wartosc, int kolor, List<Component> dymek, boolean tytul) {}
    private List<Wiersz> wiersze = List.of();
    private int licznik = 0;

    public KartaPostaci() { super(Component.literal("Karta postaci")); }
    @Override public boolean isPauseScreen() { return false; }

    @Override protected void init() {
        x0 = (width - W) / 2; y0 = (height - H) / 2;
        String[] n = {"Statystyki", "Tytuły", "Ustawienia"};
        for (int i = 0; i < 3; i++) { int k = i; Button b = Button.builder(Component.literal(n[i]), z -> { zakladka = k; przewin = 0; rebuildWidgets(); }).bounds(x0 + 92 + i * 80, y0 + 26, 78, 18).build(); b.active = i != zakladka; addRenderableWidget(b); }
        if (zakladka == 2) ustawienia();
        if (minecraft.getConnection() != null) minecraft.getConnection().sendCommand("karta");
        policz();
    }

    private void ustawienia() {
        int x = x0 + 96, y = y0 + 52, w = 232;
        opcja(x, y, w, () -> "Paski nad mobami: " + Ustawienia.TRYBY[Ustawienia.moby], () -> Ustawienia.moby = (Ustawienia.moby + 1) % 4);
        opcja(x, y + 23, w, () -> "Paski nad graczami: " + Ustawienia.TRYBY[Ustawienia.gracze], () -> Ustawienia.gracze = (Ustawienia.gracze + 1) % 4);
        opcja(x, y + 46, w, () -> "Zdrowe potwory: " + (Ustawienia.tylkoRanne ? "bez paska" : "z paskiem"), () -> Ustawienia.tylkoRanne = !Ustawienia.tylkoRanne);
        opcja(x, y + 69, w, () -> "Nazwy przy pasku: " + (Ustawienia.nazwy ? "tak" : "nie"), () -> Ustawienia.nazwy = !Ustawienia.nazwy);
        opcja(x, y + 92, w, () -> "Zasięg: " + Ustawienia.zasieg + " kratek", () -> { int i = 0; while (i < Ustawienia.ZASIEGI.length && Ustawienia.ZASIEGI[i] <= Ustawienia.zasieg) i++; Ustawienia.zasieg = Ustawienia.ZASIEGI[i % Ustawienia.ZASIEGI.length]; });
        opcja(x, y + 115, w, () -> "Status na Discordzie: " + (Ustawienia.discord ? "tak" : "nie"), () -> Ustawienia.discord = !Ustawienia.discord);
    }
    // discord na dole listy
    private void opcja(int x, int y, int w, java.util.function.Supplier<String> t, Runnable r) {
        addRenderableWidget(Button.builder(Component.literal(t.get()), b -> { r.run(); Ustawienia.zapisz(); b.setMessage(Component.literal(t.get())); }).bounds(x, y, w, 20).build());
    }

    @Override public void tick() { if (++licznik % 10 == 0) policz(); }

    // ---------- statystyki ----------
    private static final String[] GRUPY = {"Obrona", "Atak", "Magia", "Ruch", "Pozostałe"};
    private static final List<String> PODSTAWA = List.of("minecraft:generic.max_health", "minecraft:generic.armor", "minecraft:generic.armor_toughness", "minecraft:generic.attack_damage", "minecraft:generic.attack_speed", "minecraft:generic.movement_speed", "minecraft:generic.luck", "minecraft:generic.knockback_resistance");
    private static final List<String> UKRYTE = List.of("minecraft:generic.follow_range", "minecraft:generic.flying_speed", "minecraft:zombie.spawn_reinforcements", "neoforge:nametag_distance", "neoforge:creative_flight", "minecraft:generic.scale", "minecraft:generic.gravity");
    private static final Map<String, String> ZRODLA = Map.of("manianownia:tytul", "Tytuł", "manianownia:zwoj", "Zwój klasowy", "minecraft:base_attack_damage", "Broń w ręce", "minecraft:base_attack_speed", "Broń w ręce", "minecraft:sprinting", "Sprint");

    private static int grupa(String id) {
        if (id.contains("spell") || id.contains("witcher_rpg") || id.contains("intensity")) return 2;
        if (id.matches(".*(max_health|armor$|toughness|knockback_resistance|damage_reflect|tenacity|explosion_knock|burning_time|evasion|shield|healing_taken|damage_taken|oxygen|max_absorption).*")) return 0;
        if (id.matches(".*(attack|damage|critical|haste|ranged|lifesteal|chance|armor_piercing|rage|entity_interaction).*")) return 1;
        if (id.matches(".*(movement|speed|jump|step|roll|fall|water|swim).*") && !id.contains("block_break")) return 3;
        return 4;
    }
    private static String zrodlo(String id) {
        if (ZRODLA.containsKey(id)) return ZRODLA.get(id);
        if (id.startsWith("puffish_skills")) return "Drzewka umiejętności";
        if (id.startsWith("minecraft:armor.")) return "Zbroja";
        if (id.startsWith("minecraft:effect.") || id.contains("effect")) return "Efekt";
        if (id.contains("curio") || id.contains("ring") || id.contains("necklace") || id.contains("artifact")) return "Biżuteria";
        if (id.contains("equipment_set") || id.contains("set_bonus")) return "Premia zestawu";
        if (id.contains("dungeon_difficulty")) return "Poziom przedmiotu";
        return "Sprzęt i inne";
    }
    /** Spell Engine i spolka trzymaja procenty jako 100 = zwykle, czesc atrybutow jako ulamek. */
    private static String wartosc(String id, double v, double baza, double domyslna) {
        if (id.equals("minecraft:generic.movement_speed")) return proc((v / 0.1 - 1) * 100);
        if (domyslna == 100) return proc(v - 100);
        if (id.matches(".*(knockback_resistance|burning_time|explosion_knock|water_movement|sneaking_speed|movement_efficiency).*") || (domyslna == 1 && id.matches(".*(block_break_speed|swim_speed|submerged|damage_taken|healing_taken|fall_damage).*"))) return domyslna == 1 ? proc((v - 1) * 100) : proc(v * 100);
        return liczba(v);
    }
    private static String liczba(double v) { return Math.abs(v - Math.rint(v)) < 0.005 ? "" + (long) Math.rint(v) : String.format(Locale.ROOT, "%.2f", v).replaceAll("0$", ""); }
    private static String proc(double v) { return (v > 0.005 ? "+" : "") + liczba(Math.round(v * 10) / 10.0) + "%"; }

    private void policz() {
        List<Wiersz> w = new ArrayList<>(); LocalPlayer p = minecraft.player;
        if (p == null) return;
        if (zakladka == 0) {
            List<List<Wiersz>> g = new ArrayList<>(); for (int i = 0; i < 5; i++) g.add(new ArrayList<>());
            for (Holder<Attribute> h : BuiltInRegistries.ATTRIBUTE.holders().map(z -> (Holder<Attribute>) z).toList()) {
                AttributeInstance a = p.getAttribute(h); if (a == null) continue;
                String id = h.getRegisteredName(); double v = a.getValue(), dom = h.value().getDefaultValue();
                boolean zmiana = Math.abs(v - a.getBaseValue()) > 1e-6 || a.getModifiers().stream().anyMatch(m -> Math.abs(m.amount()) > 1e-6);
                if (UKRYTE.contains(id) && !zmiana || !PODSTAWA.contains(id) && !zmiana) continue;
                List<Component> d = new ArrayList<>(); d.add(Component.translatable(h.value().getDescriptionId()).withColor(ZJ)); d.add(Component.literal("Podstawa: " + liczba(a.getBaseValue())).withColor(SZARY));
                for (AttributeModifier m : a.getModifiers()) {
                    if (Math.abs(m.amount()) < 1e-6) continue;
                    double il = m.amount(); String t = m.operation() == AttributeModifier.Operation.ADD_VALUE ? (il > 0 ? "+" : "") + liczba(il) : proc(il * 100);
                    d.add(Component.literal(t + "  ").withColor(il >= 0 ? ZIEL : 0xFFE07070).append(Component.literal(zrodlo(m.id().toString())).withColor(SZARY)));
                    if (d.size() > 14) { d.add(Component.literal("...").withColor(SZARY)); break; }
                }
                if (id.equals("minecraft:generic.luck")) {
                    d.add(Component.literal("Każdy punkt daje:").withColor(ZJ));
                    for (String t : new String[]{"+15% szans na rzadki łup z bossów", "+20% monet ze wzmocnionych (★)", "+10% za rozbijanie sprzętu", "ok. +2 pkt proc. na skarb przy wędkowaniu"}) d.add(Component.literal(t).withColor(SZARY));
                }
                String s = id.equals("minecraft:generic.max_health") ? liczba(Math.ceil(p.getHealth())) + " / " + liczba(v) : wartosc(id, v, a.getBaseValue(), dom);
                g.get(grupa(id)).add(new Wiersz(Component.translatable(h.value().getDescriptionId()), s, zmiana ? ZIEL : JASNY, d, false));
            }
            for (int i = 0; i < 5; i++) if (!g.get(i).isEmpty()) { w.add(new Wiersz(Component.literal(GRUPY[i]), "", ZJ, null, true)); w.addAll(g.get(i)); }
            if (!Dane.premie.isEmpty()) { w.add(new Wiersz(Component.literal("Aktywne premie"), "", ZJ, null, true)); for (String s : Dane.premie) w.add(new Wiersz(Component.literal(s), "", ZIEL, null, false)); }
            if (!p.getActiveEffects().isEmpty()) {
                w.add(new Wiersz(Component.literal("Efekty"), "", ZJ, null, true));
                for (MobEffectInstance e : p.getActiveEffects()) { int s = e.getDuration() / 20; w.add(new Wiersz(Component.translatable(e.getDescriptionId()).append(e.getAmplifier() > 0 ? " " + (e.getAmplifier() + 1) : ""), e.isInfiniteDuration() ? "stale" : s >= 3600 ? s / 3600 + " h " + s / 60 % 60 + " min" : s / 60 + ":" + String.format("%02d", s % 60), e.getEffect().value().isBeneficial() ? JASNY : 0xFFE07070, null, false)); }
            }
        }
        wiersze = w;
    }

    // ---------- rysowanie ----------
    private int obszar() { return H - 58; }
    @Override public void renderBackground(GuiGraphics g, int mx, int my, float t) {
        super.renderBackground(g, mx, my, t);
        int[] k = {CI, ZC, ZL, CI}; for (int i = 0; i < 4; i++) g.fill(x0 + i, y0 + i, x0 + W - i, y0 + H - i, k[i]);
        g.fillGradient(x0 + 4, y0 + 4, x0 + W - 4, y0 + H - 4, FIO, NOC);
        g.fill(x0 + 4, y0 + 4, x0 + W - 4, y0 + 22, 0xFFB98A3A); g.fill(x0 + 4, y0 + 22, x0 + W - 4, y0 + 23, ZC);
        g.fill(x0 + 10, y0 + 28, x0 + 86, y0 + H - 10, ZC); g.fill(x0 + 11, y0 + 29, x0 + 85, y0 + H - 11, CI);
        g.fill(x0 + 91, y0 + 48, x0 + W - 9, y0 + H - 9, ZC); g.fill(x0 + 92, y0 + 49, x0 + W - 10, y0 + H - 10, NOC);
    }

    @Override public void render(GuiGraphics g, int mx, int my, float t) {
        super.render(g, mx, my, t); LocalPlayer p = minecraft.player; if (p == null) return;
        g.drawString(font, title, x0 + 10, y0 + 9, 0xFF2A1A08, false);
        g.drawString(font, Dane.naglowek, x0 + W - 10 - font.width(Dane.naglowek), y0 + 9, 0xFF2A1A08, false);
        InventoryScreen.renderEntityInInventoryFollowsMouse(g, x0 + 12, y0 + 34, x0 + 84, y0 + 150, 48, 0.0625F, mx, my, p);
        g.drawCenteredString(font, p.getName(), x0 + 48, y0 + 154, ZJ);
        String akt = Dane.tytuly.stream().filter(z -> z.id().equals(Dane.aktywny)).map(Dane.Tytul::nazwa).findFirst().orElse("bez tytułu");
        int yy = y0 + 166; for (FormattedCharSequence l : font.split(Component.literal(akt), 70)) { g.drawString(font, l, x0 + 48 - font.width(l) / 2, yy, SZARY); yy += 10; }
        if (zakladka == 2) { return; }
        int top = y0 + 50, bot = y0 + H - 11; g.enableScissor(x0 + 92, top, x0 + W - 10, bot);
        List<Component> dymek = null; int y = top + 3 - (int) przewin, x = x0 + 97, xr = x0 + W - 18; boolean w = my >= top && my < bot && mx >= x0 + 92 && mx < x0 + W - 10;
        if (zakladka == 0) {
            for (Wiersz r : wiersze) {
                if (r.tytul()) { y += 3; g.drawString(font, r.nazwa(), x, y, ZJ); g.fill(x + font.width(r.nazwa()) + 5, y + 4, xr, y + 5, LILA); y += 13; continue; }
                boolean na = w && my >= y - 1 && my < y + 10; if (na) { g.fill(x - 3, y - 1, xr + 2, y + 10, 0x40D8A441); dymek = r.dymek(); }
                String n = font.plainSubstrByWidth(r.nazwa().getString(), xr - x - font.width(r.wartosc()) - 6); g.drawString(font, n, x, y, r.wartosc().isEmpty() ? r.kolor() : JASNY, false); g.drawString(font, r.wartosc(), xr - font.width(r.wartosc()), y, r.kolor(), false); y += 11;
            }
        } else {
            if (Dane.tytuly.isEmpty()) g.drawString(font, "Czekam na dane z serwera...", x, y, SZARY, false);
            for (Dane.Tytul r : Dane.tytuly) {
                boolean na = w && my >= y - 1 && my < y + 23, akty = r.id().equals(Dane.aktywny);
                g.fill(x - 3, y - 1, xr + 2, y + 23, akty ? 0x60D8A441 : na && r.ma() ? 0x504A3A63 : 0x302A2138);
                g.drawString(font, (akty ? "» " : "") + r.nazwa(), x, y + 1, r.ma() ? 0xFF000000 | r.kolor() : 0xFF6A6078, false);
                String pr = akty ? "założony" : r.ma() ? "załóż" : r.postep(); g.drawString(font, pr, xr - font.width(pr), y + 1, akty ? ZJ : r.ma() ? ZIEL : SZARY, false);
                String d = r.ma() ? r.bonus() : r.jak(); g.drawString(font, font.plainSubstrByWidth(d, xr - x), x, y + 12, r.ma() ? ZIEL : 0xFF857A98, false);
                if (na) dymek = List.of(Component.literal(r.nazwa()).withColor(r.kolor()), Component.literal("Jak zdobyć: " + r.jak()).withColor(SZARY), Component.literal("Premia: " + r.bonus()).withColor(ZIEL));
                y += 26;
            }
        }
        g.disableScissor(); maks = Math.max(0, y + (int) przewin - top - (bot - top) + 4); przewin = Math.min(przewin, maks);
        if (maks > 0) { int hh = bot - top, th = Math.max(14, hh * hh / (hh + maks)), ty = top + (int) ((hh - th) * przewin / maks); g.fill(x0 + W - 14, top, x0 + W - 11, bot, CI); g.fill(x0 + W - 14, ty, x0 + W - 11, ty + th, ZL); }
        if (dymek != null) g.renderComponentTooltip(font, dymek, mx, my);
    }

    @Override public boolean mouseScrolled(double mx, double my, double dx, double dy) { przewin = Math.max(0, Math.min(maks, przewin - dy * 22)); return true; }
    @Override public boolean mouseClicked(double mx, double my, int b) {
        if (super.mouseClicked(mx, my, b)) return true;
        int top = y0 + 50; if (zakladka != 1 || mx < x0 + 92 || mx > x0 + W - 15 || my < top || my > y0 + H - 11) return false;
        int i = (int) ((my - top - 2 + przewin) / 26);
        if (i >= 0 && i < Dane.tytuly.size()) { Dane.Tytul t = Dane.tytuly.get(i); if (t.ma()) minecraft.getConnection().sendCommand("tytul " + (t.id().equals(Dane.aktywny) ? "brak" : t.id())); return true; }
        return false;
    }
    @Override public boolean keyPressed(int k, int s, int m) { if (ManianowniaUi.KARTA.matches(k, s)) { onClose(); return true; } return super.keyPressed(k, s, m); }
}
