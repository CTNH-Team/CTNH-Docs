package ctnh.preview;

import com.google.gson.Gson;
import net.createmod.ponder.foundation.PonderScene;
import net.createmod.ponder.foundation.ui.PonderUI;
import net.minecraft.client.Minecraft;
import net.minecraft.client.Screenshot;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.network.chat.Component;
import net.minecraftforge.api.distmarker.Dist;
import net.minecraftforge.client.event.ScreenEvent;
import net.minecraftforge.eventbus.api.SubscribeEvent;
import net.minecraftforge.fml.common.Mod;
import org.lwjgl.glfw.GLFW;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.IntStream;

@Mod.EventBusSubscriber(value = Dist.CLIENT)
public final class PonderExport {
    @SubscribeEvent
    public static void start(ScreenEvent.KeyPressed.Pre event) {
        String home = System.getProperty("ctnh.ponder.home");
        if (home == null || event.getKeyCode() != GLFW.GLFW_KEY_F8
                || !(event.getScreen() instanceof PonderUI ui) || ui instanceof Capture) return;
        event.setCanceled(true);
        try {
            Minecraft.getInstance().setScreen(new Capture(ui, Path.of(home)));
        } catch (IOException e) {
            notifyPlayer(e.toString());
        }
    }

    private static void notifyPlayer(String message) {
        System.out.println("[Ponder HTML] " + message);
        var player = Minecraft.getInstance().player;
        if (player != null) player.displayClientMessage(Component.literal(message), false);
    }

    private record Metadata(String id, String title, int frames, int[] steps) {}

    private static final class Capture extends PonderUI {
        private final PonderUI original;
        private final Path output;
        private final String template;
        private int frame;

        Capture(PonderUI original, Path home) throws IOException {
            super(new ArrayList<>(List.of(original.getActiveScene())));
            this.original = original;
            template = Files.readString(home.resolve("player.html"));
            var dir = Files.createDirectories(home.resolve("exports"));
            output = Files.createTempDirectory(dir, getActiveScene().getId().toString()
                    .replaceAll("[^a-zA-Z0-9_-]", "_") + "-");
            getActiveScene().begin();
        }

        // PNG encoding can take longer than 50 ms. Advance only after a rendered frame.
        @Override public void tick() {}
        @Override public boolean isComfyReadingEnabled() { return false; }
        @Override public boolean mouseClicked(double x, double y, int button) { return true; }
        @Override public boolean mouseScrolled(double x, double y, double delta) { return true; }
        @Override public boolean keyPressed(int key, int scan, int mods) {
            if (key == GLFW.GLFW_KEY_ESCAPE) finish("Cancelled: " + output);
            return true;
        }

        @Override
        public void render(GuiGraphics graphics, int x, int y, float partial) {
            PonderScene scene = getActiveScene();
            int before = scene.getCurrentTime();
            super.tick();
            super.render(graphics, -100, -100, 1f);
            graphics.flush();
            if (scene.getCurrentTime() == before && before < scene.getTotalTime() && !scene.isFinished()) {
                finish("Scene paused. Close UI details before exporting.");
                return;
            }
            try (var image = Screenshot.takeScreenshot(minecraft.getMainRenderTarget())) {
                image.writeToFile(output.resolve(frame++ + ".png"));
                if (scene.isFinished() || scene.getCurrentTime() >= scene.getTotalTime()) {
                    int[] steps = IntStream.range(0, scene.getKeyframeCount())
                            .map(scene::getKeyframeTime).toArray();
                    var data = new Metadata(scene.getId().toString(), scene.getTitle(), frame, steps);
                    String html = template.replace("/*METADATA*/null", new Gson().toJson(data));
                    finish("Saved: " + Files.writeString(output.resolve("index.html"), html));
                }
            } catch (IOException | RuntimeException e) {
                finish("Failed: " + e);
            }
        }

        private void finish(String message) {
            minecraft.setScreen(original);
            notifyPlayer(message);
        }
    }
}
