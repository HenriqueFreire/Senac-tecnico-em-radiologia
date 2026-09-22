// ROTEIRO E GUIA DO APRESENTADOR: ELEMENTOS RADIOATIVOS
// Formato: A4 Editorial / Manual Pedagógico
// Técnico em Radiologia - Senac Campinas

#set page(
  paper: "a4",
  margin: (x: 2cm, top: 2.2cm, bottom: 2.2cm),
  header: context [
    #if counter(page).get().first() > 1 [
      #set text(font: "Liberation Sans", size: 8.5pt, fill: rgb("#64748b"))
      #grid(
        columns: (1fr, 1fr),
        align: (left, right),
        [⚛ *Roteiro de Apresentação* | Elementos Radioativos no Cotidiano e na Saúde],
        [Senac Campinas --- Técnico em Radiologia]
      )
      #v(-2pt)
      #line(length: 100%, stroke: 0.4pt + rgb("#cbd5e1"))
    ]
  ],
  footer: context [
    #set text(font: "Liberation Sans", size: 8.5pt, fill: rgb("#64748b"))
    #line(length: 100%, stroke: 0.4pt + rgb("#cbd5e1"))
    #v(2pt)
    #grid(
      columns: (1fr, 1fr),
      align: (left, right),
      [Guia do Palestrante / Ensino Médio],
      [Página *#counter(page).display("1 de 1", both: true)*]
    )
  ]
)

#set text(font: "Liberation Sans", fill: rgb("#1e293b"), size: 10pt)
#set par(justify: true, leading: 0.65em)

#let script-box(time: none, body) = {
  block(
    fill: rgb("#f8fafc"),
    stroke: 1pt + rgb("#cbd5e1"),
    inset: 10pt,
    radius: 6pt,
    width: 100%,
    [
      #grid(
        columns: (1fr, auto),
        align: (left, right),
        text(weight: "bold", size: 10.5pt, fill: rgb("#0284c7"))[🎙️ Roteiro de Fala (O que dizer em sala):],
        if time != none [ #text(size: 9pt, fill: rgb("#64748b"), weight: "bold")[⏱ #time] ]
      )
      #v(4pt)
      #text(fill: rgb("#0f172a"), style: "italic")[#body]
    ]
  )
}

#let visual-box(body) = {
  block(
    fill: rgb("#eff6ff"),
    stroke: (left: 3pt + rgb("#3b82f6")),
    inset: (x: 10pt, y: 7pt),
    radius: (right: 4pt),
    width: 100%,
    [
      #text(weight: "bold", size: 9.5pt, fill: rgb("#1d4ed8"))[🖥️ Conteúdo Projetado no Slide:]\
      #v(2pt)
      #text(size: 9pt, fill: rgb("#1e3a8a"))[#body]
    ]
  )
}

#let stage-note(body) = {
  block(
    fill: rgb("#fefce8"),
    stroke: (left: 3pt + rgb("#eab308")),
    inset: (x: 10pt, y: 6pt),
    radius: (right: 4pt),
    width: 100%,
    [
      #text(weight: "bold", size: 9.5pt, fill: rgb("#a16207"))[🎭 Dica de Palco & Condução Pedagógica:]\
      #v(2pt)
      #text(size: 8.5pt, fill: rgb("#713f12"))[#body]
    ]
  )
}

#let slide-block(num, title, act: "ATO I", time: "01:00 min", visual, speech, stage) = {
  v(0.2cm)
  block(
    width: 100%,
    stroke: 0.5pt + rgb("#e2e8f0"),
    radius: 6pt,
    inset: 9pt,
    fill: rgb("#ffffff"),
    breakable: false,
    [
      #grid(
        columns: (auto, 1fr),
        gutter: 8pt,
        align: horizon,
        box(fill: rgb("#0284c7"), radius: 4pt, inset: (x: 6pt, y: 3pt), text(fill: white, weight: "bold", size: 8.5pt)[SLIDE #num]),
        text(weight: "bold", size: 11pt, fill: rgb("#0f172a"))[#title]
      )
      #v(4pt)
      #visual-box(visual)
      #v(4pt)
      #script-box(time: time, speech)
      #v(4pt)
      #stage-note(stage)
    ]
  )
  v(0.15cm)
}

// ==========================================
// CAPA / CABEÇALHO DO DOCUMENTO
// ==========================================

#align(center)[
  #box(fill: rgb("#e0f2fe"), radius: 4pt, inset: (x: 10pt, y: 4pt), text(fill: rgb("#0369a1"), weight: "bold", size: 9pt)[MATERIAL DE APOIO DO PALESTRANTE --- TÉCNICO EM RADIOLOGIA])
  #v(0.4cm)
  #text(size: 22pt, weight: "bold", fill: rgb("#0f172a"))[Manual de Apresentação & Roteiro Completo]
  #v(0.2cm)
  #text(size: 14pt, fill: rgb("#0284c7"), weight: "medium")[O Fascinante Universo dos Elementos Radioativos: Do Cotidiano à Saúde]
  #v(0.4cm)
  #line(length: 50%, stroke: 1pt + rgb("#cbd5e1"))
  #v(0.3cm)
]

#grid(
  columns: (1fr, 1fr, 1fr),
  gutter: 10pt,
  block(fill: rgb("#f1f5f9"), inset: 8pt, radius: 4pt)[
    #text(weight: "bold", size: 8.5pt, fill: rgb("#475569"))[PÚBLICO-ALVO]\
    #text(size: 9.5pt, weight: "medium")[Estudantes do Ensino Médio (1º ao 3º ano)]
  ],
  block(fill: rgb("#f1f5f9"), inset: 8pt, radius: 4pt)[
    #text(weight: "bold", size: 8.5pt, fill: rgb("#475569"))[DURAÇÃO ESTIMADA]\
    #text(size: 9.5pt, weight: "medium")[35 a 45 min (+ 10 min de debate)]
  ],
  block(fill: rgb("#f1f5f9"), inset: 8pt, radius: 4pt)[
    #text(weight: "bold", size: 8.5pt, fill: rgb("#475569"))[INSTITUIÇÃO]\
    #text(size: 9.5pt, weight: "medium")[Senac Campinas (Área da Saúde)]
  ]
)

#v(0.4cm)

== 1. Diretrizes Metodológicas e Estratégia Pedagógica

Este roteiro foi desenhado especificamente para conduzir uma apresentação dinâmica, interativa e rigorosamente alinhada com as competências da Base Nacional Comum Curricular (BNCC) para as Ciências da Natureza no Ensino Médio.

