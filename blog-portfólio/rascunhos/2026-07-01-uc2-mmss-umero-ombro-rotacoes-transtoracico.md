---
layout: post
title: "UC2 — Membros Superiores IV: Úmero e Articulação do Ombro — Rotinas AP com Rotações, Perfil Transtorácico e Radiologia de Trauma"
date: 2026-07-01 19:00:00 -0300
categories: [Técnico em Radiologia, UC2 - Membros Superiores e Inferiores]
tags: [radiologia, membros superiores, umero, ombro, articulacao glenoumeral, rotacoes de ombro, metodo de grashey, perfil transtoracico, metodo de lawrence, fratura de colo cirurgico, biosseguranca, alara]
description: "Guia técnico aprofundado sobre o exame radiográfico de úmero e articulação do ombro: biomecânica da tríade rotacional (neutra, externa e interna), o método de Grashey para o AP verdadeiro, a técnica de borramento respiratório no perfil transtorácico de Lawrence e biossegurança."
image:
  path: /assets/img/posts/uc2-ombro-articulacao-glenoumeral-anatomia.jpg
  alt: "Esquema anatômico da articulação glenoumeral e cavidade glenoidal do ombro"
---

A articulação escapuloumeral (glenoumeral) e o segmento do **úmero** constituem a região de maior amplitude de movimento de todo o corpo humano. A capacidade de posicionar a mão em quase qualquer ponto do espaço tridimensional depende diretamente de um complexo arranjo articular no qual uma cabeça umeral hemisférica volumosa apoia-se contra uma cavidade glenoidal rasa — cuja área de contato cobre menos de um terço da superfície da cabeça do úmero.

Essa tremenda mobilidade cobra um preço biomecânico alto: a articulação do ombro é a mais frequentemente luxada do organismo humano, e a região do **colo cirúrgico do úmero** é um sítio notório de fraturas por fragilidade em pacientes idosos com osteopenia ou osteoporose.

Nas aulas teóricas e práticas de Membros Superiores no laboratório de radiologia do Senac, estudamos a fundo como a técnica radiográfica deve se adaptar aos limites do paciente: desde a execução refinada da **tríade de rotações do ombro (neutra, externa e interna)** para avaliação minuciosa dos tubérculos umerais, passando pelo **Método de Grashey** (AP verdadeiro com articulação aberta), até a incidência do **Perfil Transtorácico (Método de Lawrence)**, onde a técnica de borramento respiratório (*autotomografia*) permite enxergar o úmero fraturado através de toda a densidade óssea do tórax.

---

## 🦴 1. Anatomia Osteoarticular e Biomecânica Funcional do Ombro

A articulação do ombro é uma sinovial esferoide (enartrose), formada por:
1. **Cabeça do Úmero**: Superfície articular semiesférica e lisa, voltada medialmente, superiormente e ligeiramente para trás.
2. **Cavidade Glenoidal da Escápula**: Depressão rasa piriforme na margem lateral da escápula, ampliada e aprofundada marginalmente pelo **lábio glenoidal (*labrum*)**, uma estrutura fibrocartilagínea vital para a estabilidade estática.
3. **Manguito Rotador**: Quatro músculos e tendões profundos (supraespinhal, infraespinhal, redondo menor e subescapular) que exercem a estabilização dinâmica primária, comprimindo ativamente a cabeça umeral dentro da glenóide durante os movimentos do braço.

![Anatomia da Articulação Glenoumeral e Escápula](/assets/img/posts/uc2-ombro-articulacao-glenoumeral-anatomia.jpg)
*Figura 1: Anatomia da articulação glenoumeral (esquerda) e da escápula em perfil lateral (direita), demonstrando a cavidade glenoidal, acrômio, processo coracoide e o alinhamento da cabeça umeral.*

### Acidentes Ósseos Críticos do Úmero

