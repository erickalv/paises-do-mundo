package br.erick.paises

import android.content.Context
import java.io.DataInputStream
import java.io.FileNotFoundException

/**
 * Formato novo do mapa da História ("PDM2", ver tools/formato2/pack2.py): formas próprias com validade em anos,
 * em vez das províncias de hoje. Chave de compatibilidade: sem o asset "hist2.bin" o app segue no formato atual.
 * Ainda não é usado pelo desenho.
 */
class Shape2(
    val y0: Int, val y1: Int, val certainty: Int, val name: String,
    /** polígonos; cada um com anéis (o primeiro é o contorno, os demais furos) de pares lon, lat em 1/100 de grau */
    val polygons: List<List<ShortArray>>,
)

object Shapes2 {
    const val ASSET = "hist2.bin"
    private const val MAGIC = 0x50444D32 // "PDM2"

    /** null quando o asset não existe (formato atual) */
    fun load(context: Context): List<Shape2>? {
        val stream = try {
            context.assets.open(ASSET)
        } catch (e: FileNotFoundException) {
            return null
        }
        return DataInputStream(stream.buffered()).use { read(it) }
    }

    fun read(input: DataInputStream): List<Shape2> {
        require(input.readInt() == MAGIC) { "$ASSET: cabeçalho inválido" }
        return List(input.readInt()) {
            val y0 = input.readShort().toInt()
            val y1 = input.readShort().toInt()
            val certainty = input.readUnsignedByte()
            val name = ByteArray(input.readUnsignedShort()).also { input.readFully(it) }.toString(Charsets.UTF_8)
            val polygons = List(input.readUnsignedShort()) {
                List(input.readUnsignedShort()) {
                    val values = input.readInt() * 2
                    ShortArray(values) { input.readShort() }
                }
            }
            Shape2(y0, y1, certainty, name, polygons)
        }
    }
}
