package br.erick.paises

import android.content.Context
import java.io.DataInputStream
import java.io.FileNotFoundException

/**
 * Formato novo do mapa da História (teste, "PDMU", ver tools/formato2/pack-tri.mjs): formas próprias com validade
 * em anos, em vez das províncias de hoje. Sem o asset "hist2.bin" o app segue no formato atual.
 */
class Shape2(
    val y0: Int, val y1: Int, val certainty: Int, val rgb: FloatArray, val name: String,
    /** triângulos prontos: pares lon, lat em 1/100 de grau */
    val triangles: ShortArray,
    /** lados do contorno confirmados por outra fonte ou pela costa: dois pontos (lon, lat) cada */
    val firm: ShortArray,
    /** lados incertos, no mesmo formato e na ordem do contorno (o tracejado segue de um para o outro) */
    val loose: ShortArray,
)

object Shapes2 {
    const val ASSET = "hist2.bin"
    private const val MAGIC = 0x50444D55 // "PDMU"

    /** null quando o asset não existe (formato atual) */
    fun load(context: Context): List<Shape2>? {
        val stream = try {
            context.assets.open(ASSET)
        } catch (e: FileNotFoundException) {
            return null
        }
        return DataInputStream(stream.buffered(1 shl 16)).use { read(it) }
    }

    private fun shorts(input: DataInputStream, n: Int): ShortArray {
        val b = ByteArray(n * 2)
        input.readFully(b)
        val out = ShortArray(n)
        java.nio.ByteBuffer.wrap(b).asShortBuffer().get(out)
        return out
    }

    private fun read(input: DataInputStream): List<Shape2> {
        require(input.readInt() == MAGIC) { "$ASSET: cabeçalho inválido" }
        return List(input.readInt()) {
            val y0 = input.readShort().toInt()
            val y1 = input.readShort().toInt()
            val certainty = input.readUnsignedByte()
            val rgb = FloatArray(3) { input.readUnsignedByte() / 255f }
            val name = ByteArray(input.readUnsignedShort()).also { input.readFully(it) }.toString(Charsets.UTF_8)
            val triangles = shorts(input, input.readInt() * 2)
            val firm = shorts(input, input.readInt() * 2)
            val loose = shorts(input, input.readInt() * 2)
            Shape2(y0, y1, certainty, rgb, name, triangles, firm, loose)
        }
    }
}
