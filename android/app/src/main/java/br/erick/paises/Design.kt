package br.erick.paises

/*
 * The design system of the app: the roles of the theme's colours (Themes.kt), the scales of type, space and shape,
 * and the pieces every screen is built from. Screens use these names, not loose numbers or colours.
 */

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardCapitalization
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

// ---------------------------------------------------------------- colour roles
internal val Bg get() = Color(ui.bg)
internal val Surface get() = Color(ui.surf)
internal val Surface2 get() = Color(ui.surf2)
internal val Sheet get() = Color(ui.sheet)
/** the sheet colour without its transparency (a shadow would show through it) */
internal val Solid get() = Color(ui.sheet or 0xFF000000.toInt())
internal val Line get() = Color(ui.line)
internal val Line2 get() = Color(ui.line2)
internal val TextC get() = Color(ui.text)
internal val Muted get() = Color(ui.muted)
internal val Ink get() = Color(ui.ink)
internal val Gold get() = Color(ui.accent)
internal val OnGold get() = Color(ui.onAccent)
internal val Ok get() = Color(if (ui.light) 0xFF2B6B3C else 0xFF7FCB8A)
internal val Warn get() = Color(if (ui.light) 0xFF7A5200 else 0xFFE6B35C)
internal val Err get() = Color(if (ui.light) 0xFFA22C2C else 0xFFF2938A)
/** dims what is behind a modal card */
internal val Scrim = Color(0x99000000)

// ---------------------------------------------------------------- type, space, sizes, shapes
internal object Type {
    val timer = 40.sp
    val year = 34.sp
    val yearLong = 26.sp
    val display = 30.sp
    /** title of a modal card */
    val title = 20.sp
    /** title of a sheet or of the card of a place */
    val heading = 17.sp
    val row = 16.sp
    val body = 15.sp
    val note = 14.sp
    val label = 13.sp
    val caption = 12.sp
    val micro = 11.sp
}

internal object Space { val xs = 4.dp; val s = 8.dp; val m = 12.dp; val l = 16.dp; val xl = 24.dp }

internal object Sizes {
    /** the smallest thing to tap */
    val touch = 44.dp
    val button = 48.dp
    val buttonBig = 56.dp
}

/** cards, sheets and boxes follow the theme's corner; buttons never rounder than 16 */
internal val CardShape get() = RoundedCornerShape(ui.radius.dp)
internal val SheetShape get() = RoundedCornerShape(topStart = ui.radius.dp, topEnd = ui.radius.dp)
internal val ButtonShape get() = RoundedCornerShape(minOf(ui.radius, 16).dp)

// ---------------------------------------------------------------- surfaces
internal fun Modifier.swallow() = this.pointerInput(Unit) { detectTapGestures { } }

/** a floating button: a soft shadow and a solid fill, no outline */
internal fun Modifier.raised(shape: Shape, fill: Color = Solid, height: Dp = 4.dp) = this.shadow(height, shape).clip(shape).background(fill)

/** the surface of a bottom sheet; taps on it do not reach the globe */
internal fun Modifier.sheet() = this.fillMaxWidth().clip(SheetShape).background(Sheet).swallow()

/** a card over the dimmed screen; a tap outside calls [onOutside] */
@Composable
internal fun Modal(align: Alignment, onOutside: () -> Unit = {}, modifier: Modifier = Modifier, content: @Composable ColumnScope.() -> Unit) {
    Box(
        Modifier.fillMaxSize().background(Scrim).clickable(interactionSource = remember { MutableInteractionSource() }, indication = null, onClick = onOutside),
        contentAlignment = align,
    ) {
        Column(
            modifier.widthIn(max = 480.dp).fillMaxWidth().clip(CardShape).background(Solid).swallow(),
            horizontalAlignment = Alignment.CenterHorizontally, content = content,
        )
    }
}

/** a card holding related rows */
@Composable
internal fun Group(content: @Composable ColumnScope.() -> Unit) {
    Column(Modifier.fillMaxWidth().clip(CardShape).background(Sheet), content = content)
}

/** line between the rows of a [Group], starting where their text does */
@Composable
internal fun RowDivider() = Box(Modifier.fillMaxWidth().padding(start = 68.dp).height(1.dp).background(Line.copy(alpha = .6f)))

