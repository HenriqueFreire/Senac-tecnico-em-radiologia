// APRESENTAÇÃO POR SLIDES: O FASCIANTE UNIVERSO DOS ELEMENTOS RADIOATIVOS
// Formato: 16:9 Widescreen (Apresentação Profissional em Typst)
// Técnico em Radiologia - Senac Campinas

#set page(
  paper: "presentation-16-9",
  fill: rgb("#0b1329"),
  margin: (x: 1.6cm, top: 1.1cm, bottom: 0.9cm),
  header: none,
  footer: context [
    #set text(font: "Liberation Sans", size: 9pt, fill: rgb("#64748b"))
    #grid(
      columns: (1fr, 1fr),
      align: (left, right),
      [⚛ *Técnico em Radiologia* | Senac Campinas],
      [Slide *#counter(page).display("1 / 1", both: true)*]
    )
  ]
)

#set text(font: "Liberation Sans", fill: rgb("#f8fafc"), size: 13.5pt)
#set par(justify: false, leading: 0.55em)

// Helpers de Estilo
#let act-badge(title, color: rgb("#38bdf8")) = {
  box(
    fill: color.transparentize(85%),
    stroke: 1pt + color.transparentize(40%),
    radius: 4pt,
    inset: (x: 7pt, y: 3pt),
    outset: 0pt,
    text(fill: color, size: 9pt, weight: "bold", tracking: 0.05em, upper(title))
  )
}

#let slide-header(act, title, act-color: rgb("#38bdf8")) = {
  v(-0.3cm)
  grid(
    columns: (1fr),
    gutter: 0.25cm,
    act-badge(act, color: act-color),
    text(size: 19pt, weight: "bold", fill: rgb("#ffffff"), title)
  )
  v(0.15cm)
  line(length: 100%, stroke: 0.5pt + rgb("#334155"))
  v(0.2cm)
}

#let card(title: none, body, fill: rgb("#16223f"), stroke: rgb("#253459"), icon: none) = {
  block(
    fill: fill,
    stroke: 1pt + stroke,
    radius: 6pt,
    inset: 9pt,
    width: 100%,
    [
      #if title != none [
        #text(weight: "bold", size: 12.5pt, fill: rgb("#38bdf8"), [
          #if icon != none [#icon ] #title
        ])
        #v(3pt)
      ]
      #body
    ]
  )
}

#let highlight-box(body, color: rgb("#38bdf8")) = {
  block(
    fill: color.transparentize(90%),
    stroke: (left: 3pt + color),
    inset: (x: 10pt, y: 6pt),
    radius: (right: 4pt),
    width: 100%,
    body
  )
}

// ==========================================
// SLIDE 1: CAPA
// ==========================================
#align(center + horizon)[
  #act-badge("Apresentação Técnica & Vocacional | Ensino Médio", color: rgb("#38bdf8"))
  #v(0.6cm)
  #text(size: 34pt, weight: "bold", fill: rgb("#ffffff"))[O Fascinante Universo dos\ Elementos Radioativos]
  #v(0.3cm)
  #text(size: 20pt, weight: "medium", fill: rgb("#38bdf8"))[Você Sabia Que Tem Material Radioativo na Sua Casa?]
  #v(0.6cm)
  #text(size: 15pt, fill: rgb("#94a3b8"))[Da Cozinha à Medicina Nuclear: Como Átomos Instáveis Salvam Vidas]
  #v(1.2cm)
  #line(length: 40%, stroke: 1pt + rgb("#334155"))
  #v(0.4cm)
  #text(size: 13pt, fill: rgb("#cbd5e1"))[*Técnico em Radiologia --- Senac Campinas --- Turma 2.26*]
]

#pagebreak()

// ==========================================
// SLIDE 2: O MAPA DA NOSSA VIAGEM
// ==========================================
#slide-header("Introdução & Roteiro", "O Mapa da Nossa Viagem: 3 Atos", act-color: rgb("#38bdf8"))

#grid(
  columns: (1fr, 1fr, 1fr),
  gutter: 1cm,
  card(title: "ATO I", icon: "⚛️", fill: rgb("#0f213d"), stroke: rgb("#0284c7"))[
    #text(weight: "bold", size: 15pt, fill: rgb("#ffffff"))[Você É Radioativo!]\
    #v(4pt)
    #text(size: 13pt, fill: rgb("#cbd5e1"))[
      - Banana, granito e detectores
      - A arquitetura do átomo
      - O cabo de guerra no núcleo
      - A fronteira $Z >= 83$ na Tabela
    ]
  ],
  card(title: "ATO II", icon: "💥", fill: rgb("#2a1b0a"), stroke: rgb("#d97706"))[
    #text(weight: "bold", size: 15pt, fill: rgb("#ffffff"))[A Alquimia do Decaimento]\
    #v(4pt)
    #text(size: 13pt, fill: rgb("#cbd5e1"))[
      - O trio Alfa ($alpha$), Beta ($beta$) e Gama ($gamma$)
      - Blindagens e penetração
      - Transmutação dos elementos
      - O teste das moedas (Meia-vida)
    ]
  ],
  card(title: "ATO III", icon: "🏥", fill: rgb("#062419"), stroke: rgb("#059669"))[
    #text(weight: "bold", size: 15pt, fill: rgb("#ffffff"))[A Ciência Que Salva Vidas]\
    #v(4pt)
    #text(size: 13pt, fill: rgb("#cbd5e1"))[
      - Gerador de Tecnécio hospitalar
      - Antimatéria no PET-CT
      - O Césio-137 em Goiânia
      - Princípio ALARA e Carreiras
    ]
  ]
)

#v(0.6cm)
#highlight-box(color: rgb("#38bdf8"))[
  #text(size: 13pt, fill: rgb("#e2e8f0"))[*Objetivo:* Desmistificar a radiação, compreender a física dos radioisótopos e descobrir o impacto prático na saúde.]
]

