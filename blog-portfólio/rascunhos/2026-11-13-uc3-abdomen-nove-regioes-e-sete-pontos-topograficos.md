---
title: "UC3: Topografia Abdominal e Pélvica — As 9 Regiões Anatômicas e os 7 Pontos de Referência Ósseos Palpáveis"
date: 2026-11-13 09:00:00 -0300
categories: [UC3, Abdome e Pelve]
tags: [uc3, topografia-abdominal, nove-regioes, sete-pontos-topograficos, bontrager, posicionamento-radiografico, senac, protecao-radiologica]
description: "Estudo aprofundado da topografia da cavidade abdominopélvica na UC3 do Senac: a divisão em 9 regiões anatômicas, os planos seccionais e o mapeamento dos 7 marcos ósseos palpáveis de Bontrager para centralização radiográfica de alta precisão."
mermaid: true
math: true
image:
  path: /assets/img/posts/uc3-sete-pontos-topograficos.jpg
  alt: Sete pontos de referência topográficos ósseos no tronco e pelve para posicionamento radiográfico
---

A realização de exames radiográficos da cavidade abdominopélvica exige do técnico em radiologia muito mais do que colocar o chassi no Bucky e disparar o feixe. Diferentemente do tórax e dos membros, onde o contraste natural entre osso, ar e partes moles facilita o julgamento visual, o abdome é caracterizado por órgãos de densidades radiográficas muito semelhantes (*densidade de água/partes moles*), com limites sobrepostos e mobilidade visceral dependente da respiração e do biótipo corporal.

Para que a anatomia de interesse seja incluída integralmente no receptor de imagem com dose mínima de radiação espalhada, a literatura radiológica internacional (Bontrager, Bushong) adota sistemas rigorosos de referência espacial: a **divisão em 9 regiões abdominais** e os **7 pontos topográficos ósseos palpáveis**.

Nesta aula da **UC3** no Senac, exploramos a transposição desses conceitos anatômicos de superfície para a geometria prática do raio central e dos colimadores.

```mermaid
flowchart TD
    subgraph Topografia["Topografia Abdominopélvica"]
        A["Planos Seccionais da Superfície"] --> B["Divisão em 9 Regiões Anatômicas"]
        B --> C["Localização Projetada dos Órgãos"]
    end

    subgraph Pratica["Centralização Radiográfica"]
        D["7 Marcos Ósseos Palpáveis (Bontrager)"] --> E["Alinhamento do Raio Central (RC)"]
        E --> F["Enquadramento dos Receptores (35x43 cm)"]
    end

    Topografia --> Pratica
```

---

## 1. A Divisão Anatômica em 9 Regiões

Embora os médicos frequentemente usem a divisão simples em **4 quadrantes** (QSD, QSE, QID, QIE) para anamnese rápida e exame físico de emergência, a **divisão em 9 regiões** é a ferramenta anatômica indispensável para o planejamento radiográfico fino, exames contrastados e tomografia computadorizada.

A cavidade é delimitada por quatro planos imaginários:
1. **Dois Planos Sagitais Verticais:** As linhas hemiclaviculares (médio-claviculares) direita e esquerda, que descem verticalmente do ponto médio de cada clavícula até o ponto médio entre a espinha ilíaca ântero-superior (EIAS) e a sínfise púbica.
2. **Dois Planos Transversais Horizontais:**
   * **Plano Superior (Transpilórico / Subcostal):** Passa ao nível de L1 (transpilórico) ou pela borda inferior da décima cartilagem costal ao nível de L2-L3 (subcostal).
   * **Plano Inferior (Transtubercular / Intertubercular):** Conecta os tubérculos das cristas ilíacas, passando ao nível da vértebra L5.

```mermaid
classDiagram
    class AbdomeNoveRegioes {
        Hipocondrio_Direito | Epigastrio | Hipocondrio_Esquerdo
        Flanco_Direito | Mesogastrio_Umbilical | Flanco_Esquerdo
        Fossa_Iliaca_Direita | Hipogastrio_Pubica | Fossa_Iliaca_Esquerda
    }
```

### Mapeamento dos Órgãos por Região