*Pilares de Condução:*
+ *Quebra do Medo Inicial (Ganchos do Cotidiano):* O público jovem frequentemente associa radioatividade a desastres apocalípticos ou resíduos industriais verdes e gosmentos. A primeira parte do roteiro desmonta esse estigma mostrando que a radioatividade é natural e habita as bananas, as castanhas e a bancada da cozinha.
+ *Didática Visual Humanizada:* Em vez de focar precocemente em equações diferenciais, o roteiro utiliza analogias mecânicas tangíveis: a "sala cheia de crianças" (cargas que se repelem), o "átomo estressado" (núcleo instável que precisa desabafar), a "bola de canhão" (partícula alfa) e o "laser de energia" (radiação gama).
+ *Conexão Vocacional e Prática:* A terceira etapa ancora todo o conhecimento teórico na realidade de trabalho dos Técnicos em Radiologia e equipes de Medicina Nuclear, demonstrando o uso de radioisótopos para salvar vidas (PET-CT com antimatéria, Tecnécio hospitalar e Iodo na tireoide).

#v(0.3cm)

== 2. Resumo Estrutural em 3 Atos

#table(
  columns: (auto, 1.5fr, 3fr),
  stroke: 0.5pt + rgb("#cbd5e1"),
  fill: (col, row) => if row == 0 { rgb("#f1f5f9") } else { white },
  align: (center, left, left),
  [*Ato*], [*Tema Central*], [*Slides & Conteúdo Abordado*],
  [I], [*Você É Radioativo!*\ _(Átomos & Tabela)_], [Slides 1 a 9: Banana, detectores, granito, forças no núcleo, relação prótons/nêutrons e fronteira $Z >= 83$.],
  [II], [*A Alquimia do Decaimento*\ _(Física Nuclear)_], [Slides 10 a 19: Alfa, Beta, Gama, blindagens, transmutação real, cascata do urânio, radônio, meia-vida e Carbono-14.],
  [III], [*A Ciência Que Salva Vidas*\ _(Medicina & Proteção)_], [Slides 20 a 30: Reatores, Gerador de Tecnécio ("Cafeteira Atômica"), PET-CT com antimatéria, Iodo-131, Césio-137, princípio ALARA e carreiras.]
)



== 3. Roteiro Integral Slide a Slide (Script & Instruções)

#slide-block(
  1,
  "Capa & Provocação Inicial",
  act: "ATO I",
  time: "01:15 min",
  [
    - Título: O Fascinante Universo dos Elementos Radioativos
    - Provocação: "Você Sabia Que Tem Material Radioativo na Sua Casa Agora Mesmo?"
    - Subtítulo: Da Cozinha à Medicina Nuclear: Como Átomos Instáveis Salvam Vidas
    - Identificação: Técnico em Radiologia --- Senac Campinas --- Turma 2.26
  ],
  [
    "Bom dia, pessoal! Quando a maioria das pessoas ouve a palavra 'radioatividade', o que costuma vir à cabeça? Quase sempre pensamos em monstros de filmes, na bomba atômica, no acidente de Chernobyl ou naquele barril verde brilhante que aparece nos Simpsons. Mas se eu disser para vocês que a radioatividade não é uma gosma verde, não é invenção humana e que, neste exato segundo, você tem materiais radioativos na sua cozinha, na sua sala e até dentro do seu próprio corpo? Hoje nós vamos abrir a cortina do mundo invisível da física nuclear e descobrir como o coração dos átomos funciona, por que eles se transformam sozinhos e como essa ciência é usada todos os dias nos hospitais para salvar milhares de vidas!"
  ],
  [
    Comece com energia alta e postura acolhedora. Faça uma pausa de 3 segundos após perguntar "o que vem à cabeça?" e deixe alguns alunos responderem em voz alta antes de revelar a provocação da cozinha.
  ]
)

#slide-block(
  2,
  "O Mapa da Nossa Viagem (Sumário dos 3 Atos)",
  act: "ATO I",
  time: "01:00 min",
  [
    - Ato I: Você É Radioativo! (Bananas, granito, a estrutura do átomo e a Tabela Periódica).
    - Ato II: A Alquimia do Decaimento (Alfa, Beta, Gama, blindagens e meia-vida das moedas).
    - Ato III: A Ciência Que Salva Vidas (Gerador de Tecnécio, antimatéria no PET-CT, lições de segurança).
  ],
  [
    "Para desvendar esse mistério, dividimos nosso encontro em três paradas estratégicas. Primeiro, vamos investigar coisas do nosso dia a dia e entender o que acontece dentro do átomo. No segundo bloco, vamos ver a verdadeira alquimia da natureza: átomos que mudam de nome sozinhos e o relógio que mede a idade da Terra. E, por fim, vamos vestir a luva, entrar no hospital e aprender como médicos e técnicos usam antimatéria para caçar tumores e como nos protegemos com segurança total."
  ],
  [
    Aponte para cada um dos três blocos no slide. Deixe clara a promessa: ninguém vai sair da sala com medo infundado de radiação.
  ]
)

#slide-block(
  3,
  "A Cozinha Atômica (Bananas, Castanhas e Detectores)",
  act: "ATO I",
  time: "01:30 min",
  [
    - Banana: Fonte de Potássio. A cada 10.000 átomos, 1 é o isótopo radioativo Potássio-40 ($""^40 "K"$).
    - Castanha-do-Pará: Raízes profundas absorvem Rádio-226 ($""^226 "Ra"$) natural do solo.
    - Detector de Fumaça: Pastilha microscópica com Amerício-241 ($""^241 "Am"$) ioniza o ar.
  ],
  [
    "Vamos começar pela cozinha. Quem aqui comeu uma banana essa semana? Parabéns, você ingeriu átomos radioativos! O potássio é fundamental para os nossos batimentos cardíacos e nervos, mas na natureza existe uma versão dele chamada Potássio-40, que é levemente instável e dispara partículas dentro de nós o tempo todo. E se você gosta de castanha-do-pará, saiba que as árvores na Amazônia puxam do solo traços de Rádio-226. Já no teto de muitas casas e prédios, existe o detector de fumaça iônico: dentro dele há uma semente minúscula de Amerício-241, um elemento sintético que ioniza o ar para soar o alarme ao menor sinal de fogo. A radiação já convive com a gente!"
  ],
  [
    Peça para quem comeu banana levantar a mão. O tom deve ser leve e bem-humorado, quebrando imediatamente a tensão do tema.
  ]
)