#pagebreak()

// ==========================================
// SLIDE 3: A COZINHA ATÔMICA
// ==========================================
#slide-header("ATO I: VOCÊ É RADIOATIVO!", "A Cozinha Atômica: Radiação no Cotidiano", act-color: rgb("#38bdf8"))

#grid(
  columns: (1fr, 1fr, 1fr),
  gutter: 0.8cm,
  card(title: "A Banana", icon: "🍌")[
    - Rica em Potássio essencial.
    - A cada 10.000 átomos naturais, *1 é o isótopo radioativo $""^40 "K"$*.
    - Emite partículas dentro do nosso corpo continuamente!
  ],
  card(title: "A Castanha-do-Pará", icon: "🌰")[
    - Raízes profundas na Amazônia.
    - Absorve traços naturais de *Rádio-226 ($""^226 "Ra"$)* do solo.
    - Um dos alimentos mais naturalmente ativos do planeta.
  ],
  card(title: "Detector de Fumaça", icon: "🚨")[
    - Equipamento de segurança predial.
    - Contém uma pastilha minúscula de *Amerício-241 ($""^241 "Am"$)*.
    - Ioniza o ar para soar o alarme em caso de fumaça.
  ]
)

#v(0.6cm)
#highlight-box(color: rgb("#38bdf8"))[
  #text(size: 14pt, fill: rgb("#f8fafc"))[*Fato Científico:* Você ingere e convive com radioisótopos todos os dias. A vida na Terra evoluiu banhada por essa radiação natural de fundo.]
]

#pagebreak()

// ==========================================
// SLIDE 4: GRANITO, RELÓGIOS E LOUÇAS
// ==========================================
#slide-header("ATO I: VOCÊ É RADIOATIVO!", "Granito, Relógios Antigos e Louças", act-color: rgb("#38bdf8"))

#grid(
  columns: (1.2fr, 1fr),
  gutter: 1cm,
  [
    #card(title: "Fontes Minerais & Históricas", icon: "🏛️")[
      - *Pias de Granito e Mármore:* Rochas ígneas profundas carregam traços primordiais de *Urânio e Tório*.
      - *Relógios dos Anos 1920-1950:* Ponteiros pintados com tinta fluorescente à base de *Rádio ($""^226 "Ra"$)* para brilhar no escuro.
      - *Vidro de Vaselina & Cerâmicas:* Copos e louças antigas esverdeadas continham *óxido de Urânio* (brilham intensamente sob luz negra).
    ]
  ],
  [
    #card(title: "O Calor da Terra", icon: "🌋", fill: rgb("#1e1b4b"), stroke: rgb("#6366f1"))[
      O calor interno do magma terrestre é alimentado há mais de *4,5 bilhões de anos* pelo decaimento radioativo contínuo de Urânio, Tório e Potássio no manto terrestre!
    ]
    #v(0.4cm)
    #highlight-box(color: rgb("#f59e0b"))[
      #text(size: 13pt)[A radioatividade *não é uma invenção humana*. Ela é um processo natural que molda o nosso planeta.]
    ]
  ]
)

#pagebreak()

// ==========================================
// SLIDE 5: O ÁTOMO POR DENTRO
// ==========================================
#slide-header("ATO I: VOCÊ É RADIOATIVO!", "A Anatomia do Átomo: O Vazio e a Massa", act-color: rgb("#38bdf8"))

#grid(
  columns: (1fr, 1fr),
  gutter: 1cm,
  card(title: "1. A Eletrosfera (O Vazio Gigante)", icon: "🌌")[
    - Uma imensa nuvem ocupada por *elétrons* de carga negativa ($-$).
    - Se o átomo fosse um estádio de futebol, a eletrosfera seria a arquibancada e o gramado inteiro.
    - Responsável pelas *ligações químicas cotidianas*.
  ],
  card(title: "2. O Núcleo (A Massa Concentrada)", icon: "🎯", fill: rgb("#0f2847"), stroke: rgb("#0ea5e9"))[
    - Uma bolinha de gude no centro do gramado.
    - Concentra mais de *$99,9%$ de toda a massa* do átomo!
    - Habitantes do núcleo (*Nucleons*):
      - 🔴 *Prótons:* Carga elétrica positiva ($+$)
      - ⚪ *Nêutrons:* Carga elétrica neutra (sem carga)
  ]
)

#v(0.6cm)
#highlight-box(color: rgb("#38bdf8"))[
  #text(size: 14pt)[*A chave da radioatividade:* O fenômeno não acontece na eletrosfera (química), mas sim no *coração ultradenso do núcleo* (física nuclear).]
]

#pagebreak()

// ==========================================
// SLIDE 6: O CABO DE GUERRA NUCLEAR
// ==========================================
#slide-header("ATO I: VOCÊ É RADIOATIVO!", "A Sala Cheia: O Cabo de Guerra Nuclear", act-color: rgb("#38bdf8"))

#grid(
  columns: (1fr, 1fr),
  gutter: 1cm,
  card(title: "O Drama da Repulsão", icon: "⚡", fill: rgb("#2b1117"), stroke: rgb("#e11d48"))[
    - *Repulsão Eletrostática:* Cargas de mesmo sinal se repelem ($+ <-> +$).
    - Vários prótons espremidos no núcleo geram uma força de repulsão gigantesca.
    - *Pergunta:* Por que o núcleo simplesmente não explode?
  ],
  card(title: "A 'Supercola' da Natureza", icon: "🧲", fill: rgb("#092920"), stroke: rgb("#10b981"))[
    - *Força Nuclear Forte:* A força mais potente de todo o universo!
    - Age como uma cola sobre-humana entre prótons e nêutrons.
    - *O calcanhar de Aquiles:* Alcance ultracurto. Só funciona se as partículas estiverem coladas.
  ]
)

