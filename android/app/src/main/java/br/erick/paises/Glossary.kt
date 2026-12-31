package br.erick.paises

/*
 * Short explanations, kept in the app (no internet), of the terms that the card of a place uses.
 * The keys are the base categories of the "Categorias" sheet (kindBase, sysBase) and the religions of religion.json.
 */

import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.semantics.stateDescription
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

/** forms of state and kinds of dependency */
internal val FORM_TERMS = mapOf(
    "Povos, tribos e chefias" to "Sociedades organizadas em aldeias, clãs ou chefes locais, sem um Estado centralizado sobre todo o território.",
    "Reino" to "Estado governado por um rei ou rainha, em geral com o trono passado dentro da família.",
    "Colônia" to "Território ocupado e governado por uma potência de fora, sem governo soberano próprio.",
    "República" to "Estado sem monarca: o chefe é eleito ou escolhido, ao menos em princípio, por um tempo limitado.",
    "Estado independente" to "Estado que governa a si mesmo, sem obedecer a outro.",
    "Território ocupado" to "Terra controlada por forças de outro país, sem que a posse tenha sido reconhecida.",
    "Em disputa ou em guerra" to "Mais de um lado reivindica ou combate pelo território.",
    "Império" to "Estado que reúne muitos povos ou reinos sob um mesmo soberano.",
    "Território dependente" to "Terra ligada a um país sem fazer parte plena dele nem ser independente.",
    "Monarquia" to "Estado com um monarca, ou um conjunto de terras sob a mesma casa reinante.",
    "Principado" to "Território governado por um príncipe, independente ou sob um soberano maior.",
    "Ducado" to "Território governado por um duque, quase sempre sob um rei ou imperador.",
    "Sultanato" to "Estado muçulmano governado por um sultão.",
    "Protetorado" to "Mantém governo próprio, mas outra potência cuida da defesa e das relações exteriores e manda no que importa.",
    "Estado vassalo ou fantoche" to "Tem governo próprio, mas obedece ou paga tributo a um Estado mais forte.",
    "Mandato ou administração externa" to "Território entregue a outro país ou a um órgão internacional para administrar.",
    "Emirado" to "Território governado por um emir, chefe ou príncipe muçulmano.",
    "Canato" to "Estado governado por um cã, comum entre povos da estepe da Ásia.",
    "Província ou região autônoma" to "Parte de um país ou império, com administração própria.",
    "Estado religioso" to "Governado por uma autoridade religiosa ou por uma ordem da Igreja.",
    "Condado" to "Território governado por um conde.",
    "Confederação ou federação" to "União de Estados ou povos que mantêm parte do seu próprio governo.",
    "Território sem governo" to "Terra que nenhum Estado governa de fato.",
    "Califado" to "Estado muçulmano cujo chefe, o califa, se apresenta como sucessor de Maomé na liderança dos fiéis.",
    "Marquesado" to "Território governado por um marquês, muitas vezes numa fronteira.",
    "Senhorio" to "Terra sob a autoridade de um senhor local.",
    "Cidade-Estado" to "Uma cidade, com as terras em volta, que governa a si mesma.",
    "Governo de fato ou provisório" to "Quem manda na prática, sem um governo definitivo ou plenamente reconhecido.",
    "Imamato" to "Estado muçulmano governado por um imã, líder religioso e político.",
    "Governo rebelde ou rival" to "Governo que disputa o poder com o governo estabelecido.",
    "Sem reconhecimento pleno" to "Funciona como Estado, mas muitos países não o reconhecem.",
)

/** systems of government */
internal val SYSTEM_TERMS = mapOf(
    "Democracia presidencialista" to "Um presidente eleito chefia o Estado e o governo.",
    "Democracia parlamentarista" to "O governo depende da maioria do parlamento; o presidente tem papel menor.",
    "Monarquia parlamentarista" to "Há um rei ou rainha, mas quem governa é um primeiro-ministro apoiado pelo parlamento.",
    "Monarquia constitucional" to "O monarca governa dentro dos limites de uma constituição.",
    "Monarquia absoluta" to "O monarca concentra o poder, sem constituição ou parlamento que o limite.",
    "Regime personalista" to "O poder se concentra numa pessoa, acima das instituições.",
    "Ditadura militar" to "As Forças Armadas, ou um chefe militar, governam sem eleições livres.",
    "Ditadura fascista" to "Ditadura nacionalista, de partido único e culto ao líder, que persegue opositores.",
    "Regime de partido dominante" to "Há outros partidos, mas um só controla o poder e as eleições não são equilibradas.",
    "Partido único comunista" to "Só o partido comunista governa; não há oposição legal.",
    "Partido único" to "Só um partido é permitido no poder.",
    "Governo provisório" to "Governo de transição, até que se defina o definitivo.",
    "Oligarquia" to "Um grupo pequeno de famílias ou pessoas poderosas controla o governo.",
    "Fragmentado entre senhores da guerra" to "Chefes armados dominam partes diferentes do país.",
    "Sob ocupação estrangeira" to "Forças de outro país controlam o governo.",
    "Democracia direta e diretorial" to "Os cidadãos votam muitas decisões e o governo é um conselho, sem um único chefe.",
)

