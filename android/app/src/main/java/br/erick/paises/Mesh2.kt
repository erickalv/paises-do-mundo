package br.erick.paises

import java.nio.ByteBuffer
import java.nio.ByteOrder
import java.nio.IntBuffer
import java.nio.ShortBuffer
import java.util.concurrent.Executors

/*
 * O desenho de um ano do formato novo, preparado fora da thread de desenho: ao trocar de ano (régua, play) só falta mandar os
 * buffers prontos para a GPU, e os anos vizinhos já ficam feitos antes de chegar neles. Nada aqui usa o OpenGL.
 */

// grade do formato novo (pecas.py): células de CELL centésimos de grau, juntas em ladrilhos de GRID_TILE x GRID_TILE
internal const val CELL = 200
internal const val SHIFT = 37
internal const val GRID_TILE = 10
internal const val COL0 = 91
internal const val ROW0 = 46
internal const val TILES_X = 19
internal const val TILES = TILES_X * 10

private fun tileOf(col: Short, row: Short) = (row + ROW0) / GRID_TILE * TILES_X + (col + COL0) / GRID_TILE

/** as linhas de um ano num nível de detalhe: os lados do ladrilho k vão de [from] k a [from] k+1 */
internal class Lines2Data(val from: IntArray, val buf: ShortBuffer, val size: Int)

/** um ano no formato novo: [pieces] e a forma de cada uma ([owner]), os índices delas por ladrilho e as linhas */
internal class Mesh2Data(val shapes: List<Shape2>, val pieces: IntArray, val owner: IntArray, val from: IntArray, val lines: List<Int>, val dashes: Map<Int, Pair<Float, Boolean>>,
    /** as linhas entre dois Estados do mesmo império */
    val inner: Set<Int>) {
    /** os dois ficam até irem para a GPU */
    var idx: IntBuffer? = null
    var idxSize = 0
    val near = arrayOfNulls<Lines2Data>(2)
}

/** [stencil]: sem ele as formas vão da mais baixa para a mais alta */
internal fun buildMesh2(map: Map2, year: Int, far: Boolean, stencil: Boolean, apart: Boolean): Mesh2Data {
    val shapes = map.shapesAt(year)
    val pool = map.shapes[0].pool
    // a mais alta primeiro; uma peça que duas formas têm fica com a de cima
    val seen = BooleanArray(pool.size)
    val pieces = IntArray(shapes.sumOf { it.pieces.size }); val owner = IntArray(pieces.size)
    val from = IntArray(TILES + 1)
    var n = 0
    for (k in shapes.indices.reversed()) for (p in shapes[k].pieces) if (!seen[p]) {
        seen[p] = true; pieces[n] = p; owner[n++] = k
        from[tileOf(pool.col[p], pool.row[p]) + 1] += pool.corners(p)
    }
    for (t in 0 until TILES) from[t + 1] += from[t]
    val at = from.copyOf(TILES)
    val idx = IntArray(from[TILES])
    for (j in if (stencil) 0 until n else n - 1 downTo 0) {
        val p = pieces[j]; val t = tileOf(pool.col[p], pool.row[p]); val v = pool.vFrom[p]
        var o = at[t]
        for (i in pool.tFrom[p] until pool.tFrom[p + 1]) idx[o++] = v + (pool.tri[i].toInt() and 0xFFFF)
        at[t] = o
    }
    val lines = (0 until map.lines.size).filter { map.lines.inYear(it, year) }
    val data = Mesh2Data(shapes, pieces.copyOf(n), owner.copyOf(n), from, lines, map.lines.dashStarts(lines.filter { map.lines.isLoose(it) }),
        innerLines(map, year, shapes, pieces, owner, n, lines, apart))
    data.idx = ByteBuffer.allocateDirect(idx.size * 4).order(ByteOrder.nativeOrder()).asIntBuffer().apply { put(idx); position(0) }
    data.idxSize = idx.size
    data.near[if (far) 1 else 0] = linesData(map, data, far)
    return data
}

/** quais das [lines] têm o mesmo império dos dois lados: um ponto de cada lado da linha, e a forma mais alta em cada um */
private fun innerLines(map: Map2, year: Int, shapes: List<Shape2>, pieces: IntArray, owner: IntArray, n: Int, lines: List<Int>, apart: Boolean): Set<Int> {
    val group = map.lineGroups(shapes, year, apart)
    if (group.all { it < 0 }) return emptySet()
    val pool = map.shapes[0].pool
    fun cell(col: Short, row: Short) = row * 1000 + col
    // só as células com algum império; em cada uma as peças seguem da forma mais alta para a mais baixa
    val cells = HashMap<Int, ArrayList<Int>>()
    for (j in 0 until n) if (group[owner[j]] >= 0) cells.getOrPut(cell(pool.col[pieces[j]], pool.row[pieces[j]])) { ArrayList() }
    for (j in 0 until n) cells[cell(pool.col[pieces[j]], pool.row[pieces[j]])]?.add(j)
    val p = DoubleArray(4)
    val out = HashSet<Int>()
    for (l in lines) {
        val here = cells[cell(map.lines.col[l], map.lines.row[l])] ?: continue
        map.lines.sidesOf(l, p)
        fun at(x: Double, y: Double) = here.firstOrNull { pool.contains(pieces[it], x, y) }?.let { group[owner[it]] } ?: -1
        val g = at(p[0], p[1])
        if (g >= 0 && g == at(p[2], p[3])) out += l
    }
    return out
}