#v(0.5cm)
#card(title: "O Papel dos Nêutrons: Os Pacificadores da Turma", icon: "🤝")[
  Os nêutrons entram no meio dos prótons: aumentam a atração da *Força Forte* sem acrescentar mais cargas elétricas positivas de repulsão!
]

#pagebreak()

// ==========================================
// SLIDE 7: O ÁTOMO ESTRESSADO
// ==========================================
#slide-header("ATO I: VOCÊ É RADIOATIVO!", "O Átomo Estressado: O Que É Decaimento?", act-color: rgb("#38bdf8"))

#grid(
  columns: (1fr, 1fr),
  gutter: 1cm,
  card(title: "Átomo Estável (Tranquilo)", icon: "⚖️")[
    - Proporção equilibrada entre prótons e nêutrons.
    - A Força Forte domina a repulsão com folga.
    - *Exemplo:* Carbono-12 ($6"p" \/ 6"n"$).
    - Vive bilhões de anos sem qualquer alteração.
  ],
  card(title: "Átomo Instável (Estressado)", icon: "💢", fill: rgb("#2d1808"), stroke: rgb("#ea580c"))[
    - Excesso de nêutrons ou excesso de prótons.
    - A balança perde a estabilidade; o núcleo treme.
    - *Exemplo:* Carbono-14 ($6"p" \/ 8"n"$).
    - O núcleo precisa "desabafar" para encontrar a paz.
  ]
)

#v(0.6cm)
#highlight-box(color: rgb("#ea580c"))[
  #text(size: 14pt, weight: "bold", fill: rgb("#ffedd5"))[Definição de Decaimento Radioativo:]\
  É o processo espontâneo pelo qual um núcleo instável ejeta matéria e/ou energia em busca de uma configuração estável.
]

#pagebreak()

// ==========================================
// SLIDE 8: A FRONTEIRA Z >= 83
// ==========================================
#slide-header("ATO I: VOCÊ É RADIOATIVO!", "Onde Moram na Tabela Periódica? A Fronteira Z >= 83", act-color: rgb("#38bdf8"))

#grid(
  columns: (1.1fr, 0.9fr),
  gutter: 1cm,
  [
    #card(title: "O Limite da Sala de Aula", icon: "📊")[
      - *Elementos Leves ($Z = 1$ a $82$):* Do Hidrogênio ao Chumbo. A maioria possui isótopos estáveis duradouros.
      - *A Fronteira Crítica ($Z >= 83$):* A partir do Bismuto e Polônio, o núcleo ficou volumoso demais para a Força Forte segurar as bordas!
      - *Consequência:* *Nenhum elemento com $Z >= 83$ possui isótopo estável.* Todos são obrigatoriamente radioativos!
    ]
  ],
  [
    #card(title: "Gigantes Radioativos", icon: "☢️", fill: rgb("#1f1d36"), stroke: rgb("#8b5cf6"))[
      - *Polônio ($Z=84$)*
      - *Rádio ($Z=88$)*
      - *Urânio ($Z=92$)*
      - *Plutônio ($Z=94$)*
      - *Amerício ($Z=95$)*
    ]
  ]
)

#v(0.4cm)
#highlight-box(color: rgb("#38bdf8"))[
  A instabilidade nuclear nos elementos pesados é uma imposição geométrica da física: prótons demais empurrando uns aos outros!
]

#pagebreak()

// ==========================================
// SLIDE 9: REAÇÃO QUÍMICA VS. REAÇÃO NUCLEAR
// ==========================================
#slide-header("ATO I: VOCÊ É RADIOATIVO!", "Reação Química vs. Reação Nuclear", act-color: rgb("#38bdf8"))

#table(
  columns: (1.2fr, 2fr, 2fr),
  stroke: 0.5pt + rgb("#334155"),
  fill: (col, row) => if row == 0 { rgb("#1e293b") } else if calc.odd(row) { rgb("#131c31") } else { rgb("#0f172a") },
  align: (center, left, left),
  [#text(weight: "bold", fill: rgb("#38bdf8"))[Aspecto]],
  [#text(weight: "bold", fill: rgb("#38bdf8"))[Reação Química]],
  [#text(weight: "bold", fill: rgb("#38bdf8"))[Reação Nuclear]],

  [*Onde ocorre?*], [Apenas na *eletrosfera* (camada de elétrons externos).], [No *coração do núcleo* atômico.],
  [*O átomo muda?*], [*NUNCA.* Carbono continua sendo carbono; apenas recombina parceiros.], [*SIM!* O átomo transmuta e vira outro elemento químico.],
  [*Energia liberada*], [Moderada (ordem de alguns elétron-volts por molécula).], [Colossal (milhões de vezes superior por grama de reagente).],
  [*Exemplo*], [Queima de papel, gasolina, respiração celular.], [Decaimento do Urânio, fissão em reatores, fusão no Sol.]
)

#v(0.4cm)
#highlight-box(color: rgb("#38bdf8"))[
  *Dica para o ENEM:* A química brinca com elétrons; a física nuclear reescreve a identidade dos elementos!
]

#pagebreak()

// ==========================================
// SLIDE 10: OS 3 PROJÉTEIS NUCLEARES
// ==========================================
#slide-header("ATO II: A ALQUIMIA DO DECAIMENTO", "O Átomo Desabafa: Os 3 Projéteis", act-color: rgb("#f59e0b"))

#text(size: 16pt)[Quando o núcleo instável expele seu estresse, ele usa três projéteis clássicos:]
#v(0.4cm)

#grid(
  columns: (1fr, 1fr, 1fr),
  gutter: 0.8cm,
  card(title: "Partícula Alfa (α)", icon: "🎳", fill: rgb("#2d1808"), stroke: rgb("#d97706"))[
    - *A Bola de Canhão*
    - Pesada, maciça e carregada
    - $2$ prótons e $2$ nêutrons
    - Carga $+2$
  ],
  card(title: "Partícula Beta (β)", icon: "🎯", fill: rgb("#082333"), stroke: rgb("#0284c7"))[
    - *A Bala de Revólver*
    - Leve, veloz e pontiaguda
    - Elétron ($beta^-$) ou Pósitron ($beta^+$)
    - Viaja a $90%$ da luz
  ],
  card(title: "Radiação Gama (γ)", icon: "🔦", fill: rgb("#230a38"), stroke: rgb("#9333ea"))[
    - *O Laser de Energia*
    - Sem massa, sem carga
    - Onda eletromagnética pura
    - Fóton de frequência ultra-alta
  ]
)

