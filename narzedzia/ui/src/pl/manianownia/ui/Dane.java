package pl.manianownia.ui;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import java.util.ArrayList;
import java.util.List;
import net.minecraft.client.Minecraft;

/** Dane z serwera (kubejs/server_scripts/tytuly.js), przekazywane przez kubejs/client_scripts/karta.js. */
public final class Dane {
    record Tytul(String id, String nazwa, int kolor, String jak, String bonus, boolean ma, String postep) {}
    public static volatile boolean ultimine = false;
    static String naglowek = "", aktywny = "";
    static List<Tytul> tytuly = List.of();
    static List<String> premie = List.of();

    public static void ustaw(String json) {
        JsonObject o = JsonParser.parseString(json).getAsJsonObject(); List<Tytul> l = new ArrayList<>(); List<String> p = new ArrayList<>();
        for (JsonElement x : tab(o, "tytuly")) { JsonObject t = x.getAsJsonObject(); l.add(new Tytul(s(t, "id"), s(t, "nazwa"), Integer.parseInt(s(t, "kolor"), 16), s(t, "jak"), s(t, "bonus"), t.get("ma").getAsBoolean(), s(t, "postep"))); }
        for (JsonElement x : tab(o, "premie")) p.add(x.getAsString());
        boolean u = o.has("ultimine") && o.get("ultimine").getAsBoolean();
        String n = s(o, "naglowek"), a = s(o, "aktywny");
        Minecraft.getInstance().execute(() -> { tytuly = l; premie = p; naglowek = n; aktywny = a; ultimine = u; });
    }
    private static JsonArray tab(JsonObject o, String k) { return o.has(k) ? o.getAsJsonArray(k) : new JsonArray(); }
    private static String s(JsonObject o, String k) { return o.has(k) ? o.get(k).getAsString() : ""; }
    private Dane() {}
}
