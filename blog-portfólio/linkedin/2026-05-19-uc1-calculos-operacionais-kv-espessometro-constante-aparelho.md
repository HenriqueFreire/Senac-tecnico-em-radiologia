# 📱 Post LinkedIn — UC1: A Matemática da Radiologia — kV, mAs e a Fórmula que Todo Técnico Precisa Dominar

## 📌 Texto Principal (Versão Programada com Link Direto no Post)

Radiologia não é "apertar um botão e torcer". É matemática aplicada ao corpo humano.

Antes de qualquer disparo, o técnico em radiologia faz um cálculo de física que determina tudo: a dose que o paciente receberá, a nitidez da imagem e se será possível visualizar uma fratura de 2 mm na trabécula óssea.

O ponto de partida é o espessômetro (caliper): mede-se a espessura exata do segmento anatômico no trajeto do raio central. Com esse valor em mãos, aplica-se a fórmula fundamental:

📐 kV = (2 × e) + C

Onde *e* é a espessura em cm e *C* é a constante do aparelho (valor padrão de referência: 30 na mesa/estativa com grade Bucky).

Depois, para calcular o mAs — que define a quantidade de fótons e a densidade da imagem — usamos o CMR (Constante de Miliamperagem Regional):

📊 mAs = kV × CMR
• Osso: CMR = 1,0
• Tecidos moles (abdômen/pelve): CMR = 0,8
• Pulmões: CMR = 0,05

E por que 0,05 para tórax? Porque o parênquima pulmonar é repleto de ar — baixíssima densidade — e precisa de pouquíssimos fótons. Mais que isso e a imagem "queima". Aí entra o segredo do tórax: usar 300–400 mA (alta corrente) para que o tempo de exposição caia para menos de 0,01 segundos — congelando o batimento cardíaco na imagem.

🔗 Artigo completo com tabela de 15 estruturas anatômicas, 3 casos práticos resolvidos passo a passo e o mapa de bordo do técnico:
https://henriquefreire.github.io/posts/uc1-calculos-operacionais-kv-espessometro-constante-aparelho/

#Radiologia #FisicaMedica #TecnicoEmRadiologia #CalculosOperacionais #ProtecaoRadiologica #ALARA #Senac #RoadToCRTR #DiagnosticoPorImagem

---

## 🖼️ Mídia Anexa (Opções para publicação)
* **Opção 1 (Recomendada — Imagem Única)**: `blog-portfólio/blog/assets/img/posts/uc1-calculos-operacionais-tabela-kv-mas.jpg` *(Tabela de espessuras anatômicas e formulações matemáticas de kV e mAs da aula)*
* **Opção 2 (Carrossel PDF de 3 Slides)**:
  1. Slide 1: `uc1-calculos-operacionais-tabela-kv-mas.jpg` (Fórmula kV = 2e + C e Espessômetro)
  2. Slide 2: `uc1-fator-exposicao.jpg` (Tabela de CMR por Região: 1,0 / 0,8 / 0,05)
  3. Slide 3: `uc1-calculos-operacionais-tabela-kv-mas.jpg` (3 Casos Práticos Resolvidos)
