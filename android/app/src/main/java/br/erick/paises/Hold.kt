package br.erick.paises

import androidx.compose.foundation.LocalIndication
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.ui.Modifier
import androidx.compose.ui.semantics.Role
import kotlinx.coroutines.delay

/** a button that steps once on a tap and goes on stepping while held, faster the longer it is held. It is still an ordinary
 *  button (keyboard, screen reader, touch feedback). [step] gets the time until the next one while repeating, null for a tap */
@Composable
internal fun Modifier.holdRepeat(enabled: Boolean = true, step: (pause: Long?) -> Unit): Modifier {
    val source = remember { MutableInteractionSource() }
    val pressed by source.collectIsPressedAsState()
    val current by rememberUpdatedState(step)
    // the hold already stepped: letting go is not one more tap
    val repeated = remember { mutableStateOf(false) }
    LaunchedEffect(pressed, enabled) {
        if (!pressed) { repeated.value = false; return@LaunchedEffect }
        if (!enabled) return@LaunchedEffect
        delay(450)
        var k = 0
        while (true) {
            val pause = if (k < 4) 500L else if (k < 14) 280L else 140L
            repeated.value = true
            current(pause); k++
            delay(pause)
        }
    }
    return clickable(interactionSource = source, indication = LocalIndication.current, enabled = enabled, role = Role.Button) {
        if (!repeated.value) current(null)
    }
}
