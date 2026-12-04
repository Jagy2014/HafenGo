package hearthborn.launcher;

import java.io.*;
import java.net.URL;
import java.net.URLClassLoader;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.HexFormat;
import java.util.Locale;
import java.util.Properties;
import java.util.jar.JarFile;

/** Stable entry point in the native application. Updated launcher code runs with the bundled JVM. */
public final class LauncherBootstrap {
    static final String MANIFEST = "hearthborn-launcher-update.properties";
    static final String ASSET = "hearthborn-launcher.jar";
    private static final String ENTRY = "hearthborn.launcher.Launcher";
    private static final long MAX_SIZE = 16L * 1024 * 1024;

    private record Release(String version, String tag, String sha256, long size) {
        static Release parse(Properties values) {
            String version = Updater.launcherVersion(values.getProperty("version"));
            String tag = values.getProperty("tag");
            String sha = values.getProperty("sha256", "");
            long size = Long.parseLong(values.getProperty("size", "0"));
            Updater.token(tag);
            if (!"1".equals(values.getProperty("format")) || !ASSET.equals(values.getProperty("asset"))
                    || version == null || !sha.matches("[a-fA-F0-9]{64}") || size <= 0 || size > MAX_SIZE)
                throw new IllegalArgumentException("Invalid launcher update manifest");
            return new Release(version, tag, sha.toLowerCase(Locale.ROOT), size);
        }

        Path file(Path directory) { return directory.resolve(version + "-" + sha256 + ".jar"); }
    }

    private record Cached(Release release, Path jar) {}

    static Path select(Updater updater, Path home, String bundledVersion) {
        if (Updater.launcherVersion(bundledVersion) == null) return null;
        String scope = HexFormat.of().formatHex(Updater.digest().digest(
            updater.launcherPage().toString().getBytes(StandardCharsets.UTF_8)));
        Path directory = home.resolve("launcher-updates").resolve(scope);
        Path record = directory.resolve("current.properties");
        Cached cached = readCached(directory, record, bundledVersion);
        try {
            Properties values = updater.manifest(MANIFEST, 3000, 4000);
            Release release = Release.parse(values);
            try (Updater.Lock lock = updater.lock()) {
                cached = readCached(directory, record, bundledVersion);
                String current = cached == null ? bundledVersion : cached.release.version;
                if (Updater.newerLauncher(release.version, current))
                    return install(updater, release, values, directory, record);
            }
        } catch (IOException | IllegalArgumentException | SecurityException unavailable) {
            // The bundled or last verified launcher can still start offline.
        }
        return cached == null ? null : cached.jar;
    }

    private static Cached readCached(Path directory, Path record, String bundledVersion) {
        if (!Files.isRegularFile(record, LinkOption.NOFOLLOW_LINKS)) return null;
        Properties values = new Properties();
        try (Reader reader = Files.newBufferedReader(record)) {
            values.load(reader);
            Release release = Release.parse(values);
            if (!Updater.newerLauncher(release.version, bundledVersion)) return null;
            Path jar = release.file(directory);
            return valid(jar, release) ? new Cached(release, jar) : null;
        } catch (IOException | IllegalArgumentException | SecurityException unavailable) {
            return null;
        }
    }

    private static Path install(Updater updater, Release release, Properties values,
                                Path directory, Path record) throws IOException {
        Files.createDirectories(directory);
        Path jar = release.file(directory);
        if (!valid(jar, release)) {
            Path staged = Files.createTempFile(directory, ".launcher-", ".tmp");
            try {
                updater.downloadAsset(release.tag, ASSET, release.size, release.sha256, staged, (done, total) -> {});
                if (!valid(staged, release)) throw new IOException("Launcher bundle does not match the manifest");
                Updater.atomicMove(staged, jar);
            } finally { Files.deleteIfExists(staged); }
        }
        Path pointer = Files.createTempFile(directory, ".current-", ".tmp");
        try {
            try (Writer writer = Files.newBufferedWriter(pointer)) { values.store(writer, "Verified launcher update"); }
            Updater.atomicMove(pointer, record);
        } finally { Files.deleteIfExists(pointer); }
        return jar;
    }

    private static boolean valid(Path path, Release release) throws IOException {
        if (!Files.isRegularFile(path, LinkOption.NOFOLLOW_LINKS) || Files.size(path) != release.size) return false;
        try (InputStream input = Files.newInputStream(path)) {
            if (!HexFormat.of().formatHex(Updater.digest().digest(input.readNBytes((int) MAX_SIZE + 1))).equals(release.sha256))
                return false;
        }
        try (JarFile jar = new JarFile(path.toFile())) {
            var config = jar.getJarEntry("launcher.properties");
            if (config == null || jar.getJarEntry("hearthborn/launcher/Launcher.class") == null) return false;
            Properties properties = new Properties();
            try (InputStream input = jar.getInputStream(config)) { properties.load(input); }
            return release.version.equals(properties.getProperty("version"));
        } catch (IOException | IllegalArgumentException invalid) {
            return false;
        }
    }

    static boolean startUpdated(Path update, String[] args) {
        if (update == null) return false;
        ClassLoader loader;
        java.lang.reflect.Method entry;
        try {
            loader = new URLClassLoader(new URL[]{update.toUri().toURL()}, ClassLoader.getPlatformClassLoader());
            entry = Class.forName(ENTRY, false, loader).getMethod("main", String[].class);
        } catch (Exception | LinkageError incompatible) {
            return false;
        }
        Thread thread = Thread.currentThread();
        ClassLoader previous = thread.getContextClassLoader();
        thread.setContextClassLoader(loader);
        try {
            entry.invoke(null, (Object) args);
            return true;
        } catch (ReflectiveOperationException | LinkageError incompatible) {
            thread.setContextClassLoader(previous);
            return false;
        }
    }

    public static void main(String[] args) {
        try {
            var startup = Launcher.startup(args);
            if (startUpdated(select(startup.updater(), startup.home(), Launcher.version()), args)) return;
        } catch (IOException | IllegalArgumentException | SecurityException unavailable) {
            // The bundled launcher handles startup errors with its existing dialog.
        }
        Launcher.main(args);
    }
}