#slide-block(
  4,
  "Granito, Relógios Antigos e Louças Fluorescentes",
  act: "ATO I",
  time: "01:15 min",
  [
    - Pias de Granito e Tijolos: Minerais com traços de Urânio e Tório naturais da crosta.
    - Relógios dos Anos 1920-1950: Ponteiros pintados com tinta de Rádio fosforescente.
    - Vidro de Vaselina: Copos e cerâmicas antigas com óxido de Urânio (brilham sob luz negra).
    - O calor interno do magma é mantido pelo decaimento radioativo de Urânio e Tório!
  ],
  [
    "E não para por aí. Sabe a pia de granito da cozinha ou o piso de mármore? Eles vêm de rochas vulcânicas profundas que contêm pequenas frações de Urânio e Tório desde a formação do nosso planeta. Se você visitar a casa dos seus bisavós, pode achar relógios antigos cujos ponteiros brilhavam verde no escuro por causa de tinta com Rádio, ou taças antigas de vidro esverdeado feitas com óxido de Urânio. Mas calma: não precisa jogar a pia fora nem parar de comer banana! A dose dessas coisas é tão baixinha que nosso corpo lida com ela com facilidade. Mas por que esses átomos emitem radiação? Vamos olhar para dentro deles."
  ],
  [
    Enfatize com clareza: radiação de fundo natural existe desde que o planeta surgiu. Não é motivo de alarme, é a geologia em ação.
  ]
)

#slide-block(
  5,
  "O Átomo por Dentro: Eletrosfera e Núcleo",
  act: "ATO I",
  time: "01:00 min",
  [
    - Eletrosfera: Nuvem gigante de elétrons negativos ($-$), quase totalmente vazia.
    - Núcleo Central: Onde se concentra mais de 99,9% de toda a massa do átomo.
    - Moradores do Núcleo: Prótons (positivos $+$) e Nêutrons (neutros, sem carga).
  ],
  [
    "Lembram das aulas de química? O átomo é como um estádio de futebol gigantesco: a arquibancada inteira e o gramado vazio são a eletrosfera, onde elétrons levinhos giram sem parar. Bem no centro do campo de futebol, do tamanho de uma bolinha de gude, fica o núcleo. Só que essa bolinha de gude concentra praticamente todo o peso do estádio inteiro! Dentro do núcleo vivem dois tipos de partículas: os prótons, que têm carga elétrica positiva, e os nêutrons, que são neutros."
  ],
  [
    Use as mãos para simular o tamanho do estádio vs. a bolinha de gude. Esta metáfora fixa instantaneamente o conceito de densidade nuclear.
  ]
)

#slide-block(
  6,
  "A Sala Cheia: O Cabo de Guerra Nuclear",
  act: "ATO I",
  time: "01:30 min",
  [
    - O Problema Elétrico: Prótons são positivos. Pela física clássica, cargas iguais se repelem ($+ <-> +$).
    - Metáfora: Vinte pessoas irritadas espremidas num elevador minúsculo querendo explodir para fora.
    - A Solução: A Força Nuclear Forte --- a força mais potente do universo, agindo como uma supercola.
    - Os Nêutrons: Pacificadores que grudam os prótons sem adicionar mais carga elétrica positiva.
  ],
  [
    "Aqui começa o grande drama da física. Se cargas positivas se odeiam e se repelem com uma força absurda, como é que dezenas de prótons conseguem ficar espremidos juntos dentro de um espaço minúsculo? Pela física tradicional, o núcleo deveria explodir no mesmo instante! O que segura o núcleo é a chamada Força Nuclear Forte. Ela é a força mais poderosa do universo inteiro, mas tem um defeito grave: tem braços muito curtos. Se o núcleo crescer demais, ela perde o alcance nas bordas. É aí que entram os nêutrons: eles funcionam como os 'pacificadores' da sala, entrando no meio dos prótons para grudar todo mundo com força forte sem trazer mais carga positiva para a briga!"
  ],
  [
    Faça o gesto de tentar juntar dois ímãs com polos iguais. Destaque que sem os nêutrons a matéria simplesmente não existiria.
  ]
)

#slide-block(
  7,
  "O Átomo Estressado: O Que É Decaimento Radioativo?",
  act: "ATO I",
  time: "01:20 min",
  [
    - Átomo Estável (Tranquilo): Proporção harmônica prótons/nêutrons. Ex: Carbono-12 ($6"p" \/ 6"n"$).
    - Átomo Instável (Estressado): Excesso de nêutrons ou prótons. Ex: Carbono-14 ($6"p" \/ 8"n"$).
    - Decaimento: O núcleo ejeta matéria ou energia para desabafar o estresse e se estabilizar.
  ],
  [
    "Imagine uma balança. Quando a quantidade de prótons e nêutrons está em harmonia, o átomo é 100% estável. É o caso do Carbono-12 do nosso corpo: 6 prótons e 6 nêutrons, tudo calmo, ele vive bilhões de anos. Mas e se a gente enfiar dois nêutrons a mais nele? Ele vira Carbono-14. Esses dois nêutrons extras desequilibram a balança; o núcleo treme, fica estressado e desconfortável. O que uma pessoa faz quando está superestressada? Desabafa! O átomo faz a mesma coisa: ele cospe matéria e energia para fora até reencontrar a paz. Esse processo de descarregar o estresse nuclear é o que chamamos de Decaimento Radioativo!"
  ],
  [
    Mantenha a analogia do estresse. Ela humaniza o conceito abstrato de instabilidade termodinâmica nuclear.
  ]
)



#slide-block(
  8,
  "Onde Moram na Tabela Periódica? (A Fronteira Z >= 83)",
  act: "ATO I",
  time: "01:15 min",
  [
    - Elementos Leves ($Z = 1$ a $82$): Do Hidrogênio ao Chumbo. A maioria atinge estabilidade.
    - A Fronteira Crítica ($Z >= 83$): A partir do Bismuto e Polônio, o núcleo ficou volumoso demais.
    - Conclusão: Nenhum elemento com 83 ou mais prótons é estável. Todos são naturalmente radioativos!
  ],
  [
    "Agora olhem para a Tabela Periódica na parede da escola. Até o elemento número 82, que é o Chumbo, os núcleos são de tamanho pequeno a médio. Quase todos encontram uma receita de nêutrons para ficarem estáveis. Mas quando passamos do número 83 --- que é o Bismuto e o Polônio ---, a sala de aula ficou cheia demais! Imagine colocar 83, 90 ou 92 pessoas dentro do elevador. Não há quantidade de nêutrons no mundo que consiga acalmar essa briga. Por isso, todos os elementos pesados da tabela periódica, como o Urânio e o Rádio, são 100% radioativos por pura imposição da natureza!"
  ],
  [
    Mostre na Tabela Periódica onde fica o Chumbo ($Z=82$) como a "fronteira segura". Acima dele, é o território dos gigantes instáveis.
  ]
)

