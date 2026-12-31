package br.erick.paises

import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue

/** A look of the whole app: screens, buttons and globe. Colours are ARGB ints (the globe and the Canvas use them as they are). */
class Theme(
    val id: String, val name: String,
    /** light background: the status bar needs dark icons */
    val light: Boolean,
    // screens and buttons
    val bg: Int, val sheet: Int, val surf: Int, val surf2: Int, val line: Int, val line2: Int,
    val text: Int, val muted: Int, val ink: Int, val accent: Int, val onAccent: Int, val radius: Int,
    // globe: sea (lit side and edge), graticule, land colours by territory, land without its own colour,
    // not selected / no information, outside the chosen filter, tapped and found, ruled by the tapped one
    val sea0: Int, val sea1: Int, val grid: Int, val land: IntArray, val neutral: Int, val dim: Int, val lo: Int,
    // (yellow and orange belong to these two only: no colour of [land], [cats] or the rest may look like them; tools/temas/confere_cores.py checks it)
    val pick: Int, val sub: Int,
    val border: Int, val glow: Int, val rim: Int, val shade: Float,
    // names written on the globe, and the halo around them
    val label: Int, val labelSub: Int, val halo: Int, val event: Int,
    /** satellite photo under the land (asset name), and how opaque the colour fills over it are */
    val photo: String? = null, val fillAlpha: Float = 1f,
    /** colours of the categories chosen in "Cores": 8 that stay apart from each other, none like [pick] */
    val cats: IntArray,
)

private fun c(v: Long) = v.toInt()
private fun cs(vararg v: Long) = IntArray(v.size) { v[it].toInt() }

