---
title: "UC3: Visão Radiográfica de Tórax — Anatomia Sistemática (PA e Perfil) e Prática no Console Digital (DR)"
date: 2026-11-24 09:00:00 -0300
categories: [UC3, Tórax e Sistema Respiratório]
tags: [uc3, visao-radiografica, torax-pa, torax-perfil, anatomia-radiologica, console-dr, phantom, radiologia-digital, bontrager, senac, controle-de-qualidade]
description: "Laboratório de Visão Radiográfica de Tórax na UC3 do Senac: mapeamento anatômico de 14 estruturas em PA e 12 no Perfil Esquerdo, operação prática da workstation de Radiologia Digital (DR) com phantom antropomórfico e critérios de controle de qualidade de imagem."
mermaid: true
math: true
image:
  path: /assets/img/posts/uc3-console-dr-aquisicao-phantom.jpg
  alt: Workstation do console digital de raios-X DR no laboratório com simulação de tórax em phantom
---

Na formação do técnico em radiologia, existe uma fronteira clara entre **executar uma rotina de posicionamento** e **desenvolver uma verdadeira visão radiográfica**. Enquanto a primeira habilidade consiste em posicionar o paciente e selecionar fatores de exposição, a segunda exige a capacidade crítica de ler a imagem digital recém-formada no monitor da workstation, identificar cada reparo anatômico, quantificar a adequação da dose e decidir com segurança se o exame atende aos critérios diagnósticos ou requer ajuste.

Na aula prática da **UC3** no Senac, unimos o estudo anatômico minucioso de **Tórax PA e Perfil Esquerdo** com a operação direta do **Console Digital (DR - *Digital Radiography*)**, utilizando simuladores antropomórficos (*phantoms*) para treinar a aquisição, o processamento de imagem e o controle de qualidade.

```mermaid
flowchart LR
    subgraph Posicionamento["1. Execução Técnica"]
        P1["Paciente / Phantom em Estativa"] --> P2["Centralização em T7 / 180 cm"]
        P2 --> P3["Disparo em Apneia Inspiratória"]
    end

    subgraph Console["2. Console Digital (DR)"]
        P3 --> C1["Flat Panel Detector"]
        C1 --> C2["Workstation de Aquisição"]
        C2 --> C3["Processamento: Janelamento e EI/DI"]
    end

    subgraph Visao["3. Visão Radiográfica"]
        C3 --> V1["Mapeamento: 14 Estruturas no PA"]
        C3 --> V2["Mapeamento: 12 Estruturas no Perfil"]
        V1 & V2 --> V3["Critérios de Aceitação Diagnóstica"]
    end
```

---

## 1. Mapeamento Anatômico Sistemático em Tórax PA (As 14 Estruturas-Chave)

Durante a dinâmica em laboratório, dissecamos visualmente a radiografia póstero-anterior de tórax, catalogando 14 pontos anatômicos indispensáveis para auditoria técnica:

| Nº | Estrutura Anatômica | Características e Relevância Radiográfica |
| :---: | :--- | :--- |
| **1** | **Ápices Pulmonares** | Devem ser visibilizados sem cortes de colimação; sítio de predileção do *Mycobacterium tuberculosis*. |
| **2** | **Seio Costofrênico Direito** | Ângulo agudo e translúcido formado pelo gradil costal e diafragma; apagamento indica derrame pleural ($\ge 150-200\text{ mL}$). |
| **3** | **Seio Cardiofrênico Direito** | Vértice de junção entre o contorno cardíaco e o hemidiafragma direito. |
| **4** | **Átrio Direito** | Forma o bordo cardíaco lateral direito na projeção PA. |
| **5** | **Brônquio Principal Direito** | Mais curto, calibroso e com trajeto mais vertical que o contralateral (via preferencial de aspiração de corpos estranhos). |
| **6** | **Carina Traqueal** | Ponto de bifurcação da traqueia na altura de T4-T5; referência essencial para checar ponta de tubo endotraqueal. |
| **7** | **Brônquio Principal Esquerdo** | Mais longo, de menor calibre e trajeto mais horizontalizado sob o arco aórtico. |
| **8** | **Traqueia (Coluna Aérea)** | Faixa radiotransparente vertical posicionada rigorosamente na linha média da coluna vertebral. |
| **9** | **Botão Aórtico** | Projeção do arco da aorta emergindo no mediastino superior esquerdo; proeminente em pacientes hipertensos. |
| **10** | **Ventrículo Esquerdo** | Compõe o bordo cardíaco esquerdo descendente até o ápice cardíaco (*ictus cordis*). |
| **11** | **Ventrículo Direito** | Situado anatomicamente na face anterior e inferior da silhueta cardíaca. |
| **12** | **Hemidiafragma Esquerdo** | Posicionado cerca de 1 a 2 cm mais baixo que o direito devido ao efeito de massa do fígado à direita. |
| **13** | **8ª Costela Esquerda Posterior** | Arco costal horizontalizado de contorno nítido; contagem para avaliação de expansão pulmonar. |
| **14** | **6ª Costela Esquerda Anterior** | Arco inclinado para baixo; no mínimo 6 arcos anteriores (ou 10 posteriores) devem estar acima do diafragma para atestar inspiração profunda adequada. |