* **Colo Anatômico**: Sulco oblíquo raso situado imediatamente adjacente à margem articular da cabeça; marca a inserção da cápsula articular sinovial.
* **Colo Cirúrgico**: Região afilada da metáfise umeral logo abaixo dos tubérculos maior e menor. É a zona de maior fragilidade mecânica e o local mais comum de fraturas clínicas (daí o nome *\"cirúrgico\"*).
* **Tubérculo Maior**: Grande proeminência na face lateral do úmero proximal, onde se inserem os tendões do supraespinhal, infraespinhal e redondo menor.
* **Tubérculo Menor**: Proeminência menor na face anterior do úmero, local de inserção do músculo subescapular.
* **Sulco Intertubercular (Goteira Bicipital)**: Depressão profunda entre os dois tubérculos que aloja o tendão da cabeça longa do músculo bíceps braquial.
* **Tuberosidade Deltoidea**: Elevação rugosa em formato de V na face lateral média da diáfise, onde se fixa o robusto músculo deltoide.

---

## 🎯 2. A Tríade de Rotações do Ombro em AP: Neutra, Externa e Interna

Na rotina clínica de ombro, a simples incidência em Anteroposterior varia drasticamente em seu valor diagnóstico dependendo da rotação aplicada ao membro superior:

```mermaid
flowchart TD
    subgraph Rot_Ext["1. AP com Rotação EXTERNA (Supinação)"]
        E1["Mão supinada, epicôndilos paralelos ao filme"] --> E2["Tubérculo Maior projetado em perfil lateral verdadeiro"]
        E2 --> E3["Sulco intertubercular anteriorizado"]
        E3 --> E4["Avaliação de calcificações no tendão supraespinhal"]
    end

    subgraph Rot_Int["2. AP com Rotação INTERNA (Pronação)"]
        I1["Dorso da mão encostado na coxa, epicôndilos perpendiculares"] --> I2["Tubérculo Menor projetado em perfil medial verdadeiro"]
        I2 --> I3["Tubérculo Maior sobrepõe-se à cabeça umeral"]
        I3 --> I4["Pesquisa de Lesão de Hill-Sachs e inserção do subescapular"]
    end

    subgraph Rot_Neu["3. AP com Rotação NEUTRA (Trauma / Repouso)"]
        N1["Palma voltada para o corpo, epicôndilos a 45°"] --> N2["Posição fisiológica antálgica em pacientes com dor"]
        N2 --> N3["Visão panorâmica sem estresse articular forçado"]
    end
```

### Tabela Comparativa das Rotações de Ombro em AP

| Parâmetro | Rotação Externa | Rotação Interna | Rotação Neutra |
|:---|:---|:---|:---|
| **Posição da Mão** | Supinada (palma voltada para frente) | Pronada (dorso da mão apoiado na coxa) | Palma apoiada contra a coxa lateral |
| **Epicôndilos Umerais** | Rigorosamente paralelos ao chassi | Perpendiculares ao plano do chassi | Oblíquos a aproximadamente $45^\circ$ |
| **Tubérculo Maior** | Em perfil lateral pleno, sem sobreposição | Superposto ao centro da cabeça umeral | Projetado anterolateralmente |
| **Tubérculo Menor** | Anteriorizado, não visível de perfil | Em perfil medial verdadeiro | Superposto, indistinto |
| **Indicação Clínica** | Tendinite calcárea do supraespinhal | Lesão de Hill-Sachs, manguito rotador | Trauma agudo, suspeita de luxação/fratura |

> ⚠️ **Atenção em Trauma Agudo de Ombro**:  
> Se o paciente chega com queixa de trauma agudo, queda ou luxação, **NUNCA force rotação interna ou externa**. O exame inicial deve ser realizado **exclusivamente em rotação neutra** para não deslocar fragmentos de fratura nem agravar lesões de tecidos moles ou do plexo braquial.

---

## 📐 3. O AP Verdadeiro de Ombro: Método de Grashey

Um erro clássico de interpretação radiológica ocorre quando se espera ver a interlinha articular do ombro aberta em um AP simples. No plano anatômico, a escápula não é paralela ao tórax coronal: ela repousa na curvatura posterior da caixa torácica em um ângulo de **$35^\circ$ a $45^\circ$ anterolateral**.

Por isso, no AP de ombro convencional com paciente plano contra o chassi, a cavidade glenoidal é projetada obliquamente, fazendo com que sua margem anterior e posterior se sobreponham à cabeça do fêmur/úmero.

```mermaid
flowchart LR
    subgraph Grashey["Método de Grashey (AP Verdadeiro da Articulação Glenoumeral)"]
        G1["Paciente obliquado 35° a 45° em direção ao lado examinado"] --> G2["Corpo da escápula fica rigorosamente paralelo ao filme"]
        G2 --> G3["Raio central incide perpendicular à cavidade glenoidal"]
        G3 --> G4["Espaço articular glenoumeral perfeitamente ABERTO"]
        G4 --> G5["Visualização nítida de artrose, perda de espaço e impacto"]
    end
```

* **Posicionamento**: Paciente em pé (ou decúbito dorsal), rodando o tronco em $35^\circ$ a $45^\circ$ em direção ao ombro afetado (a escápula do lado de interesse repousa plana contra o estativo mural).
* **Raio Central**: Perpendicular à articulação glenoumeral (aproximadamente $5\\text{ cm}$ medial e inferior à borda superolateral do ombro).
* **Critério de Qualidade**: Espaço articular entre a cabeça umeral e a cavidade glenoidal completamente livre de sobreposição; rebordo anterior e posterior da glenóide projetados em uma linha única.

---

## 🩻 4. Rotina Técnica: Úmero (AP e Perfil)

O exame do úmero exige a visibilização inegociável de duas articulações vizinhas: a **articulação do ombro (proximal)** e a **articulação do cotovelo (distal)**.

### A. Úmero em AP

* **Receptor de Imagem**: $35 \\times 43\\text{ cm}$ longitudinal no Bucky mural (ou chassi direto se o paciente estiver acamado).
* **Posição do Paciente**: De pé ou em decúbito dorsal, com o braço ligeiramente abduzido para afastar o úmero das costelas.
* **Alinhamento**: Mão supinada; a linha interepicondilar do cotovelo deve estar paralela ao plano do chassi.
* **Raio Central**: Perpendicular ao ponto médio da diáfise umeral.
* **Critérios de Qualidade**:
  * Inclusão clara de todo o úmero, da cabeça umeral até os epicôndilos do cotovelo.
  * Tubérculo maior demonstrado em perfil lateral.
  * Espaço articular do cotovelo e ombro adequadamente alinhados.

### B. Úmero em Perfil (Lateromedial não traumático)

* **Posicionamento**: Cotovelo fletido a $90^\circ$, mão pronada com a palma encostada no abdômen. A linha interepicondilar fica perpendicular ao filme.
* **Raio Central**: Perpendicular ao terço médio do úmero.
* **Critérios de Qualidade**: Epicôndilos umerais sobrepostos; tuberosidade deltoidea e tubérculo menor em perfil medial.

---

## 🚨 5. Perfil Transtorácico de Úmero: Método de Lawrence e a Técnica de Borramento

Quando um paciente é vítima de um trauma grave no braço (suspeita de fratura diafisária ou de colo cirúrgico), é impossível e desumano solicitar que ele fita o cotovelo a $90^\circ$ e rode o braço para dentro. Qualquer movimento pode desviar os fragmentos ósseos ou lacerar o nervo radial e a artéria braquial profunda.

A solução radiológica para obter a imagem em perfil sem tocar no braço fraturado é o **Perfil Transtorácico (Método de Lawrence)**:

```mermaid
graph LR
    subgraph Disposicao["Arranjo do Método de Lawrence"]
        Tubo["Ampola de Raios X (Lado Oposto)"] --> Torax["Tórax do Paciente"]
        Torax --> Umero_Fraturado["Úmero Fraturado (Encostado no Chassi)"]
        Umero_Fraturado --> Bucky["Grade Bucky Mural"]
    end
```

### Protocolo de Execução do Método de Lawrence

1. **Posição do Paciente**: Em ortostase (ou sentado/maca), com a face lateral do ombro/braço afetado apoiada firmemente contra o Bucky mural.
2. **Braço Contralateral (Não Afetado)**: O paciente eleva completamente o braço são acima da cabeça, apoiando o antebraço sobre o crânio. Isso retira o ombro oposto e a clavícula sadia da linha de projeção.
3. **Alinhamento e Centralização**: O raio central entra horizontalmente pelo tórax contralateral, incidindo no nível do colo cirúrgico do úmero afetado.
4. **Angulação de Ajuste**: Se o paciente não conseguir elevar totalmente o braço são, o tubo pode ser angulado de $10^\circ$ a $15^\circ$ cefálico para evitar a sobreposição do ombro contralateral.

### 💨 A Técnica de Respiração (*Autotomografia* ou Borramento Respiratório)

Como o feixe de raios X precisa atravessar todas as costelas, o parênquima pulmonar e os vasos torácicos antes de atingir o úmero de interesse, as estruturas torácicas sobrepostas poderiam prejudicar a visualização do traço de fratura.

Para eliminar esse problema, utiliza-se a técnica de **borramento por respiração**:
* Ajusta-se o gerador para uma corrente baixa ($mA \\approx 50$) associada a um **tempo longo de exposição (2 a 3 segundos)**.
* Instrui-se o paciente: *\"Faça respirações curtas, lentas e suaves durante o disparo\"*.
* **O Efeito Físico**: O movimento contínuo da caixa torácica e dos pulmões durante os $2-3\\text{ segundos}$ borra completamente as costelas e os campos pleuropulmonares na imagem. Como o úmero afetado permanece absolutamente imóvel encostado no estativo, ele aparece nítido e em perfil perfeito através do tórax borrado!

---

## ⚡ 6. Fatores Técnicos, Dosimetria e Radioproteção ALARA

A densidade muscular do ombro (deltoide, trapézio e peitoral) e a massa do tronco no perfil transtorácico impõem desafios distintos de dosimetria:

### Fatores de Exposição e Cálculo de Tensão ($kV$)

Fórmula fundamental:

$$kV = 2e + C$$

* **Ombro AP (com Potter-Bucky mural)**: Espessura $e = 12\\text{ cm}$ a $16\\text{ cm}$; constante com grade $C \\approx 30$.
  $$kV = (2 \\times 14) + 30 = 28 + 30 = 58\\text{ kV}$$
  Faixa operacional usual em sistemas digitais (CR/DR): **$65\\text{ kV}$ a $70\\text{ kV}$** com $12\\text{ a }18\\text{ mAs}$.
* **Perfil Transtorácico (Método de Lawrence)**: Atravessa todo o tórax coronal adulto ($e \\approx 30\\text{ cm}$ a $35\\text{ cm}$).
  $$kV = (2 \\times 32) + 30 = 64 + 30 = 94\\text{ kV}$$
  Faixa operacional recomendada: **$75\\text{ kV}$ a $85\\text{ kV}$** com mAs elevado ($50\\text{ a }75\\text{ mAs}$), obtido por tempo longo de $2{,}0\\text{ a }3{,}0\\text{ s}$ para possibilitar o borramento.

### Práticas de Biossegurança e ALARA

1. **Proteção da Glândula Tireoide**: Devido à proximidade direta do feixe primário com a região cervical em exames de ombro e clavícula, o uso de **protetor de tireoide com blindagem mínima de $0{,}5\\text{ mm Pb}$** é fortemente recomendado, desde que posicionado sem obscurecer a extremidade acromial e a junção glenoumeral.
2. **Avental de Chumbo Gonadal**: Paciente em ortostase deve utilizar avental plumbífero cobrindo a região gonadal para conter a radiação espalhada descendente proveniente do tronco.
3. **Colimação Restrita**: Colimar rigorosamente aos limites anatômicos da articulação escapuloumeral, evitando irradiar desnecessariamente o pulmão adjacente e o mediastino nos exames rotineiros de ombro.

---

## 📋 7. Guia Rápido de Posicionamento para Bancada

| Exame / Incidência | Chassi / Grade | Posição do Paciente | Raio Central (RC) | Ponto Chave de Aceitação |
|:---|:---:|:---|:---|:---|
| **Úmero AP** | $35\\times 43$ c/ Bucky | De pé, braço abduzido, mão supinada, epicôndilos paralelos | Perpendicular ao ponto médio da diáfise | Inclusão de ombro e cotovelo; tubérculo maior lateral |
| **Úmero Perfil** | $35\\times 43$ c/ Bucky | Cotovelo a $90^\circ$, mão na cintura, epicôndilos perpendiculares | Perpendicular à diáfise umeral | Epicôndilos sobrepostos; perfil puro do úmero |
| **Úmero Transtorácico** | $35\\times 43$ c/ Bucky | Lateral estrito, braço são elevado, úmero afetado no Bucky | Horizontal através do tórax (técnica $2-3\\text{ s}$) | Diáfise e colo cirúrgico visíveis através de tórax borrado |
| **Ombro AP Rotação Ext.** | $24\\times 30$ c/ Bucky | Em pé, mão supinada, epicôndilos paralelos | Perpendicular, $2\\text{ cm}$ inferior ao processo coracoide | Tubérculo maior em perfil lateral verdadeiro |
| **Ombro AP Rotação Int.** | $24\\times 30$ c/ Bucky | Em pé, dorso da mão na coxa, epicôndilos perpendiculares | Perpendicular ao coracoide | Tubérculo menor em perfil medial verdadeiro |
| **Ombro AP Verdadeiro (Grashey)** | $24\\times 30$ c/ Bucky | Tronco obliquado $35^\circ-45^\circ$ para o lado afetado | Perpendicular à interlinha articular | Espaço articular glenoumeral totalmente aberto |

---

## 📱 Publicação para o LinkedIn (Autoridade Técnica & Excelência Operacional)

---

**Como radiografar o perfil de um úmero com fratura grave sem movimentar o braço do paciente?** 🩻💡

Em salas de emergência hospitalar, fraturas de úmero e do colo cirúrgico são ocorrências comuns — especialmente em pacientes idosos após quedas da própria altura. Nesses cenários, solicitar que a pessoa faça o perfil convencional (fletindo o cotovelo e rodando o braço contra o corpo) é perigoso, extremamente doloroso e contraindicado, pois pode lacerar o nervo radial e a artéria braquial profunda.

Durante as aulas práticas e teóricas da UC2 no curso Técnico em Radiologia do Senac, aprendemos como a física e a técnica radiográfica resolvem esse impasse de forma magistral através do **Perfil Transtorácico (Método de Lawrence)** e da **técnica de borramento respiratório (*autotomografia*)**:

1️⃣ **O Desafio Geométrico:**  
Posicionamos o lado afetado encostado no Bucky mural, o paciente eleva o braço sadio sobre a cabeça e direcionamos o feixe de raios X horizontalmente através de toda a caixa torácica.

2️⃣ **O Efeito Físico do Borramento:**  
Para evitar que costelas, pulmões e vasos cubram o traço de fratura, utilizamos uma técnica especial: baixa corrente (mA) combinada a um tempo longo de disparo (2 a 3 segundos), instruindo o paciente a respirar suave e continuamente durante a exposição. O movimento respiratório borra todas as estruturas do tórax, enquanto o úmero — imóvel contra o estativo — surge limpo, nítido e em perfil perfeito!

3️⃣ **A Tríade de Rotações no Ombro em AP:**  
Quando avaliamos o ombro, cada rotação tem uma finalidade diagnóstica precisa:
* **Rotação Externa**: Projeta o tubérculo maior em perfil lateral e investiga calcificações do supraespinhal.
* **Rotação Interna**: Revela o tubérculo menor em perfil medial e pesquisa a Lesão de Hill-Sachs (típica de luxações anteriores recidivantes).
* **Rotação Neutra**: A posição de segurança em trauma agudo, onde forçar rotações é terminantemente proibido.

4️⃣ **Método de Grashey (AP Verdadeiro):**  
A escápula repousa obliquada a 35°–45° no tórax. Para enxergar a interlinha articular glenoumeral aberta e sem sobreposições da cavidade glenóide, o corpo do paciente deve ser rodado para colocar a escápula paralela ao receptor.

Dominar os fundamentos da anatomia funcional e saber quando adaptar a técnica clássica para proteger o paciente é o que define um técnico em radiologia de alto nível.

No artigo completo do meu blog, apresento o guia de posicionamento detalhado, diagramas biomecânicos e diretrizes de dosimetria com Potter-Bucky.

Confira o artigo técnico completo no link do 1º comentário! 👇

#Radiologia #TecnicoEmRadiologia #DiagnosticoPorImagem #Umero #Ombro #ArticulacaoGlenoumeral #MetodoDeLawrence #MetodoDeGrashey #TraumaRadiologico #Biosseguranca #ALARA #Senac