val THEMES: List<Theme> = listOf(
    Theme(
        "atlas", "Atlas", light = true,
        bg = c(0xFFEEF1F4), sheet = c(0xFFFFFFFF), surf = c(0xFFF1F4F7), surf2 = c(0xFFDBE6F2), line = c(0xFFD3DBE3), line2 = c(0xFF9FB2C7),
        text = c(0xFF1B2430), muted = c(0xFF55616F), ink = c(0xFF33404F), accent = c(0xFF1F5FA8), onAccent = c(0xFFFFFFFF), radius = 16,
        sea0 = c(0xFFC8E4F2), sea1 = c(0xFFAED3E8), grid = c(0x80FFFFFF),
        land = cs(0xFFF4B6A6, 0xFFCBE3A4, 0xFF93B5EA, 0xFFC4BDEA, 0xFFA9DCC9, 0xFFF3C3DC, 0xFFD6C3B8, 0xFFDD9CC4),
        neutral = c(0xFFE4E2DA), dim = c(0xFFB9B7B0), lo = c(0xFFCFCCC4), pick = c(0xFFFFA200), sub = c(0xFFFFD02B),
        border = c(0x8C6D6A75), glow = c(0xFF8FB6D8), rim = c(0xFF8FB6D8), shade = 0.4f,
        cats = cs(0xFF5CB8A7, 0xFFE8735C, 0xFF5A93D6, 0xFF9B82D4, 0xFF86BE5F, 0xFFDB74B0, 0xFF4FC0DB, 0xFFB98360),
        label = c(0xFF1B2430), labelSub = c(0xFF4A4856), halo = c(0xD9FFFFFF), event = c(0xFF6B3A12),
    ),
    Theme(
        "oceano", "Oceano", light = false,
        bg = c(0xFF06262C), sheet = c(0xFF0B3A42), surf = c(0xFF124B54), surf2 = c(0xFF1B6570), line = c(0xFF2A6670), line2 = c(0xFF4B939D),
        text = c(0xFFEEF7F5), muted = c(0xFFA9CBC9), ink = c(0xFFD5EBE9), accent = c(0xFFF2B84B), onAccent = c(0xFF221602), radius = 14,
        sea0 = c(0xFF125A68), sea1 = c(0xFF0A404B), grid = c(0x267FD6D0),
        land = cs(0xFF9C94D8, 0xFFD98B6C, 0xFFC2D3A0, 0xFFE9C6E0, 0xFF79B4E0, 0xFFB7C9C2, 0xFFCF7F74, 0xFFA9B77A),
        neutral = c(0xFF8FAAA6), dim = c(0xFF33555A), lo = c(0xFF5F7F80), pick = c(0xFFFFAA14), sub = c(0xFFFFD91A),
        border = c(0x8006262C), glow = c(0xFF35C3C0), rim = c(0xFF7FE3DC), shade = 0.7f,
        cats = cs(0xFFF2845C, 0xFF7FD6D0, 0xFFC2E07A, 0xFFE77FA8, 0xFF8FB8F2, 0xFFC79BE8, 0xFFEADFBD, 0xFFB9774C),
        label = c(0xFF10262A), labelSub = c(0xFF2D4449), halo = c(0xD9FFF6E4), event = c(0xFF5A2E0C),
    ),
    Theme(
        "satelite", "Satélite", light = false,
        bg = c(0xFF000000), sheet = c(0xE6101418), surf = c(0xFF1C2228), surf2 = c(0xFF2E3842), line = c(0xFF38424C), line2 = c(0xFF5B6875),
        text = c(0xFFFFFFFF), muted = c(0xFFC3CCD4), ink = c(0xFFE6EBEF), accent = c(0xFF6FD3FF), onAccent = c(0xFF00131C), radius = 24,
        sea0 = c(0xFF0A2647), sea1 = c(0xFF061A33), grid = c(0x00000000),
        land = cs(0x80E8A08C, 0x808FCB6E, 0x806FB2F0, 0x80AB9EE0, 0x8074CDB0, 0x80EA98C8, 0x80A9B4BE, 0x80E0D2F0),
        neutral = c(0x00D8DCE0), dim = c(0x99000000), lo = c(0x80000000), pick = c(0xFFFF7000), sub = c(0xF2FFFF00),
        border = c(0x73FFFFFF), glow = c(0xFF4F9DFF), rim = c(0xFFA8D4FF), shade = 0.6f,
        cats = cs(0x8CFF3048, 0x8C4FD8FF, 0x8C8CFF6B, 0x8CC58CFF, 0x8CFF7ACB, 0x8C5A9BFF, 0x8C3EF0C0, 0x8CB8885A),
        label = c(0xFFFFFFFF), labelSub = c(0xFFDBE3EA), halo = c(0xD9000000), event = c(0xFFF6D9B8),
        photo = "earth.jpg", fillAlpha = 0.5f,
    ),
    Theme(
        "marinho", "Marinho", light = true,
        bg = c(0xFFF3F5F8), sheet = c(0xFFFFFFFF), surf = c(0xFFEAEEF4), surf2 = c(0xFFD3DDEA), line = c(0xFFC6CEDB), line2 = c(0xFF8FA0BA),
        text = c(0xFF0F1E33), muted = c(0xFF4A5970), ink = c(0xFF26364F), accent = c(0xFF14467C), onAccent = c(0xFFFFFFFF), radius = 8,
        sea0 = c(0xFF254A75), sea1 = c(0xFF1A3354), grid = c(0x249FB6D4),
        land = cs(0xFFD9DEE6, 0xFFA9BBD1, 0xFF8EA6C2, 0xFFC2B8A3, 0xFF9DB4A8, 0xFFB9ADC0, 0xFFCBD3C0, 0xFF7F9AB8),
        neutral = c(0xFFAEB9C9), dim = c(0xFF4A586E), lo = c(0xFF7D889B), pick = c(0xFFFF9A1F), sub = c(0xFFFFCB2E),
        border = c(0x801F3A5C), glow = c(0xFF5B7699), rim = c(0xFF14467C), shade = 0.6f,
        cats = cs(0xFF2E8B7F, 0xFFC0563F, 0xFF3D6FB6, 0xFF7A5FB0, 0xFF5E9150, 0xFFB0528F, 0xFF2E9DB8, 0xFF8A6248),
        label = c(0xFF0F1E33), labelSub = c(0xFF33445C), halo = c(0xD9FFFFFF), event = c(0xFF6B3A12),
    ),
    Theme(
        "pergaminho", "Pergaminho", light = true,
        bg = c(0xFFD9C7A0), sheet = c(0xFFEFE2C2), surf = c(0xFFE6D5AE), surf2 = c(0xFFD8C08C), line = c(0xFFA98D61), line2 = c(0xFF7C6A45),
        text = c(0xFF33240F), muted = c(0xFF604C2B), ink = c(0xFF46331A), accent = c(0xFF8C2F1B), onAccent = c(0xFFF8EFD8), radius = 5,
        sea0 = c(0xFFD6CEAE), sea1 = c(0xFFC5BC98), grid = c(0x407C6A45),
        land = cs(0xFFD99A76, 0xFFA9AE72, 0xFF8FA6C4, 0xFFA98F9F, 0xFF8FAE96, 0xFFC97F6A, 0xFFC9B3A6, 0xFFB59AC8),
        neutral = c(0xFFE4D6AE), dim = c(0xFFB0A27E), lo = c(0xFFC4B48E), pick = c(0xFFFFB81A), sub = c(0xFFFFF000),
        border = c(0x804A3518), glow = c(0xFF6B5230), rim = c(0xFF4A3518), shade = 0.5f,
        cats = cs(0xFF5F8A7A, 0xFFA8402A, 0xFF4E6E8E, 0xFF7E5A7E, 0xFF7A8A3A, 0xFFA85A72, 0xFF4A8A8A, 0xFF7A5232),
        label = c(0xFF2B1D0A), labelSub = c(0xFF4A3518), halo = c(0xCCF0E4C6), event = c(0xFF6B2410),
    ),
)

fun themeById(id: String?): Theme = THEMES.firstOrNull { it.id == id } ?: THEMES[0]

/** the theme in use: screens read it as Compose state, so they redraw when it changes */
var ui by mutableStateOf(THEMES[0])