/** as linhas do ano: todos os pontos, ou só os que bastam com o globo inteiro na tela ([far]) */
internal fun linesData(map: Map2, m: Mesh2Data, far: Boolean): Lines2Data {
    val l = map.lines
    val from = IntArray(TILES + 1)
    for (i in m.lines) from[tileOf(l.col[i], l.row[i]) + 1] += l.sides(i, far)
    for (t in 0 until TILES) from[t + 1] += from[t]
    val at = from.copyOf(TILES)
    val a = ShortArray(from[TILES] * Lines2.SIDE)
    for (i in m.lines) {
        val t = tileOf(l.col[i], l.row[i])
        l.put(i, far, m.dashes[i], i in m.inner, a, at[t] * Lines2.SIDE)
        at[t] += l.sides(i, far)
    }
    val buf = ByteBuffer.allocateDirect(a.size * 2).order(ByteOrder.nativeOrder()).asShortBuffer().apply { put(a); position(0) }
    return Lines2Data(from, buf, a.size)
}

/** um ano a preparar; [key] é o trecho em que as formas são as mesmas; [current]: é o ano que o lado quer mostrar, não um adiantado */
internal class Mesh2Job(val key: Int, val year: Int, val far: Boolean, val current: Boolean = false)

/**
 * Prepara numa thread própria o que o desenho pede, o mais recente primeiro. Cada lado da tela (são dois ao comparar anos) tem a sua
 * fila: o ano que ele quer mostrar e os próximos. Um pedido novo troca a fila, e o que deixou de ser pedido é largado: a memória
 * guarda só esses poucos anos.
 */
internal class Mesh2Builder(private val build: (Mesh2Job) -> Mesh2Data, private val done: () -> Unit) {
    private val executor = Executors.newSingleThreadExecutor { r -> Thread(r, "anos").apply { isDaemon = true; priority = Thread.NORM_PRIORITY - 1 } }
    private val wanted = arrayOf<List<Mesh2Job>>(emptyList(), emptyList())
    private val ready = HashMap<Int, Mesh2Data>()
    /** o último ano pedido por cada lado que ficou pronto depois de a régua já ter passado dele */
    private val late = arrayOfNulls<Pair<Int, Mesh2Data>>(2)
    private var busy = false
    /** se a preparação falhar, o desenho volta a fazer tudo na hora */
    @Volatile var broken = false
        private set

    @Synchronized fun request(side: Int, jobs: List<Mesh2Job>) {
        // chamado a cada quadro: o mesmo pedido não faz nada
        val have = wanted[side]
        if (jobs.size == have.size && jobs.indices.all { jobs[it].key == have[it].key && jobs[it].far == have[it].far && jobs[it].current == have[it].current }) return
        wanted[side] = jobs
        ready.keys.retainAll((wanted[0] + wanted[1]).mapTo(HashSet()) { it.key })
        if (!busy && next() != null) { busy = true; executor.execute(::drain) }
    }

    /** o que já está pronto para o trecho; quem leva passa a ser o dono */
    @Synchronized fun take(key: Int): Mesh2Data? = ready.remove(key)?.also {
        for (i in wanted.indices) wanted[i] = wanted[i].filter { j -> j.key != key }
    }

    /**
     * Com a régua correndo, nenhum ano fica pronto a tempo de ser o pedido: o último terminado é desenhado enquanto isso, para o mapa
     * acompanhar. Devolve o trecho dele.
     */
    @Synchronized fun takeLate(side: Int): Pair<Int, Mesh2Data>? = late[side].also { late[side] = null }

    /** o lado já mostra o ano certo (ou saiu da História): o atrasado não serve mais */
    @Synchronized fun dropLate(side: Int) { late[side] = null }

    /** primeiro o ano que cada lado mostra, depois os próximos */
    private fun next(): Mesh2Job? =
        wanted.flatMap { it }.sortedByDescending { it.current }.firstOrNull { it.key !in ready }

    private fun drain() {
        while (true) {
            var asked = -1   // um lado que pediu este como o ano a mostrar
            val job = synchronized(this) {
                next().also { j -> if (j == null) busy = false else asked = wanted.indices.firstOrNull { side -> wanted[side].any { it.current && it.key == j.key } } ?: -1 }
            } ?: return
            val data = try {
                build(job)
            } catch (e: Throwable) {   // inclusive falta de memória
                android.util.Log.e("Mesh2", "ano não preparado em segundo plano", e)
                broken = true
                synchronized(this) { wanted.fill(emptyList()); ready.clear(); late.fill(null); busy = false }
                done()
                return
            }
            val show = synchronized(this) {
                if (wanted.any { w -> w.any { it.key == job.key } }) {
                    ready[job.key] = data
                    wanted.any { w -> w.any { it.current && it.key == job.key } }
                } else {
                    // largado no meio: se era o ano que um lado mostrava, ainda é melhor que o que está na tela
                    // um lado só: os buffers vão para a GPU uma vez
                    if (asked >= 0) late[asked] = job.key to data
                    asked >= 0
                }
            }
            if (show) done()
        }
    }
}