#slide-block(
  9,
  "Reação Química vs. Reação Nuclear",
  act: "ATO I",
  time: "01:10 min",
  [
    - Reação Química: Troca de elétrons na eletrosfera. O átomo NUNCA muda de nome.
    - Reação Nuclear: Ocorre no núcleo profundo. O átomo TRANSMUTA em outro elemento químico!
    - Energia: Reação nuclear libera milhões de vezes mais energia por grama do que reações químicas.
  ],
  [
    "Guardem bem essa diferença, porque ela cai no ENEM e nos vestibulares! Numa reação química normal, como queimar uma folha de papel ou acender o fogão, os átomos apenas trocam de parceiros na eletrosfera; o carbono continua sendo carbono. Na física nuclear, a coisa é muito mais profunda: a reação acontece dentro do núcleo. Quando o núcleo cospe partículas, ele muda de número atômico e se transforma em outro elemento químico completamente novo! É a alquimia real acontecendo. E como é que o átomo cospe esse estresse? Vamos para o Ato II!"
  ],
  [
    Dê ênfase na palavra "transmutação". É o gancho de curiosidade perfeito para a transição para o Ato II.
  ]
)

#slide-block(
  10,
  "O Átomo se Acalma: Os 3 Projéteis Nucleares",
  act: "ATO II",
  time: "01:00 min",
  [
    - Para aliviar o estresse, o núcleo utiliza três modos principais de ejeção:
    - 1. Partícula Alfa ($alpha$): A bola de canhão pesada ($2"p" + 2"n"$).
    - 2. Partícula Beta ($beta$): A bala de revólver leve e supersônica (elétron ou pósitron).
    - 3. Radiação Gama ($gamma$): O feixe de pura energia eletromagnética (laser invisível).
  ],
  [
    "Quando o núcleo instável resolve descarregar sua energia, ele não dispara de qualquer jeito. Ele tem no seu arsenal três 'armas' fundamentais: a partícula Alfa, a partícula Beta e a radiação Gama. Cada uma delas tem uma massa diferente, uma velocidade diferente e causa efeitos biológicos totalmente distintos. Vamos conhecer uma por uma com analogias bem fáceis."
  ],
  [
    Mostre na lousa ou na tela os 3 símbolos gregos: $alpha$, $beta$ e $gamma$.
  ]
)

#slide-block(
  11,
  "Partícula Alfa (α): A Bola de Canhão Pesada",
  act: "ATO II",
  time: "01:30 min",
  [
    - Bloco maciço com 2 prótons e 2 nêutrons ($""_2^4 "He"^(2+)$). Núcleo do gás Hélio.
    - Elevadíssima massa e carga elétrica dupla positiva ($+2$).
    - Barrada por uma simples folha de papel de caderno ou pela camada morta da nossa pele!
    - Perigo Real: Se inalada (poeira) ou ingerida, explode diretamente nas células vivas internas!
  ],
  [
    "A partícula Alfa é a bola de canhão da física nuclear. Ela é formada por um pacote maciço de 2 prótons e 2 nêutrons juntos --- exatamente o núcleo de um átomo de Hélio. Por ser tão grande e pesada, ela viaja trombando em todas as moléculas de ar e perde fôlego em poucos centímetros. Uma simples folha de papel de caderno ou a camada externa de células mortas da nossa pele barram a partícula alfa com facilidade! Ela nem consegue encostar nas suas células vivas. Mas atenção: se você respirar poeira com emissores alfa ou engolir água contaminada, essa bola de canhão explode direto dentro do seu pulmão ou estômago, causando estragos severos. Por fora, calma; por dentro, perigo!"
  ],
  [
    Segure uma folha de papel no ar para mostrar a espessura. Deixe claro o contraste: blindagem externa simples vs. perigo biológico interno.
  ]
)



#slide-block(
  12,
  "Partícula Beta (β): A Bala Leve e Rápida",
  act: "ATO II",
  time: "01:20 min",
  [
    - Elétron ultraveloz ($beta^-$) ou pósitron de antimatéria ($beta^+$) cuspido do núcleo.
    - Origem: Um nêutron estressado se divide, vira próton e arremessa o elétron ($n arrow p + e^-$).
    - Atravessa a folha de papel! É barrada por folha de papel alumínio ou chapa de acrílico.
  ],
  [
    "O segundo projétil é a partícula Beta. Aqui não é uma bola pesada; é uma bala de revólver leve e ultrarrápida. Mas peraí: como é que sai um elétron de dentro do núcleo, se lá dentro só moram prótons e nêutrons? A mágica é que um nêutron estressado se divide, transforma-se em um próton e arremessa um elétron a 90% da velocidade da luz para fora do átomo! O papel já não segura a bala Beta: ela fura o papel e entra alguns milímetros na pele. Para pará-la, precisamos de uma chapa de papel alumínio de cozinha ou uma placa grossa de plástico acrílico."
  ],
  [
    Explique o paradoxo do elétron nuclear com calma. É um dos momentos em que os alunos mais arregalam os olhos de curiosidade.
  ]
)

#slide-block(
  13,
  "Radiação Gama (γ): O Laser de Pura Energia",
  act: "ATO II",
  time: "01:15 min",
  [
    - Não é matéria: fóton de luz invisível de frequência altíssima.
    - O "suspiro de alívio" do núcleo após a ejeção de partículas.
    - Poder de penetração extremo: atravessa papel, alumínio, roupas e o corpo humano inteiro!
    - Barrada apenas por paredes espessas de chumbo ou concreto baritado denso.
  ],
  [
    "E a terceira forma é a Radiação Gama. Ela não tem massa, não tem peso e não tem carga elétrica: é pura onda eletromagnética, como se fosse um raio laser de luz invisível com energia gigantesca. Ela surge como um 'suspiro' de relaxamento do núcleo. Por não ter corpo físico, a radiação gama quase não esbarra nas moléculas: ela atravessa o papel, atravessa o alumínio e atravessa o seu corpo de um lado a outro como se fôssemos feitos de vidro! Para frear um feixe gama, precisamos de escudos densos: lâminas pesadas de chumbo ou paredes maciças de concreto com barita."
  ],
  [
    Compare a radiação gama com a luz visível: ambas são fótons, mas o gama tem milhões de vezes mais frequência e energia.
  ]
)

#slide-block(
  14,
  "Resumo Visual de Blindagens",
  act: "ATO II",
  time: "00:50 min",
  [
    - Infográfico comparativo:
    - Alfa ($alpha$) -> Barrada por Papel / Pele
    - Beta ($beta$) -> Atravessa Papel -> Barrada por Folha de Alumínio / Plástico
    - Gama ($gamma$) -> Atravessa Papel e Alumínio -> Atenuada por Paredão de Chumbo / Concreto
  ],
  [
    "Olhem bem para este esquema visual na tela: gravem essa imagem mental! A folha de papel segura a bola de canhão Alfa. A folha de alumínio ou o plástico segura a bala Beta. E só o paredão de chumbo consegue cansar e diminuir o raio laser Gama. Cada tipo de radiação exige uma barreira diferente!"
  ],
  [
    Passe 30 segundos deixando a turma fixar visualmente o slide. Peça para repetirem mentalmente: papel, alumínio, chumbo.
  ]
)

