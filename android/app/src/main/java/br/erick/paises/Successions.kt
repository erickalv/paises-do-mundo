package br.erick.paises

/*
 * Changes of regime that the arrows of a ruler's card follow even where the rule by the map does not (the land changed
 * a lot, or the same name had been used before): old name to the one that continued it or took its place.
 *
 * Source: "replaced by" / "replaces" of the states' items on Wikidata (P1366 / P1365), checked on 31/12/2026; for the
 * Soviet Union also Wikipedia, "Succession of states" (Russia as successor state, with the seat at the United Nations),
 * for the Qing, Wikipedia, "Qing dynasty" (succeeded by the Republic of China); for Moscow, Wikipedia, "Principality of
 * Moscow" (the same state, a grand principality from 1389). Where a state broke up, was split
 * or united with no one successor (Austria-Hungary, Czechoslovakia, Gran Colombia, Germany
 * in 1945, China in 1949) there is no pair here, and so no arrow.
 */
internal val SUCCESSIONS: List<Pair<String, String>> = listOf(
    "União Soviética" to "Rússia",
    "Czarado da Rússia" to "Império Russo",
    "Principado de Moscou" to "Grão-Principado de Moscou",
    "Grão-Principado de Moscou" to "Czarado da Rússia",
    "Confederação da Alemanha do Norte" to "Império Alemão",
    "Império Alemão" to "Alemanha",
    "Alemanha Ocidental" to "Alemanha",
    "Reino da Sardenha" to "Reino da Itália",
    "Reino da Itália" to "Itália",
    "Império Otomano" to "Turquia (governo de Ancara)",
    "Turquia (governo de Ancara)" to "Turquia",
    "Império Qing" to "República da China",
    "Reino da Inglaterra" to "Reino da Grã-Bretanha",
    "Reino da Grã-Bretanha" to "Reino Unido",
    "República Francesa (Convenção Nacional)" to "República Francesa (Diretório)",
    "República Francesa (Diretório)" to "República Francesa (Consulado)",
    "República Francesa (Consulado)" to "Império Francês",
    "Império Francês" to "França",
    "França" to "França de Vichy (norte ocupado pela Alemanha)",
    "França de Vichy (norte ocupado pela Alemanha)" to "França de Vichy (ocupada pela Alemanha e Itália)",
    "França de Vichy (ocupada pela Alemanha e Itália)" to "França (Governo Provisório)",
    "França (Governo Provisório)" to "França",
    "Áustria Alemã" to "Áustria",
    "Iugoslávia" to "Sérvia e Montenegro",
    "Sérvia e Montenegro" to "Sérvia",
    "Zaire" to "República Democrática do Congo",
    "Ceilão" to "Sri Lanka",
    "Daomé" to "Benin",
    "Alto Volta" to "Burkina Faso",
    "União Sul-Africana" to "África do Sul",
    "Império do Brasil" to "Brasil",
    "Reino de Portugal" to "Reino Unido de Portugal, Brasil e Algarves",
    "Reino Unido de Portugal, Brasil e Algarves" to "Reino de Portugal",
    "Reino de Portugal" to "Portugal",
    "Reino Unido dos Países Baixos" to "Países Baixos",
    "Reino do Egito" to "Egito",
    "Reino do Iraque" to "Iraque",
    "Reino da Líbia" to "Líbia",
    "Reino do Iêmen" to "Iêmen do Norte",
    "Reino do Afeganistão" to "Afeganistão",
    "Principado da Bulgária" to "Bulgária",
    "Principados Unidos (Romênia)" to "Romênia",
    "Sião" to "Tailândia",
    "Vietnã do Norte" to "Vietnã",
)