#v(0.6cm)
#highlight-box(color: rgb("#f59e0b"))[
  Cada emissão tem uma massa diferente, uma velocidade diferente e exige uma *estratégia de blindagem diferente*!
]

#pagebreak()

// ==========================================
// SLIDE 11: PARTÍCULA ALFA
// ==========================================
#slide-header("ATO II: A ALQUIMIA DO DECAIMENTO", "Partícula Alfa (α): A Bola de Canhão Pesada", act-color: rgb("#f59e0b"))

#grid(
  columns: (1.2fr, 1fr),
  gutter: 1cm,
  [
    #card(title: "Características Físicas", icon: "🔬")[
      - *Composição:* Pacote rígido com $2"p" + 2"n"$ ($""_2^4 "He"^(2+)$). É idêntica ao núcleo do gás Hélio.
      - *Massa:* Cerca de $7.300$ vezes mais pesada que um elétron!
      - *Alcance no ar:* Apenas $3$ a $5$ centímetros (bate e para rapidamente).
    ]
  ],
  [
    #card(title: "Blindagem & Risco", icon: "🛡️")[
      - *Quem barra?* Uma simples folha de papel ou a camada de células mortas da nossa pele!
      - ⚠️ *O Perigo Real:* Se um emissor alfa for *inalado* (como poeira de Urânio) ou *ingerido*, a bola de canhão atinge diretamente as células vivas internas!
    ]
  ]
)

#v(0.4cm)
#highlight-box(color: rgb("#10b981"))[
  *Regra Prática:* Inofensiva por fora do corpo humano; extremamente lesiva se estiver dentro dos tecidos!
]

#pagebreak()

// ==========================================
// SLIDE 12: PARTÍCULA BETA
// ==========================================
#slide-header("ATO II: A ALQUIMIA DO DECAIMENTO", "Partícula Beta (β): A Bala Leve e Supersônica", act-color: rgb("#f59e0b"))

#grid(
  columns: (1fr, 1fr),
  gutter: 1cm,
  card(title: "O Paradoxo do Elétron Nuclear", icon: "❓")[
    - Como sai um elétron do núcleo se lá só moram prótons e nêutrons?
    - *A Mágica Nuclear:* Um nêutron estressado se transforma em um próton e cospe um elétron veloz para fora!
    #v(4pt)
    #align(center)[$n arrow p + e^(-) + macron(nu)_e$]
  ],
  card(title: "Poder de Penetração & Proteção", icon: "🛡️")[
    - *Velocidade:* Quase $300.000" km/s"$ ($~90%$ da velocidade da luz).
    - Atravessa facilmente a folha de papel!
    - *Quem barra?* Uma chapa de *papel alumínio* de cozinha ou uma placa de *plástico acrílico*.
  ]
)

#v(0.4cm)
#highlight-box(color: rgb("#38bdf8"))[
  *Aplicações:* Usada na medicina para tratar lesões superficiais e tumores de tireoide (Iodo-131).
]

#pagebreak()

// ==========================================
// SLIDE 13: RADIAÇÃO GAMA
// ==========================================
#slide-header("ATO II: A ALQUIMIA DO DECAIMENTO", "Radiação Gama (γ): O Laser de Pura Energia", act-color: rgb("#f59e0b"))

#grid(
  columns: (1fr, 1.1fr),
  gutter: 1cm,
  card(title: "Natureza Eletromagnética", icon: "💡")[
    - Não é matéria; não tem massa nem carga elétrica.
    - É um *fóton* de energia descomunal liberado quando o núcleo relaxa após disparar uma partícula.
    - Viaja exatamente à velocidade da luz ($c = 300.000" km/s"$).
  ],
  card(title: "O Desafio da Blindagem", icon: "🧱", fill: rgb("#1e1b4b"), stroke: rgb("#6366f1"))[
    - *Penetração extrema:* Atravessa papel, alumínio, tecidos e o corpo humano inteiro de um lado ao outro!
    - *Quem atenua?* Apenas materiais de altíssima densidade:
      - *Paredões de chumbo ($"Pb"$)*
      - *Concreto baritado* de grande espessura
  ]
)

#v(0.4cm)
#highlight-box(color: rgb("#a855f7"))[
  Por atravessar o corpo facilmente, a radiação gama é a estrela do diagnóstico hospitalar: ela sai de dentro do paciente e acende os detectores da máquina de imagem!
]

#pagebreak()

// ==========================================
// SLIDE 14: RESUMO DE BLINDAGENS
// ==========================================
#slide-header("ATO II: A ALQUIMIA DO DECAIMENTO", "Infográfico: O Poder de Penetração e Blindagem", act-color: rgb("#f59e0b"))