// ---------------------------------------------------------------- headers
/** a round button with only an icon; [label] is what a screen reader says */
@Composable
internal fun IconAction(label: String, onClick: () -> Unit, size: Dp = 18.dp, tint: Color = Ink, icon: (Float) -> Path) {
    Box(
        Modifier.size(Sizes.touch).clip(CircleShape).clickable(role = Role.Button, onClick = onClick).semantics { contentDescription = label },
        contentAlignment = Alignment.Center,
    ) { Ico(size, tint) { icon(it) } }
}

/** title of a whole page, with "back" above it on inner pages */
@Composable
internal fun PageHeader(title: String, onBack: (() -> Unit)?) {
    if (onBack != null) Box(Modifier.padding(start = Space.s, top = Space.s)) { IconAction("Voltar", onBack, 22.dp, TextC) { chevron(it, false) } }
    Text(title, color = TextC, fontSize = Type.display, fontWeight = FontWeight.Bold,
        modifier = Modifier.padding(start = Space.xl, end = Space.xl, top = if (onBack == null) 36.dp else Space.xs, bottom = Space.l))
}

/** title of a bottom sheet, with its "close" and whatever else goes before it */
@Composable
internal fun SheetHeader(title: String, onClose: () -> Unit, extra: @Composable RowScope.() -> Unit = {}) {
    Row(Modifier.fillMaxWidth().heightIn(min = Sizes.touch), verticalAlignment = Alignment.CenterVertically) {
        Text(title, color = TextC, fontSize = Type.heading, fontWeight = FontWeight.Bold, modifier = Modifier.weight(1f))
        extra()
        Spacer(Modifier.width(Space.xs))
        IconAction("Fechar", onClose) { close(it) }
    }
}

// ---------------------------------------------------------------- buttons and fields
/** a small tonal button, next to a title */
@Composable
internal fun SmallButton(text: String, modifier: Modifier = Modifier, onClick: () -> Unit) {
    Box(modifier.heightIn(min = Sizes.touch).clip(ButtonShape).background(Surface2).clickable(role = Role.Button, onClick = onClick).padding(horizontal = Space.m), contentAlignment = Alignment.Center) {
        Text(text, color = TextC, fontSize = Type.label, fontWeight = FontWeight.SemiBold)
    }
}

/** a full button: [primary] is the one main action of the screen or card */
@Composable
internal fun ActionButton(
    text: String, primary: Boolean, modifier: Modifier = Modifier, enabled: Boolean = true, height: Dp = Sizes.button,
    icon: (@Composable () -> Unit)? = null, onClick: () -> Unit,
) {
    val alpha = if (enabled) 1f else .45f
    val base = if (primary) modifier.height(height).raised(ButtonShape, Gold.copy(alpha = alpha), if (enabled) 4.dp else 0.dp)
    else modifier.height(height).clip(ButtonShape).background(Surface2)
    Row(base.clickable(enabled = enabled, role = Role.Button, onClick = onClick), horizontalArrangement = Arrangement.Center, verticalAlignment = Alignment.CenterVertically) {
        if (icon != null) { icon(); Spacer(Modifier.width(10.dp)) }
        Text(text, color = (if (primary) OnGold else TextC).copy(alpha = alpha), fontSize = Type.row, fontWeight = if (primary) FontWeight.Bold else FontWeight.SemiBold, maxLines = 1, overflow = TextOverflow.Ellipsis)
    }
}

/** a box to write a comment in */
@Composable
internal fun TextArea(value: String, onValueChange: (String) -> Unit, hint: String, modifier: Modifier, field: Modifier = Modifier) {
    Box(modifier.clip(ButtonShape).background(Surface).padding(10.dp)) {
        BasicTextField(
            value = value, onValueChange = onValueChange,
            textStyle = TextStyle(color = TextC, fontSize = Type.body),
            cursorBrush = SolidColor(Gold),
            keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.Sentences),
            modifier = field.fillMaxSize(),
            decorationBox = { input ->
                Box(Modifier.fillMaxSize()) {
                    if (value.isEmpty()) Text(hint, color = Muted, fontSize = Type.body)
                    input()
                }
            },
        )
    }
}
