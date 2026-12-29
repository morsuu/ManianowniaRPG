package pl.manianownia.ui;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.Font;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.tags.TagKey;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.decoration.ArmorStand;
import net.minecraft.world.entity.monster.Enemy;
import net.minecraft.world.entity.player.Player;
import net.neoforged.neoforge.client.event.RenderLivingEvent;
import net.neoforged.neoforge.client.event.RenderNameTagEvent;
import net.neoforged.neoforge.common.util.TriState;
import org.joml.Matrix4f;

final class PaskiHp {
    private static final TagKey<EntityType<?>> BOSSY = TagKey.create(Registries.ENTITY_TYPE, ResourceLocation.fromNamespaceAndPath("c", "bosses"));
    private static final int JASNO = 0xF000F0;

    static boolean elita(LivingEntity e) { return e.hasCustomName() && e.getCustomName().getString().startsWith("★"); }

    static int tryb(LivingEntity e) {
        Minecraft mc = Minecraft.getInstance();
        if (e == mc.player || mc.level == null || e instanceof ArmorStand || e.isInvisibleTo(mc.player) || !e.isAlive() || mc.options.hideGui) return 0;
        double z = Ustawienia.zasieg;
        if (mc.player.distanceToSqr(e) > z * z) return 0;
        if (e instanceof Player) return Ustawienia.gracze;
        if (Ustawienia.moby == 0) return 0;
        ResourceLocation id = BuiltInRegistries.ENTITY_TYPE.getKey(e.getType());
        if (id.getNamespace().equals("easy_npc")) return 0;
        boolean el = elita(e);
        if (!el && (e.getType().is(BOSSY) || e.getMaxHealth() >= 300)) return 0; // bossowie maja wlasny pasek u gory
        boolean ranny = e.getHealth() < e.getMaxHealth() - 0.01F;
        if (el || ranny || mc.crosshairPickEntity == e) return Ustawienia.moby;
        return e instanceof Enemy && !Ustawienia.tylkoRanne ? Ustawienia.moby : 0;
    }

    static void nazwa(RenderNameTagEvent e) {
        if (e.getEntity() instanceof LivingEntity l && !(l instanceof Player) && elita(l) && tryb(l) > 0) e.setCanRender(TriState.FALSE);
    }

    static void rysuj(RenderLivingEvent.Post<?, ?> ev) {
        LivingEntity e = ev.getEntity(); int tryb = tryb(e);
        if (tryb == 0) return;
        Minecraft mc = Minecraft.getInstance(); Font f = mc.font; boolean gracz = e instanceof Player, el = !gracz && elita(e);
        boolean tabliczka = gracz ? !e.isDiscrete() : !el && e.hasCustomName() && mc.crosshairPickEntity == e;
        float max = Math.max(1, e.getMaxHealth()), hp = Math.max(0, Math.min(max, e.getHealth())), ile = hp / max;
        PoseStack ps = ev.getPoseStack(); ps.pushPose();
        ps.translate(0, e.getBbHeight() + (tabliczka ? 1.02 : 0.62), 0);
        ps.mulPose(mc.getEntityRenderDispatcher().cameraOrientation());
        float s = el ? 0.025F : 0.02F; ps.scale(s, -s, s);
        MultiBufferSource b = ev.getMultiBufferSource(); VertexConsumer v = b.getBuffer(RenderType.textBackground()); Matrix4f m = ps.last().pose();
        float w = el ? 36 : 30, h = 2.5F;
        prost(v, m, -w - 1.5F, -h - 1.5F, w + 1.5F, h + 1.5F, 0F, 0xF00C0911);
        prost(v, m, -w - 0.8F, -h - 0.8F, w + 0.8F, h + 0.8F, 0.02F, el ? 0xFFF2C86B : 0xFF7A5320);
        prost(v, m, -w, -h, w, h, 0.04F, 0xFF241A2E);
        int kol = gracz ? (ile > 0.5F ? 0xFF4FB05A : ile > 0.25F ? 0xFFD8A441 : 0xFFC93B3B) : el ? 0xFFB23AD0 : 0xFFC23A45;
        float x = -w + 2 * w * ile;
        prost(v, m, -w, -h, x, h, 0.06F, kol); prost(v, m, -w, -h, x, -h + 1.4F, 0.08F, jasniej(kol));
        String t = tryb == 2 ? liczba(hp) + "/" + liczba(max) : tryb == 3 ? Math.max(hp > 0 ? 1 : 0, Math.round(ile * 100)) + "%" : null;
        if (t != null) tekst(ps, b, f, Component.literal(t), 0, -2.4F, 0.62F, 0xFFFFFFFF);
        if (Ustawienia.nazwy && !gracz) {
            if (el) tekst(ps, b, f, e.getCustomName(), 0, -11.5F, 0.85F, 0xFFF2C86B);
            else if (mc.crosshairPickEntity == e && !e.hasCustomName()) tekst(ps, b, f, e.getDisplayName(), 0, -10.5F, 0.75F, 0xFFECE6F5);
        }
        ps.popPose();
    }

    private static String liczba(float x) { return x >= 10000 ? Math.round(x / 1000) + "k" : "" + (int) Math.ceil(x); }
    private static int jasniej(int c) { int r = (c >> 16 & 255) + 45, g = (c >> 8 & 255) + 45, b = (c & 255) + 45; return 0xFF000000 | Math.min(255, r) << 16 | Math.min(255, g) << 8 | Math.min(255, b); }

    private static void tekst(PoseStack ps, MultiBufferSource b, Font f, Component t, float x, float y, float s, int kol) {
        ps.pushPose(); ps.translate(x, y, 0.2F); ps.scale(s, s, s); float dx = -f.width(t) / 2F;
        f.drawInBatch(t, dx, 0, kol, true, ps.last().pose(), b, Font.DisplayMode.NORMAL, 0, JASNO); ps.popPose();
    }

    private static void prost(VertexConsumer v, Matrix4f m, float x0, float y0, float x1, float y1, float z, int c) {
        v.addVertex(m, x0, y0, z).setColor(c).setLight(JASNO); v.addVertex(m, x0, y1, z).setColor(c).setLight(JASNO);
        v.addVertex(m, x1, y1, z).setColor(c).setLight(JASNO); v.addVertex(m, x1, y0, z).setColor(c).setLight(JASNO);
    }
    private PaskiHp() {}
}