#slide-block(
  15,
  "Transmutação Real: O Átomo Que Muda de Nome",
  act: "ATO II",
  time: "01:25 min",
  [
    - Urânio vira Tório (Emissão Alfa): $""_92^238 "U" arrow ""_90^234 "Th" + ""_2^4 alpha$ (perde 2 prótons).
    - Carbono vira Gás Nitrogênio (Emissão Beta): $""_6^14 "C" arrow ""_7^14 "N" + beta^-$ (ganha 1 próton).
    - O sonho milenar dos alquimistas acontecendo espontaneamente na natureza!
  ],
  [
    "E agora, veja a coisa mais fantástica da física nuclear: as Leis da Transmutação! Quando o Urânio-238 cospe uma partícula alfa, ele perde 2 prótons. O que acontece quando você muda o número de prótons? Você muda o elemento químico! O Urânio deixa de ser urânio e vira Tório-234. Quando o Carbono-14 dispara uma partícula beta, seu nêutron virou um próton a mais: de 6 prótons ele pula para 7. Quem tem 7 prótons na tabela? O gás Nitrogênio! A matéria sólida virou gás diante dos nossos olhos. O sonho dos alquimistas acontece na natureza todos os dias!"
  ],
  [
    Escreva no quadro ou aponte os números sobrescritos e subscritos para mostrar que a soma das massas e cargas antes e depois é rigorosamente igual.
  ]
)



#slide-block(
  16,
  "A Cascata do Urânio & O Perigo do Gás Radônio",
  act: "ATO II",
  time: "01:30 min",
  [
    - O Urânio-238 passa por 14 decaimentos sucessivos até virar Chumbo-206 estável.
    - O Vilão Silencioso: Radônio-222 ($""^222 "Rn"$) surge como um gás nobre no meio da cascata.
    - Emana de rochas e porões; ao ser inalado, decai com partículas alfa no pulmão.
    - 2ª maior causa de câncer de pulmão no mundo (segundo a OMS).
  ],
  [
    "Só que o Urânio não fica calmo logo no primeiro disparo. Ele inicia uma cascata de 14 transmutações em cadeia: vira Tório, vira Protactínio, vira Rádio... até que, no meio do caminho, vira Radônio-222. E o Radônio é perigoso por uma razão simples: ele é um gás! Ele se desprende das pedras do solo e sobe pelas rachaduras do chão. Em países frios com porões fechados sem ventilação, as pessoas respiram esse gás sem cheiro e sem cor. Lá dentro dos pulmões, o Radônio cospe partículas alfa na parede dos brônquios. Segundo a OMS, ele é a segunda maior causa de câncer pulmonar no mundo, só perdendo para o cigarro!"
  ],
  [
    Mencione por que no Brasil o risco é menor (casas mais abertas e ventiladas), mas destaque a importância em minas e edificações subterrâneas.
  ]
)

#slide-block(
  17,
  "O Mistério das 100 Moedas: Meia-Vida (T½)",
  act: "ATO II",
  time: "01:30 min",
  [
    - Experimento Mental: Jogar 100 moedas para cima. Moedas que caírem 'Cara' decaíram e saem.
    - 1ª rodada: Sobram ~50 moedas. 2ª rodada: ~25 moedas. 3ª rodada: ~12 ou 13 moedas.
    - Definição: Meia-vida é o tempo para metade dos átomos de uma amostra decaírem.
  ],
  [
    "Agora vamos entender o relógio do átomo com um joguinho mental bem simples. Imaginem que eu tenho uma caixa com 100 moedas. Eu chacoalho a caixa e jogo todas no chão. As que derem 'cara' decaíram e eu tiro da mesa. As que derem 'coroa' continuam no jogo. Em média, quantas sobram na primeira jogada? Metade: 50! Se eu jogar de novo essas 50, sobram 25. Se jogar de novo, sobram cerca de 12. Esse tempo que demora para metade dos átomos decaírem é a famosa Meia-Vida! Não dá para saber qual moeda individual vai dar cara, mas a matemática do grupo inteiro é perfeitamente previsível."
  ],
  [
    Se tiver moedas ou fichas reais, chacoalhe na mão para criar som. É a metáfora mais sólida para probabilidade quântica no Ensino Médio.
  ]
)

#slide-block(
  18,
  "A Escala Cósmica das Meias-Vidas",
  act: "ATO II",
  time: "01:15 min",
  [
    - Flúor-18 ($""^18 "F"$): 110 minutos -> Exame PET-CT no hospital.
    - Tecnécio-99m ($""^(99m) "Tc"$): 6 horas -> Cintilografia (paciente vai para casa livre de dose).
    - Iodo-131 ($""^131 "I"$): 8 dias -> Tratamento de tireoide.
    - Carbono-14 ($""^14 "C"$): 5.730 anos -> Datação fóssil.
    - Urânio-238 ($""^238 "U"$): 4,5 bilhões de anos -> A idade do planeta Terra!
  ],
  [
    "E vejam a diversidade incrível dos elementos: a natureza tem meias-vidas para todos os gostos! O Flúor-18 dura menos de 2 horas --- é uma corrida contra o tempo para o exame de câncer. O Tecnécio dura 6 horas: tempo suficiente para o paciente fazer o exame e ir dormir limpo em casa. Já o Carbono-14 demora 5.730 anos para cair pela metade, perfeito para medir fósseis da história humana. E o Urânio-238 tem meia-vida de 4,5 bilhões de anos --- exatamente a idade da Terra. Metade de todo o Urânio que existia quando a Terra nasceu ainda está aqui decaindo embaixo dos nossos pés!"
  ],
  [
    Destaque o abismo temporal: de minutos em um hospital até bilhões de anos no manto da Terra.
  ]
)



#slide-block(
  19,
  "O Cronômetro do Carbono-14",
  act: "ATO II",
  time: "01:20 min",
  [
    - Ser vivo come e respira -> Absorve Carbono-14 continuamente, mantendo nível constante.
    - Ao morrer: O fornecimento cessa no ato!
    - O Carbono-14 começa a decair sem reposição ($T_(1/2) = 5.730" anos"$).
    - Medindo quanto resta, calcula-se a data exata da morte do organismo.
  ],
  [
    "Como os arqueólogos sabem que uma múmia tem 3.000 anos ou que uma pintura em caverna tem 10.000 anos? Graças ao Carbono-14! Enquanto você está vivo, você come plantas e animais e respira o ar. A proporção de Carbono-14 no seu corpo é idêntica à da atmosfera. Mas no dia em que o organismo morre, ele para de comer. A partir daquele instante, o relógio é acionado: o Carbono-14 preso no corpo vai decaindo sem reposição. Se os cientistas acham um osso com apenas metade do Carbono-14 original, sabem na hora que aquele animal morreu há exatos 5.730 anos! O átomo funciona como um cronômetro fóssil cósmico."
  ],
  [
    Faça uma pergunta rápida: "Se acharmos um pedaço de carvão fóssil com 25% do Carbono-14, quantos anos ele tem?" (Resposta: 2 meias-vidas = 11.460 anos).
  ]
)

