package pl.manianownia.ui;

import com.mojang.blaze3d.platform.InputConstants;
import net.minecraft.client.KeyMapping;
import net.minecraft.client.Minecraft;
import net.minecraft.network.chat.Component;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.client.event.ClientTickEvent;
import net.neoforged.neoforge.client.event.RegisterKeyMappingsEvent;
import net.neoforged.neoforge.common.NeoForge;
import org.lwjgl.glfw.GLFW;

@Mod(value = "manianownia_ui", dist = Dist.CLIENT)
public class ManianowniaUi {
    static final String KAT = "key.categories.manianownia";
    static final KeyMapping KARTA = new KeyMapping("key.manianownia.karta", GLFW.GLFW_KEY_P, KAT);
    static final KeyMapping MOBY = new KeyMapping("key.manianownia.paski_moby", GLFW.GLFW_KEY_F6, KAT);
    static final KeyMapping GRACZE = new KeyMapping("key.manianownia.paski_gracze", GLFW.GLFW_KEY_F7, KAT);
    private boolean start = true;
    private int licznik = 0;

    public ManianowniaUi(IEventBus bus) {
        Ustawienia.wczytaj();
        bus.addListener((RegisterKeyMappingsEvent e) -> { e.register(KARTA); e.register(MOBY); e.register(GRACZE); });
        NeoForge.EVENT_BUS.addListener(this::tick);
        NeoForge.EVENT_BUS.addListener(PaskiHp::rysuj);
        NeoForge.EVENT_BUS.addListener(PaskiHp::nazwa);
        NeoForge.EVENT_BUS.addListener(TabLista::warstwa);
        Discord.start();
    }

    private void tick(ClientTickEvent.Post e) {
        Minecraft mc = Minecraft.getInstance();
        if (start) { start = false; zwolnijKlawisze(mc); }
        if (++licznik % 20 == 0) Discord.odswiez(mc);
        if (mc.player == null) { if (licznik % 20 == 0) TabLista.wyczysc(); return; }
        while (KARTA.consumeClick()) if (mc.screen == null) mc.setScreen(new KartaPostaci());
        while (MOBY.consumeClick()) { Ustawienia.moby = (Ustawienia.moby + 1) % 4; powiedz(mc, "Paski HP nad mobami: " + Ustawienia.TRYBY[Ustawienia.moby]); }
        while (GRACZE.consumeClick()) { Ustawienia.gracze = (Ustawienia.gracze + 1) % 4; powiedz(mc, "Paski HP nad graczami: " + Ustawienia.TRYBY[Ustawienia.gracze]); }
    }

    private static void powiedz(Minecraft mc, String t) { Ustawienia.zapisz(); mc.player.displayClientMessage(Component.literal(t).withColor(0xF2C86B), true); }

    /** Jednorazowo: options.txt gracza nie jest nadpisywany przez paczke, wiec kolizje z nowymi skrotami zdejmujemy tutaj. */
    private static void zwolnijKlawisze(Minecraft mc) {
        if (Ustawienia.klawisze >= 1) return;
        for (KeyMapping k : mc.options.keyMappings) {
            if (k.getName().equals("key.socialInteractions") && k.getKey().getValue() == GLFW.GLFW_KEY_P) k.setKey(InputConstants.UNKNOWN);
            if (k.getName().equals("supplementaries.keybind.quiver") && k.getKey().getValue() == GLFW.GLFW_KEY_GRAVE_ACCENT) k.setKey(InputConstants.Type.KEYSYM.getOrCreate(GLFW.GLFW_KEY_LEFT_BRACKET));
        }
        KeyMapping.resetMapping(); mc.options.save(); Ustawienia.klawisze = 1; Ustawienia.zapisz();
    }
}