#align(center)[
  #block(
    fill: rgb("#131d38"),
    stroke: 1pt + rgb("#334155"),
    radius: 8pt,
    inset: 16pt,
    width: 95%,
    [
      #grid(
        columns: (1.5fr, 1fr, 1fr, 1fr),
        gutter: 0.5cm,
        align: horizon,
        [#text(weight: "bold", size: 16pt, fill: rgb("#fbbf24"))[Emissão]],
        [#text(weight: "bold", size: 14pt, fill: rgb("#f8fafc"))[📄 Papel / Pele]],
        [#text(weight: "bold", size: 14pt, fill: rgb("#f8fafc"))[🛡️ Alumínio / Acrílico]],
        [#text(weight: "bold", size: 14pt, fill: rgb("#f8fafc"))[🧱 Chumbo / Barita]],

        [🎳 *Alfa ($alpha$)*],
        [#text(fill: rgb("#ef4444"), weight: "bold")[⛔ BARRADO]],
        [#text(fill: rgb("#64748b"))[---]],
        [#text(fill: rgb("#64748b"))[---]],

        [🎯 *Beta ($beta$)*],
        [#text(fill: rgb("#22c55e"))[Passa livre]],
        [#text(fill: rgb("#ef4444"), weight: "bold")[⛔ BARRADO]],
        [#text(fill: rgb("#64748b"))[---]],

        [🔦 *Gama ($gamma$)*],
        [#text(fill: rgb("#22c55e"))[Passa livre]],
        [#text(fill: rgb("#22c55e"))[Passa livre]],
        [#text(fill: rgb("#38bdf8"), weight: "bold")[🛡️ ATENUADO]]
      )
    ]
  )
]

#v(0.6cm)
#highlight-box(color: rgb("#f59e0b"))[
  *Regra de Ouro da Radioproteção:* Conhecer a partícula é saber qual escudo colocar na frente!
]

#pagebreak()

// ==========================================
// SLIDE 15: TRANSMUTAÇÃO REAL
// ==========================================
#slide-header("ATO II: A ALQUIMIA DO DECAIMENTO", "Transmutação Real: O Átomo Que Muda de Nome", act-color: rgb("#f59e0b"))

#grid(
  columns: (1fr, 1fr),
  gutter: 1cm,
  card(title: "1. Emissão Alfa: Urânio vira Tório", icon: "⚛️")[
    #align(center)[
      #text(size: 18pt, weight: "bold", fill: rgb("#fbbf24"))[
        $""_92^238 "U" arrow ""_90^234 "Th" + ""_2^4 alpha$
      ]
    ]
    #v(6pt)
    - Perdeu $2$ prótons e $2$ nêutrons.
    - O número atômico caiu de $92$ para $90$.
    - *Resultado:* O Urânio deixou de existir e virou Tório!
  ],
  card(title: "2. Emissão Beta: Carbono vira Nitrogênio", icon: "🌱")[
    #align(center)[
      #text(size: 18pt, weight: "bold", fill: rgb("#38bdf8"))[
        $""_6^14 "C" arrow ""_7^14 "N" + beta^(-)$
      ]
    ]
    #v(6pt)
    - O nêutron virou próton: o número atômico subiu de $6$ para $7$.
    - A massa permaneceu $14$.
    - *Resultado:* Matéria orgânica sólida se transformando em gás Nitrogênio atmosférico!
  ]
)

#v(0.4cm)
#highlight-box(color: rgb("#38bdf8"))[
  O sonho milenar dos alquimistas acontece espontaneamente na natureza a cada segundo!
]

#pagebreak()

// ==========================================
// SLIDE 16: A CASCATA DO URÂNIO E O RADÔNIO
// ==========================================
#slide-header("ATO II: A ALQUIMIA DO DECAIMENTO", "A Cascata do Urânio e o Gás Radônio", act-color: rgb("#f59e0b"))

#grid(
  columns: (1.2fr, 1fr),
  gutter: 1cm,
  [
    #card(title: "A Jornada em 14 Etapas", icon: "🪜")[
      - O Urânio-238 não atinge a paz em um único disparo.
      - Ele passa por *14 decaimentos sucessivos* ($alpha$ e $beta$) até finalmente repousar como *Chumbo-206 estável*.
      - Ao longo dessa linhagem, ele gera elementos como Tório, Rádio e Polônio.
    ]
  ],
  [
    #card(title: "O Perigo: Radônio-222", icon: "⚠️", fill: rgb("#2d1217"), stroke: rgb("#f43f5e"))[
      - No meio da cascata surge o *Radônio-222 ($""^222 "Rn"$)*.
      - É um *gás nobre radioativo*, sem cor e sem cheiro.
      - Emana de rochas e porões; ao ser inalado, emite partículas alfa nos pulmões.
      - *2ª maior causa de câncer de pulmão no mundo* (OMS).
    ]
  ]
)

#pagebreak()

// ==========================================
// SLIDE 17: O TESTE DAS 100 MOEDAS
// ==========================================
#slide-header("ATO II: A ALQUIMIA DO DECAIMENTO", "O Mistério das 100 Moedas: Meia-Vida (T½)", act-color: rgb("#f59e0b"))

#grid(
  columns: (1.2fr, 1fr),
  gutter: 1cm,
  [
    #card(title: "Experimento Mental", icon: "🪙")[
      - Pegue uma caixa com *100 moedas* e chacoalhe.
      - Jogue na mesa: as que derem *"Cara"* decaíram e saem.
      - *1ª rodada:* Sobram ~$50$ moedas ativas.
      - *2ª rodada:* Sobram ~$25$ moedas ativas.
      - *3ª rodada:* Sobram ~$12$ a $13$ moedas...
    ]
  ],
  [
    #card(title: "A Lei da Meia-Vida", icon: "⏱️", fill: rgb("#0f2a42"), stroke: rgb("#0284c7"))[
      *Meia-vida ($T_(1/2)$)* é o tempo necessário para que metade dos núcleos radioativos de uma amostra se desintegre espontaneamente.
      #v(8pt)
      Não sabemos *qual* átomo específico vai decair agora, mas a matemática do *coletivo* é rigorosamente exata!
    ]
  ]
)

#pagebreak()

// ==========================================
// SLIDE 18: A ESCALA CÓSMICA DAS MEIAS-VIDAS
// ==========================================
#slide-header("ATO II: A ALQUIMIA DO DECAIMENTO", "A Escala Cósmica das Meias-Vidas", act-color: rgb("#f59e0b"))

