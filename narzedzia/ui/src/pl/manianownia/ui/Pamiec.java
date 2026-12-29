package pl.manianownia.ui;

/** Dla dziennika lagow (kubejs/server_scripts/logi.js): KubeJS nie wpuszcza skryptow do java.lang.Runtime. Dziala tez na serwerze. */
public final class Pamiec {
    public static String opis() { Runtime r = Runtime.getRuntime(); long m = 1048576; return (r.totalMemory() - r.freeMemory()) / m + " z " + r.maxMemory() / m + " MB"; }
    private Pamiec() {}
}