#slide-block(
  20,
  "A Forja Nuclear: Onde Fabricamos Radioisótopos?",
  act: "ATO III",
  time: "01:25 min",
  [
    - Por que não usar elementos da natureza nos hospitais? Porque duram bilhões de anos!
    - 1. Reatores Nucleares (ex: IPEN em SP): Bombardeio de nêutrons -> Molibdênio-99 e Iodo-131.
    - 2. Ciclotrons Médicos (no subsolo do hospital): Aceleram prótons contra água especial -> Flúor-18.
  ],
  [
    "Entramos agora no Ato III: a medicina! Por que os médicos não usam os elementos radioativos da natureza nos hospitais? Porque os da natureza duram milhões de anos; se alguém tomasse uma injeção disso, ficaria emitindo radiação para sempre! A medicina precisa de átomos que durem apenas algumas horas ou dias. E onde fabricamos esses átomos sob medida? Em dois lugares: nos Reatores Nucleares de Pesquisa (como o do IPEN aqui em São Paulo), que quebram o Urânio para extrair Molibdênio e Iodo, e nos Ciclotrons --- aceleradores circulares instalados no subsolo dos hospitais que disparam prótons a velocidades quase da luz para sintetizar o Flúor-18 do exame de câncer."
  ],
  [
    Ressalte o papel da ciência brasileira citando o IPEN/CNEN no campus da USP em São Paulo.
  ]
)

#slide-block(
  21,
  "A 'Cafeteira Atômica': O Gerador de Tecnécio",
  act: "ATO III",
  time: "01:30 min",
  [
    - Gerador Hospitalar ($""^99 "Mo" arrow ""^(99m) "Tc"$): Cilindro blindado de chumbo com Molibdênio-99.
    - Decaimento contínuo gerando Tecnécio-99m ($T_(1/2) = 6"h"$).
    - Extração Matinal (Eluição): O técnico passa soro fisiológico, extrai apenas o Tecnécio solúvel e prepara a dose.
    - Aplicação: Mapeia coração, ossos, cérebro e rins na cintilografia.
  ],
  [
    "Vocês sabiam que o setor de Medicina Nuclear tem uma espécie de 'cafeteira atômica' que prepara átomos novinhos em folha todas as manhãs no hospital? É o gerador de Tecnécio! O reator nuclear manda para o hospital um pote superpesado e blindado de chumbo com Molibdênio-99 lá dentro. Conforme o Molibdênio decai, ele gera o elemento-filho: o Tecnécio-99m. Toda manhã, o profissional encaixa um frasco de soro fisiológico estéril: assim como a água passa pelo pó e extrai o café fresco, o soro passa pela coluna mineral, 'lava' apenas o Tecnécio recém-formado e sai em uma seringa blindada pronto para uso. O paciente recebe a dose, o Tecnécio se liga ao órgão que o médico quer estudar e emite fótons que acendem perfeitamente na máquina de cintilografia!"
  ],
  [
    Use a analogia da cafeteira com entusiasmo e naturalidade: ela conecta a extração química a uma imagem cotidiana dos alunos, tornando a física nuclear compreensível e acolhedora.
  ]
)



#slide-block(
  22,
  "O PET-CT e a Antimatéria no Diagnóstico de Câncer",
  act: "ATO III",
  time: "01:40 min",
  [
    - Paciente recebe glicose marcada com Flúor-18 ($""^18 "F-FDG"$).
    - Tumores consomem açúcar vorazmente e captam o radiofármaco.
    - O Flúor emite um Pósitron ($beta^+$) --- antimatéria real!
    - Aniquilação: Pósitron colide com elétron -> 2 fótons gama emitidos a exatos 180°!
    - Imagem tomográfica em 3D de altíssima precisão anatômica e metabólica.
  ],
  [
    "Aqui está a tecnologia mais futurista da medicina atual: o exame PET-CT usa antimatéria de verdade! O técnico liga o Flúor-18 em uma molécula de glicose e injeta na veia do paciente. As células de câncer se multiplicam com tanta pressa que são famintas por açúcar: elas engolem a glicose radioativa na hora. Aí a física quântica entra em ação: o Flúor-18 dispara um pósitron --- que é a antimatéria do elétron! Esse pósitron anda menos de 1 milímetro e colide com um elétron do corpo. No choque, matéria e antimatéria se aniquilam e se transformam em dois feixes de luz disparados em sentidos opostos, a 180 graus. O anel do tomógrafo registra esses disparos simultâneos e desenha um mapa 3D perfeito mostrando se o câncer está vivo e onde ele está escondido!"
  ],
  [
    Faça o gesto das mãos se chocando e abrindo em linha reta ($180^circle$). É a representação visual perfeita da física de aniquilação par.
  ]
)

#slide-block(
  23,
  "O Míssil Biológico do Iodo-131",
  act: "ATO III",
  time: "01:15 min",
  [
    - Afinidade Química: A tireoide absorve praticamente todo o iodo do corpo humano.
    - Cápsula Terapêutica: Paciente ingere Iodo-131 ($""^131 "I"$).
    - Tratamento: Partículas Beta ($beta^-$) disparam a curto alcance, queimando as células tumorais por dentro.
  ],
  [
    "E quando precisamos tratar em vez de apenas tirar foto? Entra em cena o Iodo-131. A nossa glândula tireoide tem uma atração química irresistível por iodo: ela absorve praticamente todo o iodo que comemos no sal de cozinha. Os cientistas pensaram: 'E se a gente usar esse apetite da tireoide contra o câncer?'. O paciente engole uma cápsula com Iodo-131; o remédio vai direto para a tireoide. Lá dentro, ele começa a atirar partículas beta. Como a partícula beta tem curto alcance, ela queima e destrói as células doentes por dentro, sem necessidade de cortes, cirurgias abertas ou dano aos outros órgãos!"
  ],
  [
    Destaque a elegância da farmacologia nuclear: usar a biologia natural do órgão como guia para a radiação curativa.
  ]
)

