package br.erick.paises

/** straight distance through the globe between two places given as longitude and latitude: enough to compare distances */
internal fun chord(a: DoubleArray, b: DoubleArray): Double {
    fun xyz(p: DoubleArray): DoubleArray {
        val lon = Math.toRadians(p[0]); val lat = Math.toRadians(p[1])
        return doubleArrayOf(kotlin.math.cos(lat) * kotlin.math.cos(lon), kotlin.math.cos(lat) * kotlin.math.sin(lon), kotlin.math.sin(lat))
    }
    val u = xyz(a); val v = xyz(b)
    val x = u[0] - v[0]; val y = u[1] - v[1]; val z = u[2] - v[2]
    return kotlin.math.sqrt(x * x + y * y + z * z)
}

/** a short closed way through all [places] (their indexes in visiting order): always the nearest one next, then crossings
 *  are undone by turning stretches around (2-opt). The same places give the same way. */
internal fun roundTrip(places: List<DoubleArray>): IntArray {
    val n = places.size
    val way = IntArray(n) { it }
    if (n < 4) return way
    val dist = Array(n) { i -> DoubleArray(n) { j -> chord(places[i], places[j]) } }
    for (i in 1 until n) {
        var best = i
        for (j in i + 1 until n) if (dist[way[i - 1]][way[j]] < dist[way[i - 1]][way[best]]) best = j
        val t = way[i]; way[i] = way[best]; way[best] = t
    }
    var passes = 0
    var better = true
    while (better && passes++ < 8) {
        better = false
        for (i in 0 until n - 2) for (j in i + 2 until n) {
            val a = way[i]; val b = way[i + 1]; val c = way[j]; val d = way[(j + 1) % n]
            if (a == d) continue
            if (dist[a][c] + dist[b][d] < dist[a][b] + dist[c][d] - 1e-9) {
                var l = i + 1; var r = j
                while (l < r) { val t = way[l]; way[l] = way[r]; way[r] = t; l++; r-- }
                better = true
            }
        }
    }
    return way
}