#table(
  columns: (1.5fr, 1.3fr, 2.5fr),
  stroke: 0.5pt + rgb("#334155"),
  fill: (col, row) => if row == 0 { rgb("#1e293b") } else if calc.odd(row) { rgb("#131c31") } else { rgb("#0f172a") },
  align: (center, center, left),
  [#text(weight: "bold", fill: rgb("#fbbf24"))[Isótopo]],
  [#text(weight: "bold", fill: rgb("#fbbf24"))[Meia-Vida ($T_(1/2)$)]],
  [#text(weight: "bold", fill: rgb("#fbbf24"))[Aplicação Prática]],

  [*Flúor-18 ($""^18 "F"$)*], [110 minutos], [Exames de PET-CT em oncologia (tempo justo para o exame).],
  [*Tecnécio-99m ($""^(99m) "Tc"$)*], [6 horas], [Cintilografia hospitalar (paciente dorme em casa livre de dose).],
  [*Iodo-131 ($""^131 "I"$)*], [8 dias], [Terapia contra câncer e hipertireoidismo.],
  [*Césio-137 ($""^137 "Cs"$)*], [30 anos], [Fontes industriais e antigas máquinas de teleterapia.],
  [*Carbono-14 ($""^14 "C"$)*], [5.730 anos], [Datação de fósseis, múmias e artefatos arqueológicos.],
  [*Urânio-238 ($""^238 "U"$)*], [4,5 bilhões de anos], [Datação geológica da Terra e combustível de usinas nucleares.]
)

#pagebreak()

// ==========================================
// SLIDE 19: O CRONÔMETRO DO CARBONO-14
// ==========================================
#slide-header("ATO II: A ALQUIMIA DO DECAIMENTO", "O Cronômetro do Carbono-14: O Relógio Fóssil", act-color: rgb("#f59e0b"))

#grid(
  columns: (1fr, 1fr),
  gutter: 1cm,
  card(title: "Enquanto Você Está Vivo", icon: "🌱")[
    - Plantas absorvem $""^14 "C"$ na fotossíntese; animais comem plantas.
    - Nós respiramos e comemos continuamente.
    - O teor de $""^14 "C"$ no nosso corpo permanece *constante e idêntico ao da atmosfera*.
  ],
  card(title: "No Momento da Morte", icon: "💀", fill: rgb("#261726"), stroke: rgb("#c026d3"))[
    - A alimentação e a respiração cessam imediatamente.
    - O relógio atômico começa a correr!
    - O $""^14 "C"$ preso nos ossos decai sem reposição ($T_(1/2) = 5.730" anos"$).
    - Medindo quanto resta, sabemos a data exata da morte!
  ]
)

#v(0.4cm)
#highlight-box(color: rgb("#38bdf8"))[
  Se um osso antigo tem apenas $25%$ do Carbono-14 original, passaram-se *duas meias-vidas* = $11.460$ anos!
]

#pagebreak()

// ==========================================
// SLIDE 20: A FORJA NUCLEAR
// ==========================================
#slide-header("ATO III: CIÊNCIA QUE SALVA VIDAS", "A Forja Nuclear: Onde Fabricamos Radioisótopos?", act-color: rgb("#34d399"))

#grid(
  columns: (1fr, 1fr),
  gutter: 1cm,
  card(title: "1. Reatores de Pesquisa", icon: "🏭", fill: rgb("#0b2920"), stroke: rgb("#10b981"))[
    - *Exemplo Nacional:* Reator IEA-R1 no IPEN/CNEN (São Paulo).
    - Fissão de Urânio com feixe de nêutrons.
    - Produz elementos com excesso de nêutrons:
      - *Molibdênio-99 ($""^99 "Mo"$)*
      - *Iodo-131 ($""^131 "I"$)*
  ],
  card(title: "2. Ciclotrons Médicos", icon: "🌀", fill: rgb("#0f253d"), stroke: rgb("#0284c7"))[
    - Aceleradores circulares instalados em subsolos de hospitais.
    - Aceleram prótons contra água enriquecida com Oxigênio-18.
    - Produzem emissores de pósitrons com meias-vidas curtíssimas:
      - *Flúor-18 ($""^18 "F"$)*
  ]
)

#v(0.4cm)
#highlight-box(color: rgb("#34d399"))[
  *Por que fabricar artificialmente?* Porque os isótopos da natureza duram tempo demais; a medicina precisa de elementos que decaiam rapidamente para proteger o paciente!
]

#pagebreak()

// ==========================================
// SLIDE 21: A CAFETEIRA ATÔMICA / GERADOR DE TECNÉCIO
// ==========================================
#slide-header("ATO III: CIÊNCIA QUE SALVA VIDAS", "A 'Cafeteira Atômica': O Gerador de Tecnécio", act-color: rgb("#34d399"))

#grid(
  columns: (1.2fr, 1fr),
  gutter: 1cm,
  [
    #card(title: "O Gerador de Mo-99 / Tc-99m", icon: "☕")[
      - O reator envia um cilindro blindado com *Molibdênio-99* ($T_(1/2) = 66"h"$).
      - Conforme o Molibdênio decai, ele gera o elemento-filho *Tecnécio-99m* ($T_(1/2) = 6"h"$).
      - *A Extração Matinal (Eluição):* O técnico injeta soro fisiológico estéril ($0,9%$ NaCl). O soro lava apenas o Tecnécio solúvel, saindo na seringa pronto para uso!
    ]
  ],
  [
    #card(title: "O Astro da Cintilografia", icon: "🌟", fill: rgb("#062e24"), stroke: rgb("#059669"))[
      - Emite radiação gama limpa de $140" keV"$ (ideal para câmeras de cintilografia).
      - Mapeia circulação cardíaca, metástases ósseas, função renal e pulmonar.
      - Presente em mais de *$80%$ dos procedimentos* de medicina nuclear do mundo!
    ]
  ]
)