#slide-block(
  24,
  "Energia Nuclear: A Força de uma Pastilha",
  act: "ATO III",
  time: "01:15 min",
  [
    - Uma pastilha de Urânio (5g) = 1.000 kg de carvão ou 565 L de petróleo.
    - Fissão nuclear sem queima de hidrocarbonetos: Zero emissão de dióxido de carbono ($"CO"_2$).
    - A fumaça branca na chaminé é apenas vapor de água pura do resfriamento!
  ],
  [
    "E fora do hospital, como os elementos radioativos alimentam o mundo? Nas usinas nucleares! Uma pastilha de dióxido de urânio do tamanho da pontinha do seu dedo mindinho produz a mesma quantidade de energia elétrica que queimar 1 tonelada inteira de carvão ou 565 litros de petróleo. E o melhor para o meio ambiente: uma usina nuclear não solta fumaça preta e não emite gases de efeito estufa. Aquela fumacinha branca que sai das chaminés gigantescas é apenas vapor d'água pura evaporando de um circuito de resfriamento!"
  ],
  [
    Mostre a ponta do dedo mindinho para dar escala física ao tamanho da pastilha de urânio.
  ]
)



#slide-block(
  25,
  "Irradiação vs. Contaminação (Conceito Vital)",
  act: "ATO III",
  time: "01:25 min",
  [
    - Tabela comparativa:
    - Irradiação: Tomar sol / luz de lâmpada. Ao sair da sala, você NÃO passa radiação para ninguém!
    - Contaminação: Sujar-se de graxa ou pó. Enquanto o material estiver na pele, você emite radiação!
    - Raio X e tomografia são irradiações: desligou a máquina, o paciente está 100% livre.
  ],
  [
    "Prestem muita atenção neste slide, porque ele tira um dos maiores medos da população. Existe uma diferença gigante entre ser IRRADIADO e estar CONTAMINADO. Irradiação é como tomar banho de sol ou ficar embaixo de uma lâmpada acesa: a luz passa por você, mas quando você sai do sol, você não sai brilhando no escuro nem queima quem encostar em você. Fazer um raio X no hospital é irradiação pura: a máquina desligou, você está 100% livre. Já contaminação é como sujar a mão de graxa: o pó ou líquido radioativo grudou na sua pele ou foi engolido. Enquanto você não lavar e limpar essa graxa, você carrega a fonte consigo. E essa diferença nos leva ao acidente mais famoso do Brasil."
  ],
  [
    Dê bastante ênfase a esta distinção. É o erro conceitual mais comum entre alunos e familiares de pacientes.
  ]
)

#slide-block(
  26,
  "O Trevo ☢️ e a Lição do Césio-137 em Goiânia (1987)",
  act: "ATO III",
  time: "01:45 min",
  [
    - Aparelho de radioterapia abandonado em clínica demolida.
    - Catadores abriram a marretadas a cápsula de chumbo e acharam Cloreto de Césio-137 (pó azul no escuro).
    - O fascínio causou contaminação maciça e 4 mortes agudas.
    - Regra de Ouro: Viu o Trevo Amarelo ☢️ em sucata? NUNCA TOQUE, NUNCA ABRA E CHAME A DEFESA CIVIL!
  ],
  [
    "Em 1987, em Goiânia, aconteceu o maior acidente radiológico do mundo fora de usinas nucleares. Um aparelho de radioterapia antigo foi abandonado em uma clínica demolida. Dois catadores de sucata encontraram a peça de chumbo e a arrombaram a marretadas para vender o metal. Lá dentro, havia uma cápsula com Césio-137. O pó de césio emitia um brilho azulado misterioso e mágico no escuro. As pessoas acharam lindo, levaram para casa, passaram na pele como purpurina e mostraram para a família. O resultado foi uma contaminação severa que causou quatro mortes agudas e exigiu a descontaminação de bairros inteiros pela CNEN. A grande lição que fica: a radiação é fantástica, mas exige respeito! Se você algum dia encontrar uma peça metálica com o símbolo do Trevo Amarelo ☢️ em algum ferro-velho ou terreno, NUNCA encoste e NUNCA tente abrir: chame imediatamente a Defesa Civil!"
  ],
  [
    Mantenha o tom sério e solene. Conte a história com respeito às vítimas e firmeza na orientação cidadã preventiva.
  ]
)

#slide-block(
  27,
  "O Princípio da Fogueira (ALARA na Prática)",
  act: "ATO III",
  time: "01:20 min",
  [
    - Como não se queimar na fogueira em noite fria?
    - 1. TEMPO: Fique o menor tempo necessário perto da fonte.
    - 2. DISTÂNCIA: Dê passos para trás! Dobrar a distância reduz a dose para 1/4 (Lei do Inverso do Quadrado).
    - 3. BLINDAGEM: Use biombos plumbíferos, vidros com chumbo e EPIs adequados.
  ],
  [
    "E como os técnicos e médicos trabalham todos os dias com isso sem adoecer? Usando o princípio ALARA, que nós chamamos carinhosamente de 'Regra da Fogueira'. Se você estiver na praia em volta de uma fogueira de acampamento, como faz para não se queimar? Primeiro: você não fica horas com a mão no fogo (TEMPO curto). Segundo: você dá dois passos para trás (DISTÂNCIA --- afastar-se reduz a intensidade drasticamente pela lei do inverso do quadrado). E terceiro: se o calor estiver forte demais, você coloca uma tábua ou escudo na frente (BLINDAGEM). É assim que garantimos risco zero no hospital!"
  ],
  [
    Gesticule os 3 pilares contando nos dedos: Tempo, Distância e Blindagem.
  ]
)



#slide-block(
  28,
  "Biossegurança: Por Que NUNCA Dobrar Aventais de Chumbo!",
  act: "ATO III",
  time: "01:25 min",
  [
    - Estrutura: Manta interna de borracha flexível com pó e óxidos de chumbo.
    - O Efeito da Dobra: Causa microfissuras e trincas internas invisíveis a olho nu.
    - Risco: A radiação vaza diretamente pelas frestas trincadas sem que ninguém perceba!
    - Protocolo Estrito: Guardar exclusivamente em cabides apropriados e testar sob raios X todo ano.
  ],
  [
    "Aqui vai uma regra de ouro sagrada que aprendemos no laboratório do Senac e que todo técnico leva para a vida: por que aventais de chumbo NUNCA podem ser dobrados? Por fora eles parecem um tecido grosso normal, mas por dentro existe uma manta de borracha misturada com pó de chumbo. Se alguém dobrar o avental para guardar na gaveta ou sentar em cima dele, a borracha de chumbo por dentro racha e quebra, abrindo rachaduras que você não enxerga a olho nu! Quando o profissional veste um avental trincado, os raios passam direto pelas frestas e atingem a tireoide ou a medula. Avental de chumbo fica sempre pendurado em cabides próprios esticados e passa por teste de imagem todo ano!"
  ],
  [
    Este ponto é uma marca registrada de excelência técnica do curso do Senac. Fale com orgulho profissional e rigor de biossegurança.
  ]
)