```mermaid
graph TD
    A["Tórax PA: Critério de Boa Expansão"] --> B["Contagem de Costelas"]
    B --> C["10 Arcos Posteriores OU 6 Arcos Anteriores<br/>Acima das Cúpulas Diafragmáticas"]
    C --> D["Campos Pulmonares Plenamente Expandidos"]
```

---

## 2. Mapeamento Anatômico Sistemático em Tórax Perfil Esquerdo (As 12 Estruturas-Chave)

O perfil esquerdo complementa o PA eliminando as áreas cegas retrocardíaca, retroesternal e subdiafragmática:

1. **Manúbrio Esternal:** Porção superior do esterno, articulada com as clavículas e 1º par costal.
2. **Ângulo de Louis (Ângulo Esternal):** Saliência palpável entre manúbrio e corpo esternal (nível T4-T5 e carina).
3. **Corpo do Esterno:** Eixo central anterior demonstrado em perfil estrito sem rotação.
4. **Processo Xifoide:** Margem inferior cartilaginosa/óssea do esterno.
5. **Seio Cardiofrênico Direito & Esquerdo:** Vértices anteriores sobre as cúpulas diafragmáticas.
6. **Seios Costofrênicos Posteriores:** O ponto mais dependente e declive da cavidade pleural. No perfil, pequenas coleções líquidas de 50 a 100 mL já produzem apagamento visual!
7. **Hilos Pulmonares:** Cruzamento hilar com sobreposição de vasos pulmonares e brônquios lobares.
8. **Escápulas:** Devem ser projetadas anteriormente e fora dos campos pleuropulmonares pela elevação correta dos braços acima da cabeça.
9. **Traqueia:** Coluna aérea tubular descendente anterior à coluna vertebral.
10. **Esôfago e Espaço Retrocardíaco (Espaço de Holzknecht):** Faixa translúcida entre o bordo posterior do coração e a coluna torácica.
11. **Ápices Pulmonares:** Projeção conjunta superior delimitada pelas primeiras costelas.

---

## 3. A Prática no Console Digital (DR) com Phantom

A modernização dos serviços radiológicos transferiu grande parte da análise pré-laudo para a tela do computador de aquisição. Durante a aula, operamos a **Workstation Digital (DR)** integrada ao tubo e ao detector de tela plana:

```mermaid
sequenceDiagram
    autonumber
    actor Operador as Técnico em Radiologia
    participant Console as Workstation DR
    participant FlatPanel as Detector Flat-Panel
    participant Phantom as Simulador Antropomórfico

    Operador->>Console: Seleciona protocolo "Tórax PA Adulto/Infantil"
    Operador->>Phantom: Posiciona e colima com precisão
    Operador->>FlatPanel: Dispara feixe de raios-X
    FlatPanel->>Console: Transmite imagem digital RAW (16-bit)
    Console->>Console: Aplica algoritmo de realce e curvas LUT
    Operador->>Console: Avalia EI (Exposure Index) e janelamento (W/L)
    Operador->>Console: Aprova e arquiva no PACS / DICOM
```

### O que o Técnico Deve Avaliar no Monitor Digital:
1. **Índice de Exposição (EI / DI):** O valor de *Exposure Index* confirma se a dose entregue ao detector esteve dentro da faixa alvo preconizada pela AAPM. Um desvio negativo (*DI < -1*) indica subexposição (ruído quântico); um desvio positivo alto (*DI > +3*) indica superexposição (dose excessiva desnecessária).
2. **Janelamento (Window Width e Window Level):**
   * *Window Width (WW):* Controla o contraste (escala de cinza).
   * *Window Level (WL):* Controla o brilho central da imagem para realçar parênquima pulmonar ou estruturas do mediastino.
3. **Ausência de Artefatos:** Verificar cortes inadvertidos de cúpulas, sobreposição de escapula ou artefatos de grade (*Moiré effect*).

---

## 4. Conclusão

A experiência prática no laboratório do Senac demonstra que a segurança técnica não decorre apenas da teoria, mas da disciplina metodológica. Saber rastrear os 14 marcos no PA, os 12 marcos no Perfil e interpretar criticamente as métricas no console digital DR habilita o futuro técnico a operar com total excelência clínica e respeito absoluto às normas de radioproteção.

---

### Referências Bibliográficas

1. **BONTRAGER, Kenneth L.; LAMPIGNANO, John P.** *Tratado de Posicionamento Radiográfico e Anatomia Associada*. 9ª ed. Rio de Janeiro: Elsevier, 2018.
2. **BUSHONG, Stewart Carlyle.** *Radiologic Science for Technologists: Physics, Biology, and Protection*. 11ª ed. St. Louis: Mosby, 2017.
3. **AAPM - American Association of Physicists in Medicine.** *Report No. 116: An Exposure Indicator for Digital Radiography*. College Park, 2009.
4. **BIASOLI JÚNIOR, Antonio.** *Técnicas Radiográficas: Princípios Físicos, Anatomia Básica e Posicionamento*. 2ª ed. Rio de Janeiro: Rubio, 2016.