internal val RELIGION_TERMS = mapOf(
    "Religiões tradicionais" to "Crenças próprias de cada povo, em geral passadas de boca em boca, com espíritos, deuses e antepassados.",
    "Cristianismo católico" to "Ramo do cristianismo que reconhece o papa, de Roma, como chefe da Igreja.",
    "Cristianismo ortodoxo" to "Ramo do cristianismo do Oriente, com patriarcas e sem papa.",
    "Cristianismo ortodoxo oriental" to "Igrejas antigas, como a copta, a etíope e a armênia, separadas das demais desde o século V.",
    "Cristianismo protestante" to "Ramo do cristianismo surgido da Reforma do século XVI, que não reconhece o papa.",
    "Cristianismo (vários ramos)" to "Há cristãos de diferentes igrejas, sem uma só predominante.",
    "Islã sunita" to "O maior ramo do islã; segue a tradição (suna) do profeta Maomé.",
    "Islã xiita" to "Ramo do islã que vê em Ali, genro de Maomé, e em seus descendentes os líderes legítimos.",
    "Islã ibadita" to "Ramo antigo do islã, distinto de sunitas e xiitas, presente sobretudo em Omã.",
    "Budismo" to "Caminho ensinado por Buda para se libertar do sofrimento.",
    "Hinduísmo" to "Conjunto de tradições da Índia, com muitos deuses e textos sagrados como os Vedas.",
    "Religiões chinesas (confucionismo, taoismo e budismo)" to "Prática em que ensinamentos de Confúcio, do Tao e de Buda convivem.",
    "Confucionismo" to "Ensinamentos de Confúcio sobre ética, família e governo.",
    "Xintoísmo e budismo" to "No Japão, o culto aos kami convive com o budismo.",
    "Hinduísmo e budismo" to "As duas tradições convivem no mesmo Estado.",
    "Sikhismo" to "Religião de um só Deus, fundada no Punjab pelo guru Nanak.",
    "Judaísmo" to "A religião do povo judeu, baseada na Torá.",
    "Ateísmo de Estado" to "O Estado promove o ateísmo e restringe as religiões.",
)

/** the explanation of the value of a row of the card ("Forma de Estado", "Sistema de governo" or "Religião") */
internal fun termHelp(label: String, value: String): String? = when (label) {
    "Forma de Estado" -> FORM_TERMS[kindBase(value)]
    "Sistema de governo" -> SYSTEM_TERMS[sysBase(value)]
    "Religião" -> RELIGION_TERMS[value]
    else -> null
}

/** label and value of the card of a place; a value with an explanation opens it under the row */
@Composable
internal fun TermRow(label: String, value: String, place: String) {
    val help = termHelp(label, value)
    // another place or another value starts closed
    var open by remember(place, value) { mutableStateOf(false) }
    val tap = if (help == null) Modifier else Modifier.heightIn(min = Sizes.touch).clip(ButtonShape)
        .clickable(role = Role.Button, onClickLabel = if (open) "fechar a explicação" else "explicar o termo") { open = !open }
        .semantics(mergeDescendants = true) { stateDescription = if (open) "explicação aberta" else "explicação fechada" }
    Column(Modifier.fillMaxWidth()) {
        Row(Modifier.fillMaxWidth().then(tap).padding(vertical = 7.dp).semantics(mergeDescendants = true) {}, verticalAlignment = Alignment.CenterVertically) {
            Text(label, color = Muted, fontSize = Type.label, modifier = Modifier.weight(.42f))
            Text(value, color = TextC, fontSize = Type.note, fontWeight = FontWeight.SemiBold, modifier = Modifier.weight(.58f), textAlign = TextAlign.End)
            if (help != null) {
                Spacer(Modifier.width(Space.s))
                Box(Modifier.clearAndSetSemantics {}) { Ico(14.dp, Gold) { fold(it, open) } }
            }
        }
        if (open && help != null) Text(help, color = TextC, fontSize = Type.label, lineHeight = 18.sp,
            modifier = Modifier.fillMaxWidth().padding(bottom = Space.s).clip(ButtonShape).background(Surface2).padding(Space.s).semantics { liveRegion = LiveRegionMode.Polite })
    }
}

/** a chevron that points down (more below), or up when the explanation is open */
private fun fold(s: Float, open: Boolean): Path = pathOf(s) {
    if (open) { m(5f, 15f, it); l(12f, 8f, it); l(19f, 15f, it) } else { m(5f, 9f, it); l(12f, 16f, it); l(19f, 9f, it) }
}