#slide-block(
  29,
  "Carreiras: O Futuro da Imagem e da Física Nuclear",
  act: "ATO III",
  time: "01:15 min",
  [
    - Técnico em Radiologia: Opera equipamentos tomográficos, atua na Medicina Nuclear e acolhe o paciente.
    - Tecnólogo em Radiologia: Gestão hospitalar, protocolos avançados em PET-CT e hemodinâmica.
    - Físico Médico: Cálculos de dosimetria, radioterapia e calibração de detectores.
    - Supervisor de Proteção Radiológica (CNEN): Responsável legal pela segurança de clínicas e usinas.
  ],
  [
    "E para onde esse conhecimento pode levar vocês no mercado de trabalho? O setor de diagnóstico por imagem e medicina nuclear é um dos que mais crescem no mundo! Vocês podem ser Técnicos em Radiologia operando essas máquinas e cuidando do acolhimento humano do paciente; Tecnólogos gerando imagens de altíssima definição em PET-CT; Físicos Médicos calculando com precisão milimétrica a dose para destruir um tumor; ou Supervisores de Radioproteção credenciados pela CNEN para gerenciar usinas e instalações industriais. É uma carreira que une física de ponta, tecnologia digital e o prazer diário de salvar vidas!"
  ],
  [
    Olhe nos olhos dos alunos do 3º ano do Ensino Médio. Vários estão decidindo vestibular ou curso técnico; mostre a empregabilidade real do setor.
  ]
)

#slide-block(
  30,
  "Conclusão & Abertura para Perguntas da Turma",
  act: "ATO III",
  time: "01:00 min",
  [
    - Mensagem Final: A radioatividade é uma força colossal da natureza que, dominada com ciência e ética, salva vidas diariamente.
    - Agradecimento: Equipe de Diagnóstico por Imagem e Radioproteção --- Senac Campinas.
    - Espaço Aberto: Dúvidas, mitos e curiosidades da turma.
  ],
  [
    "Para fechar o nosso encontro de hoje, espero que vocês saiam desta sala olhando para a tabela periódica e para a comida da sua casa com outros olhos. A radioatividade não é um bicho-papão: ela faz parte do nosso planeta e, nas mãos de profissionais dedicados e capacitados, é uma das maiores aliadas da medicina moderna contra as doenças mais graves. Muito obrigado pela atenção de todos, e agora o microfone está aberto para as dúvidas e curiosidades de vocês!"
  ],
  [
    Aplauda a turma, abra os braços e incentive as perguntas dizendo: "Podem perguntar qualquer coisa, desde Godzilla e Simpsons até como funciona o exame do hospital!"
  ]
)

#pagebreak()

== 4. Tabela de Referência Rápida dos Radioisótopos Citados

#table(
  columns: (1.2fr, 1fr, 1fr, 2fr),
  stroke: 0.5pt + rgb("#cbd5e1"),
  fill: (col, row) => if row == 0 { rgb("#f1f5f9") } else if calc.odd(row) { rgb("#f8fafc") } else { white },
  align: (center, center, center, left),
  [*Radioisótopo*], [*Símbolo*], [*Meia-Vida ($T_(1/2)$)*], [*Aplicação Principal / Onde Encontrar*],
  [Potássio-40], [$""^40 "K"$], [1,25 bi anos], [Alimentos cotidianos (bananas) e interior do corpo humano.],
  [Rádio-226], [$""^226 "Ra"$], [1.600 anos], [Castanhas-do-Pará e ponteiros de relógios antigos (década de 1930).],
  [Amerício-241], [$""^241 "Am"$], [432 anos], [Detectores de fumaça residenciais e prediais.],
  [Carbono-14], [$""^14 "C"$], [5.730 anos], [Datação arqueológica de fósseis e matéria orgânica fóssil.],
  [Radônio-222], [$""^222 "Rn"$], [3,8 dias], [Gás radioativo emanado de solos e rochas graníticas.],
  [Urânio-238], [$""^238 "U"$], [4,5 bi anos], [Crosta terrestre, combustível nuclear e datação da Terra.],
  [Molibdênio-99], [$""^99 "Mo"$], [66 horas], [Elemento-pai no gerador hospitalar (eluição diária do Tecnécio-99m).],
  [Tecnécio-99m], [$""^(99m) "Tc"$], [6 horas], [Cintilografias diagnósticas (80% dos exames nucleares).],
  [Flúor-18], [$""^18 "F"$], [110 minutos], [Exames de PET-CT em oncologia (emissor de pósitrons).],
  [Iodo-131], [$""^131 "I"$], [8 dias], [Terapia contra o câncer de tireoide e hipertireoidismo.],
  [Césio-137], [$""^137 "Cs"$], [30 anos], [Fontes industriais e históricas (acidente de Goiânia em 1987).]
)

#v(0.4cm)

== 5. Glossário Essencial para o Apresentador

- *Força Nuclear Forte:* A mais intensa força fundamental da física. Age a distâncias subatômicas (< $10^(-15) "m"$) colando prótons e nêutrons no núcleo e superando a repulsão eletrostática.
- *Decaimento Radioativo:* Transformação espontânea de um núcleo atômico instável com emissão de partículas ($alpha$, $beta$) ou ondas eletromagnéticas ($gamma$).
- *Transmutação:* Conversão de um elemento químico em outro pela alteração do número de prótons ($Z$) no núcleo atômico.
- *Meia-Vida Física ($T_(1/2)$):* Período de tempo necessário para que a atividade de uma amostra radioativa decaia para metade do seu valor inicial.
- *Irradiação:* Exposição de um corpo à radiação ionizante sem que haja contato físico ou incorporação da substância radioativa.
- *Contaminação:* Presença indesejada de material radioativo sobre superfícies, peles, roupas ou no interior do organismo.
- *Princípio ALARA:* Acrônimo para _As Low As Reasonably Achievable_ (Tão baixo quanto razoavelmente exequível). Rege a radioproteção moderna através da tríade Tempo, Distância e Blindagem.

#v(0.4cm)

== 6. Referências Técnicas e Bibliográficas

- *BONTRAGER, Kenneth L.; LAMPIGNANO, John P.* _Manual de Técnicas Radiográficas e Base Anatômica_. 9ª ed. Rio de Janeiro: Elsevier, 2018.
- *BUSHONG, Stewart C.* _Radiologic Science for Technologists: Physics, Biology, and Protection_. 12ª ed. St. Louis: Mosby, 2020.
- *CNEN (Comissão Nacional de Energia Nuclear).* _Norma CNEN NN 3.01: Diretrizes Básicas de Proteção Radiológica_. Resolução CNEN 164/14.
- *ANVISA (Agência Nacional de Vigilância Sanitária).* _Resolução RDC nº 611/2022: Estabelece os requisitos sanitários para a organização e o funcionamento de serviços de radiologia diagnóstica ou intervencionista_.
- *TAUZZI, B.* _Engenharia Detalhada: O que é Material Radioativo? Você sabia que tem material radioativo em casa?_ Canal Engenharia Detalhada (YouTube), 2023.
