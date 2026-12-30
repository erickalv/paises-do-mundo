package br.erick.paises

/*
 * The first time the History tab opens: three short notices on the ruler, the touch and the layers.
 */

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

internal val TIPS = listOf(
    "A régua do tempo" to "Arraste a régua de baixo para mudar de ano. As setas passam um passo de cada vez (segure para ir mais rápido) e o botão dourado passa os anos sozinho.",
    "Toque no mapa" to "Toque num território para ver o nome, o governo e a quem ele pertencia. Para limpar, toque no mar.",
    "Camadas" to "O botão Camadas, na lateral, liga e desliga nomes, cidades, eventos, líderes e outras informações.",
)

@Composable
internal fun TipCard(model: AppModel) {
    val step = model.tipStep
    val (title, text) = TIPS.getOrNull(step) ?: return
    val last = step == TIPS.lastIndex
    Modal(Alignment.Center, modifier = Modifier.padding(Space.xl)) {
        Column(Modifier.fillMaxWidth().padding(start = 20.dp, end = 20.dp, top = 24.dp, bottom = 18.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            Column(Modifier.semantics(mergeDescendants = true) { liveRegion = LiveRegionMode.Polite }, horizontalAlignment = Alignment.CenterHorizontally) {
                Text("Dica ${step + 1} de ${TIPS.size}", color = Muted, fontSize = Type.caption)
                Text(title, color = TextC, fontSize = Type.title, fontWeight = FontWeight.Bold, modifier = Modifier.padding(top = Space.xs).semantics { heading() })
                Spacer(Modifier.height(Space.s))
                Text(text, color = TextC, fontSize = Type.body, lineHeight = 22.sp, textAlign = TextAlign.Center)
            }
            Spacer(Modifier.height(20.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                if (!last) ActionButton("Pular", primary = false, modifier = Modifier.weight(1f)) { model.closeTips() }
                ActionButton(if (last) "Entendi" else "Próxima", primary = true, modifier = Modifier.weight(1f)) { model.nextTip() }
            }
        }
    }
}