#pagebreak()

// ==========================================
// SLIDE 22: O PET-CT E A ANTIMATÉRIA
// ==========================================
#slide-header("ATO III: CIÊNCIA QUE SALVA VIDAS", "O PET-CT e a Antimatéria no Câncer", act-color: rgb("#34d399"))

#grid(
  columns: (1fr, 1fr),
  gutter: 1cm,
  card(title: "O Cavalo de Troia Químico", icon: "🍯")[
    - O paciente recebe *18F-FDG* (uma glicose com um átomo de Flúor-18 acoplado).
    - As células de câncer são vorazes e se multiplicam rápido: engolem a glicose radioativa na hora!
  ],
  card(title: "O Choque com a Antimatéria", icon: "💥", fill: rgb("#191338"), stroke: rgb("#8b5cf6"))[
    - O Flúor-18 cospe um *Pósitron ($beta^+$)* --- antimatéria real!
    - O pósitron colide com um elétron do tecido: ocorre a *Aniquilação*.
    - A massa dos dois vira *dois fótons gama disparados a exatos 180°*!
    - O tomógrafo detecta os disparos e gera a imagem em 3D.
  ]
)

#v(0.4cm)
#highlight-box(color: rgb("#a855f7"))[
  Física quântica e antimatéria sendo usadas diariamente no hospital para detectar tumores milimétricos!
]

#pagebreak()

// ==========================================
// SLIDE 23: O MÍSSIL BIOLÓGICO DO IODO-131
// ==========================================
#slide-header("ATO III: CIÊNCIA QUE SALVA VIDAS", "O Míssil Biológico do Iodo-131", act-color: rgb("#34d399"))

#grid(
  columns: (1fr, 1fr),
  gutter: 1cm,
  card(title: "O Apetite da Tireoide", icon: "🎯")[
    - A tireoide tem afinidade química absoluta por iodo (para produzir hormônios T3 e T4).
    - Ela absorve quase todo o iodo que entra no organismo.
  ],
  card(title: "Terapia Sem Cortes", icon: "💊", fill: rgb("#26170d"), stroke: rgb("#f97316"))[
    - O paciente toma uma cápsula com *Iodo-131*.
    - O iodo vai direto para as células doentes da tireoide.
    - Lá dentro, dispara *partículas Beta* de curto alcance que queimam o tumor sem ferir outros órgãos.
  ]
)

#v(0.6cm)
#highlight-box(color: rgb("#34d399"))[
  *Cirurgia molecular:* Destruir a doença por dentro através da química e da física, sem precisar abrir o corpo do paciente.
]

#pagebreak()

// ==========================================
// SLIDE 24: ENERGIA NUCLEAR
// ==========================================
#slide-header("ATO III: CIÊNCIA QUE SALVA VIDAS", "Energia Nuclear: A Força de uma Pastilha", act-color: rgb("#34d399"))

#grid(
  columns: (1fr, 1.2fr),
  gutter: 1cm,
  card(title: "Uma Pastilha de Urânio (5g)", icon: "🔋", fill: rgb("#06241b"), stroke: rgb("#10b981"))[
    Equivale energeticamente a:
    - *1.000 kg de carvão mineral*
    - *565 litros de petróleo*
    - Sem queima de combustível fóssil!
  ],
  card(title: "Energia Limpa na Atmosfera", icon: "🌱")[
    - Usinas nucleares operam em circuito fechado: *zero emissão de gases de efeito estufa*.
    - A fumaça branca saindo das torres hiperbólicas é apenas *vapor de água pura* do resfriamento!
    - Matriz contínua que gera eletricidade faça sol ou chuva.
  ]
)

#pagebreak()

// ==========================================
// SLIDE 25: IRRADIAÇÃO VS. CONTAMINAÇÃO
// ==========================================
#slide-header("ATO III: CIÊNCIA QUE SALVA VIDAS", "Irradiação vs. Contaminação: Conceito Vital", act-color: rgb("#34d399"))