| Região Anatômica | Órgãos e Estruturas Contidas | Relevância no Posicionamento Radiográfico |
| :--- | :--- | :--- |
| **1. Hipocôndrio Direito** | Fígado (lobo direito), vesícula biliar, flexura hepática do cólon, polo superior do rim direito. | Exige alinhamento com a margem costal inferior; área de interesse em colelitíase e hepatomegalia. |
| **2. Epigástrio** | Estômago (corpo e antro), lobo esquerdo do fígado, pâncreas, aorta abdominal, duodeno. | Ponto de centralização para estudos baritados (EED) e visualização de bolha gástrica. |
| **3. Hipocôndrio Esquerdo** | Fundo gástrico, baço, cauda do pâncreas, flexura esplênica do cólon, polo superior do rim esquerdo. | Visualização clássica da câmara de ar gástrica sob o hemidiafragma esquerdo. |
| **4. Flanco Direito (Lombar D)** | Cólon ascendente, polo inferior do rim direito, alças do duodeno e jejuno. | Avaliação de contornos da linha do psoas direito e cálculos em ureter proximal. |
| **5. Mesogástrio (Umbilical)** | Intestino delgado (jejuno e íleo), mesentério, parte do duodeno e cólon transverso. | Área central do feixe em radiografias de trânsito intestinal e avaliação de aerobilia. |
| **6. Flanco Esquerdo (Lombar E)** | Cólon descendente, polo inferior do rim esquerdo, porções do jejuno. | Avaliação da linha do músculo psoas maior esquerdo e distribuição gasosa cólica. |
| **7. Fossa Ilíaca Direita (Inguinal D)** | Ceco, apêndice cecal, íleo terminal, ovário/tuba direita (em mulheres). | Região de pesquisa de fecalitos apendiculares e estenoses da válvula ileocecal. |
| **8. Hipogástrio (Púbica)** | Bexiga urinária (quando cheia), alças ileais, útero/próstata, reto superior. | Obrigatório incluir na base do filme; avaliação de cistólitos e gás pélvico. |
| **9. Fossa Ilíaca Esquerda (Inguinal E)** | Cólon sigmoide, ovário/tuba esquerda (em mulheres). | Frequente ponto de retenção fecal, megacólon e diverticulite aguda. |

---

## 2. Os Sete Pontos de Referência Topográficos Ósseos Palpáveis

Palpar órgãos internos através da parede abdominal é praticamente impossível em pacientes com tecido adiposo volumoso ou abdome tenso. Por isso, a técnica radiológica padronizada por Bontrager ancora todo o direcionamento do feixe em **marcos esqueléticos rígidos**, fáceis de palpar ou estimar com extrema reprodutibilidade.

```mermaid
flowchart TD
    P1["1. Processo Xifoide (T9-T10)"] -->|Limite Superior| AbdomeSuperior["Cúpulas Diafragmáticas"]
    P2["2. Margem Costal Inferior (L2-L3)"] -->|Abdome Superior/Médio| OrgaosSuperiores["Estômago, Vesícula e Rins"]
    P3["3. Crista Ilíaca (L4-L5)"] -->|Referência de Ouro| KUB["Rotina de Abdome Simples (KUB) em DD"]
    P4["4. Espinha Ilíaca Ântero-Superior - EIAS (S1-S2)"] -->|Pelve e Transição| TransicaoLS["Transição Lombossacra e Quadril"]
    P5["5. Trocanter Maior do Fêmur"] -->|Alinhamento Indireto| SinfiseSubstituta["Mesmo nível da Sínfise Púbica (Sem palpação invasiva)"]
    P6["6. Sínfise Púbica"] -->|Limite Inferior| AssoalhoPelvico["Canal Inguinal e Orifícios Herniários"]
    P7["7. Tuberosidades Isquiáticas"] -->|Limite em DV/Axiais| PelveInferior["Assoalho Pélvico em Decúbito Ventral"]
```

### Análise Operacional dos 7 Marcos

1. **Processo Xifoide (nível de T9-T10):**
   * Corresponde à junção inferior do esterno.
   * *Utilidade prática:* Marca a margem cranial máxima da cavidade abdominal. O diafragma atinge seu ápice logo acima desta referência durante a expiração forçada.

2. **Margem Costal Inferior (nível de L2-L3):**
   * Borda óssea palpável mais baixa da caixa torácica anterior.
   * *Utilidade prática:* Usada para centralização de incidências focadas na vesícula biliar, antro gástrico e radiografias de abdome superior em ortostase (para incluir as cúpulas diafragmáticas).

3. **Crista Ilíaca (nível do espaço L4-L5):**
   * O ponto culminante da borda superior da asa do ilíaco.
   * *Utilidade prática:* É o **marco soberano da radiologia abdominal**. Na rotina de Abdome Simples em Decúbito Dorsal (KUB — *Kidneys, Ureters, Bladder*), o Raio Central é incidido exatamente no nível das cristas ilíacas sobre a linha média sagital, garantindo a inclusão das margens superiores dos rins até a borda inferior da sínfise púbica em receptores $35 \times 43\text{ cm}$.

4. **Espinha Ilíaca Ântero-Superior — EIAS (nível de S1-S2):**
   * Proeminência óssea anterior palpável da pelve.
   * *Utilidade prática:* Ponto de verificação para garantir ausência de rotação pélvica (ambas as EIAS devem estar rigorosamente à mesma distância da mesa de exame).

5. **Trocânter Maior do Fêmur:**
   * Projeção lateral palpável na porção proximal da coxa ao realizar leve rotação interna/externa do membro inferior.
   * *Importância Ética e Técnica de Radioproteção:* O ápice do trocânter maior está no **mesmo plano horizontal da sínfise púbica** (cerca de 2 a 3 cm acima da margem inferior do ísquio). Palpar diretamente a sínfise púbica de um paciente pode causar extremo constrangimento; palpar a face lateral da coxa sobre o trocânter maior é plenamente respeitoso e fornece o mesmo alinhamento com exatidão cirúrgica!

6. **Sínfise Púbica:**
   * Junção cartilaginosa anterior dos ossos púbicos.
   * *Utilidade prática:* Marca o limite caudal absoluto que deve constar em qualquer radiografia de abdome panorâmico, pois cálculos urinários impactados na uretra distal ou hérnias inguinais estranguladas passam despercebidos se essa borda for cortada.

7. **Tuberosidades Isquiáticas:**
   * Os dois pontos de apoio inferiores da pelve ao sentar.
   * *Utilidade prática:* Utilizadas como limite inferior em radiografias de abdome realizadas em decúbito ventral (PA), posicionando-se cerca de 1 a 2 cm acima da margem inferior do chassi.

---

## 3. Aplicação Clínica: Abdome Simples (KUB) vs Abdome Agudo em Pé

A distinção entre os marcos topográficos dita o sucesso da rotina radiográfica:

$$\text{Centralização KUB (Decúbito Dorsal)} \longrightarrow \text{RC perpendicular no nível da Crista Ilíaca (L4-L5)}$$

$$\text{Centralização Tórax/Abdome em Pé (Pesquisa de Ar Livre)} \longrightarrow \text{RC centralizado } 5\text{ a }7\text{ cm ACIMA da Crista Ilíaca (L2-L3)}$$

No abdome agudo com suspeita de perfuração de víscera oca (pneumoperitônio), o objetivo primordial não é ver a sínfise púbica, mas sim flagrar diminutas lâminas de ar livre que sobem e se alojam logo abaixo das **cúpulas diafragmáticas**. Ao elevar o raio central em 5 a 7 cm acima da crista (usando o marco da Margem Costal Inferior), garantimos a inclusão de ambos os hemidiafragmas com ampla margem.

---

## 4. Conclusão e Diretrizes Profissionais

Dominar a relação tridimensional entre as **9 regiões viscerais** e os **7 marcos ósseos de superfície** confere ao técnico em radiologia segurança operacional imediata. Com essas referências, o profissional elimina repetições de exame por corte de anatomia, cumpre integralmente os preceitos de otimização de dose (Princípio ALARA) e entrega imagens de alto rendimento diagnóstico para a equipe médica.

---

### Referências Bibliográficas

1. **BONTRAGER, Kenneth L.; LAMPIGNANO, John P.** *Tratado de Posicionamento Radiográfico e Anatomia Associada*. 9ª ed. Rio de Janeiro: Elsevier, 2018.
2. **BUSHONG, Stewart Carlyle.** *Radiologic Science for Technologists: Physics, Biology, and Protection*. 11ª ed. St. Louis: Mosby, 2017.
3. **BIASOLI JÚNIOR, Antonio.** *Técnicas Radiográficas: Princípios Físicos, Anatomia Básica e Posicionamento*. 2ª ed. Rio de Janeiro: Rubio, 2016.
4. **BRASIL. Ministério da Saúde. ANVISA.** *Resolução RDC nº 611, de 9 de março de 2022*. Estabelece os requisitos de proteção radiológica em radiodiagnóstico médico.