#table(
  columns: (1.2fr, 2fr, 2fr),
  stroke: 0.5pt + rgb("#334155"),
  fill: (col, row) => if row == 0 { rgb("#1e293b") } else if row == 1 { rgb("#0b2138") } else { rgb("#2d1419") },
  align: (center, left, center),
  [#text(weight: "bold", fill: rgb("#38bdf8"))[Conceito]],
  [#text(weight: "bold", fill: rgb("#38bdf8"))[Analogia Simples]],
  [#text(weight: "bold", fill: rgb("#38bdf8"))[Você fica radioativo?]],

  [*🔦 IRRADIAÇÃO*],
  [Tomar banho de sol ou ficar sob a luz de uma lâmpada ligada na sala.],
  [#text(weight: "bold", fill: rgb("#22c55e"))[NÃO!]\ A fonte desliga e você está limpo.],

  [*🛢️ CONTAMINAÇÃO*],
  [Sujar as mãos de graxa ou farinha: o material grudou na sua pele ou roupas.],
  [#text(weight: "bold", fill: rgb("#ef4444"))[SIM!]\ Enquanto não lavar o material, você emite radiação.]
)

#v(0.5cm)
#highlight-box(color: rgb("#ef4444"))[
  Fazer raio X ou tomografia é *irradiação pura*; ninguém sai do hospital emitindo radiação nem contamina a família!
]

#pagebreak()

// ==========================================
// SLIDE 26: O CÉSIO-137 EM GOIÂNIA
// ==========================================
#slide-header("ATO III: CIÊNCIA QUE SALVA VIDAS", "O Símbolo do Trevo ☢️ e o Césio-137 (Goiânia, 1987)", act-color: rgb("#34d399"))

#grid(
  columns: (1.2fr, 1fr),
  gutter: 1cm,
  card(title: "A Crônica do Acidente", icon: "⚠️", fill: rgb("#2b1115"), stroke: rgb("#f43f5e"))[
    - Uma máquina de teleterapia desativada foi abandonada em uma clínica em ruínas.
    - Catadores abriram a cápsula de chumbo a marretadas e acharam um pó branco (*Cloreto de Césio-137*).
    - No escuro, o pó emitia um brilho azul fascinante. As pessoas passaram na pele e distribuíram a parentes.
    - O resultado foi o maior acidente radiológico do mundo fora de usinas, com 4 mortes agudas.
  ],
  card(title: "A Regra de Ouro da Sociedade", icon: "🛑", fill: rgb("#261b0c"), stroke: rgb("#f59e0b"))[
    Se você encontrar uma peça metálica pesada com o *Trevo Amarelo ☢️*:
    - *NUNCA toque!*
    - *NUNCA tente abrir!*
    - *Isole a área e chame a Defesa Civil ou a Polícia!*
  ]
)

#pagebreak()

// ==========================================
// SLIDE 27: A FOGUEIRA DA RADIOPROTEÇÃO
// ==========================================
#slide-header("ATO III: CIÊNCIA QUE SALVA VIDAS", "A Fogueira da Radioproteção: Princípio ALARA", act-color: rgb("#34d399"))

#text(size: 15pt)[Como os técnicos e médicos trabalham com radiação a vida inteira com segurança total? Usando a *Regra da Fogueira*:]
#v(0.3cm)

#grid(
  columns: (1fr, 1.2fr, 1fr),
  gutter: 0.8cm,
  card(title: "1. TEMPO", icon: "⏱️")[
    - Fique o menor tempo necessário próximo à fonte.
    - Dose é proporcional ao tempo de exposição!
  ],
  card(title: "2. DISTÂNCIA", icon: "📏", fill: rgb("#062b21"), stroke: rgb("#10b981"))[
    - Dê passos para trás!
    - *Lei do Inverso do Quadrado:* Dobrar a distância reduz a dose para *$1/4$*!
  ],
  card(title: "3. BLINDAGEM", icon: "🧱")[
    - Interponha barreiras plumbíferas e biombos.
    - Uso correto dos EPIs.
  ]
)

#v(0.4cm)
#highlight-box(color: rgb("#10b981"))[
  *Princípio ALARA:* _As Low As Reasonably Achievable_ (Tão baixo quanto razoavelmente exequível).
]

#pagebreak()

// ==========================================
// SLIDE 28: NUNCA DOBRE O AVENTAL
// ==========================================
#slide-header("ATO III: CIÊNCIA QUE SALVA VIDAS", "Biossegurança: Por Que NUNCA Dobrar Aventais de Chumbo!", act-color: rgb("#34d399"))

#grid(
  columns: (1fr, 1fr),
  gutter: 1cm,
  card(title: "A Construção Interna", icon: "🦺")[
    - O avental parece um tecido grosso, mas é feito de uma *manta de borracha impregnada com óxidos de chumbo*.
    - Protege órgãos sensíveis como tireoide, gônadas e medula óssea.
  ],
  card(title: "O Efeito Devastador da Dobra", icon: "⚡", fill: rgb("#2b1117"), stroke: rgb("#ef4444"))[
    - Dobrar ou sentar no avental causa *microfissuras e trincas internas invisíveis a olho nu*.
    - A radiação vaza diretamente pelas frestas trincadas sem que o operador perceba!
    - *Protocolo Estrito:* Guardar exclusivamente em *cabides especiais* e inspecionar anualmente sob raios X.
  ]
)

#pagebreak()

// ==========================================
// SLIDE 29: CARREIRAS NO DIAGNÓSTICO
// ==========================================
#slide-header("ATO III: CIÊNCIA QUE SALVA VIDAS", "Carreiras: O Futuro da Imagem e da Física Nuclear", act-color: rgb("#34d399"))

#grid(
  columns: (1fr, 1fr),
  gutter: 0.8cm,
  card(title: "Técnico em Radiologia", icon: "🩺")[
    - Conduz exames tomográficos, radiográficos e atua na Medicina Nuclear com radioisótopos.
    - Cuida do acolhimento humano e biossegurança.
  ],
  card(title: "Tecnólogo em Radiologia", icon: "💻")[
    - Gestão hospitalar de setores de imagem, protocolos avançados em PET-CT e hemodinâmica.
  ],
  card(title: "Físico Médico", icon: "🔬")[
    - Cálculos matemáticos de blindagem, dosimetria de pacientes e calibração de detectores.
  ],
  card(title: "Supervisor de Proteção Radiológica", icon: "⚛️")[
    - Credenciado pela CNEN para responder pela segurança legal de clínicas, usinas e indústrias.
  ]
)

#pagebreak()

// ==========================================
// SLIDE 30: CONCLUSÃO & DEBATE
// ==========================================
#align(center + horizon)[
  #act-badge("Encerramento & Debate", color: rgb("#38bdf8"))
  #v(0.6cm)
  #text(size: 30pt, weight: "bold", fill: rgb("#ffffff"))[A Ciência Que Transforma o Mundo]
  #v(0.4cm)
  #text(size: 18pt, fill: rgb("#cbd5e1"))[A radioatividade não é uma gosma verde dos desenhos,\ mas sim a energia íntima da matéria posta a serviço da vida.]
  #v(1cm)
  #block(
    fill: rgb("#13223f"),
    stroke: 1pt + rgb("#38bdf8"),
    radius: 8pt,
    inset: 16pt,
    width: 70%,
    [
      #text(size: 18pt, weight: "bold", fill: rgb("#38bdf8"))[🎙️ Agora a palavra é de vocês!]\
      #v(6pt)
      #text(size: 15pt, fill: rgb("#e2e8f0"))[Dúvidas, mitos, curiosidades sobre exames ou carreiras?]
    ]
  )
  #v(1cm)
  #text(size: 13pt, fill: rgb("#94a3b8"))[*Técnico em Radiologia* | Senac Campinas]
]
