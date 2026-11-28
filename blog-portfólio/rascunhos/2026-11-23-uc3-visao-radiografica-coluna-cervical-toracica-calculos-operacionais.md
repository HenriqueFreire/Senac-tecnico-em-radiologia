---
title: "UC3: Visão Radiográfica e Cálculos de Exposição em Coluna Vertebral — Rotinas Cervical e Torácica"
date: 2026-11-23 09:00:00 -0300
categories: [UC3, Coluna Vertebral e Tronco]
tags: [uc3, coluna-vertebral, coluna-cervical, coluna-toracica, visao-radiografica, calculos-operacionais, formula-de-charbonnier, efeito-anodico, transoral, bontrager, senac]
description: "Atividade prática de bancada e sala de exames da UC3 no Senac: parâmetros operacionais para coluna cervical (AP, Perfil a 150cm, OAE a 15° caudal, AP Transoral) e coluna torácica (AP e Perfil), aplicação real da Fórmula de Charbonnier kV=(2e)+C com constante C=35, mA=150 e correlação minuciosa de 50+ marcos anatômicos radiográficos."
mermaid: true
math: true
image:
  path: /assets/img/posts/uc3-visao-radiografica-coluna-cervical-toracica.jpg
  alt: Esquema comparativo de posicionamento radiográfico de coluna cervical e torácica destacando incidências AP, perfil, oblíqua e transoral com respectivos parâmetros de kV e mAs
---

No estudo radiológico da coluna vertebral, o técnico em radiologia atua na fronteira exata entre a anatomia de alta resolução e a física de absorção de radiação. Enquanto as vértebras cervicais apresentam dimensões reduzidas e exigem angulações específicas para abrir espaços articulares sobrepostos por estruturas da base craniana e mandíbula, a coluna torácica impõe uma variação acentuada de espessura e densidade ao longo de sua extensão longitudinal, cercada pela caixa torácica e mediastino.

Nesta aula prática da **UC3** no laboratório do Senac, realizamos uma atividade integrada de **Visão Radiográfica**: simulação em duplas com medição milimétrica de espessura ($E$) via espessômetro, cálculo operacional rigoroso dos fatores de exposição (quilovoltagem pela Fórmula de Charbonnier, produto corrente-tempo $mAs$ e tempo de disparo $t$), além do mapeamento anatômico detalhado das 6 incidências basilares de coluna cervical e torácica.

---

## 1. Parâmetros Físicos e Fórmulas Operacionais de Bancada

Para a atividade em sala, foram padronizadas as características da bancada de ensaios e do gerador de raios X:

* **Constante do Aparelho ($C$):** $35$ (calibração típica para circuitos trifásicos ou de alta frequência com grade antidifusora).
* **Corrente do Tubo ($mA$):** $150\text{ mA}$ (foco grosso para suportar a carga térmica mantendo tempo de disparo suficientemente curto para evitar artefatos de movimento).

```mermaid
flowchart LR
    A["Espessômetro (E em cm)"] --> B["kV = (E × 2) + C"]
    B --> C["Ajuste de mAs<br/>(Grade / DFF)"]
    C --> D["Tempo de Disparo<br/>t = mAs / mA"]
    D --> E["Disparo Otimizado (ALARA)"]
```

### Fórmulas Empregadas:
1. **Quilovoltagem (Fórmula de Charbonnier):**
   $$kV = (E \times 2) + C$$
2. **Tempo de Exposição ($t$):**
   $$t = \frac{mAs}{mA}$$
3. **Produto Corrente-Tempo ($mAs$):**
   $$mAs = mA \times t$$

---

## 2. Rotinas de Coluna Cervical

A coluna cervical é composta por 7 vértebras ($C1$ a $C7$) com curvatura lordótica fisiológica. Sua avaliação radiológica de rotina compreende o estudo anteroposterior, o perfil e incidências especializadas para transição crânio-cervical e forames intervertebrais.

```mermaid
flowchart TD
    subgraph Cervical["Rotina e Incidências Especiais — Coluna Cervical"]
        C1["AP Axial<br/>(RC 15°-20° cefálico em C4)"]
        C2["Perfil Verdadeiro<br/>(DFOFI 150 cm / Ombros rebaixados)"]
        C3["Oblíqua Anterior Esquerda - OAE<br/>(RC 15° caudal em C4)"]
        C4["AP Transoral / Boca Aberta<br/>(Atlas C1 e Áxis C2)"]
    end
```

### 2.1. Incidência AP Axial de Coluna Cervical
* **Espessura Média Medida ($E$):** $12\text{ cm}$
* **Distância Foco-Receptor (DFOFI):** $100\text{ cm}$
* **Raio Central (RC):** Angulado de $15^\circ$ a $20^\circ$ em sentido **cefálico**, incidindo no nível da cartilagem tireóidea (nível de $C4$).
* **Justificativa da Angulação:** A inclinação cefálica compensa a lordose cervical normal e alinha os espaços dos discos intervertebrais com o plano do receptor de imagem, evitando sobreposição dos corpos vertebrais.
* **Cálculo Técnico:**
  $$kV = (12 \times 2) + 35 = 59\text{ kV}$$
  $$mAs = 29,5\text{ mAs} \quad \left[\frac{kV \times \text{CMR}}{2}\right]$$
  $$t = \frac{29,5}{150} \approx 0,20\text{ s}$$
* **Marcos Anatômicos Obrigatórios na Imagem:**
  1. Articulação Uncovertebral (Articulação de Luschka)
  2. Processos Transversos de $C7$
  3. Processo Espinhoso de $C7$ (proeminente no PMS)
  4. Corpo e pedículos de $C7$
  5. Vértebras $C6$, $C5$, $C4$ e $C3$ com espaços discais abertos
  6. Ângulo da mandíbula e base do osso occipital sobrepostos superiormente
  7. Primeiro par de costelas e ápices pulmonares na base

### 2.2. Incidência Perfil Verdadeiro de Coluna Cervical
* **Espessura Média Medida ($E$):** $13\text{ cm}$ (diâmetro látero-lateral no nível de $C4$)
* **Distância Foco-Receptor (DFOFI):** **$150\text{ cm}$** (aumentada para minimizar a ampliação geométrica e a penumbra decorrentes da grande Distância Objeto-Filme imposta pela largura dos ombros).
* **Compensação de Distância:** $+20\text{ kV}$ somados à fórmula base para vencer a atenuação gerada pelo aumento da distância e garantir penetração adequada.
* **Raio Central (RC):** Perpendicular horizontal incidindo no nível de $C4$.
* **Cálculo Técnico:**
  $$kV_{\text{base}} = (13 \times 2) + 35 = 61\text{ kV}$$
  $$kV_{\text{operacional}} = 61 + 20\text{ (comp. DFF)} = 81\text{ kV}$$
  $$mAs = 40,5\text{ mAs}$$
  $$t = \frac{40,5}{150} = 0,27\text{ s}$$
* **Marcos Anatômicos Obrigatórios na Imagem:**
  1. Arco anterior e tubérculo posterior do Atlas ($C1$)
  2. Processo odontoide e processo espinhoso bífido do Áxis ($C2$)
  3. Corpos vertebrais de $C3$ a $C7$ com alinhamento das 3 linhas de curvatura cervical (linha vertebral anterior, linha vertebral posterior e linha espinolaminar)
  4. Espaços dos discos intervertebrais ($C3-C4$, $C4-C5$, $C5-C6$, $C6-C7$)
  5. Articulações zigoapofisárias (facetárias) perfeitamente abertas e perfiladas
  6. Junção cervicotorácica ($C7-T1$) completamente visível (critério crítico de qualidade diagnóstica)

### 2.3. Incidência Oblíqua Anterior Esquerda (OAE)
* **Espessura Média Medida ($E$):** $13\text{ cm}$
* **Distância Foco-Receptor (DFOFI):** $150\text{ cm}$
* **Posição do Paciente:** Em rotação do tronco e cabeça em $45^\circ$ em relação ao receptor vertical.
* **Raio Central (RC):** Angulado em **$15^\circ$ caudal**, incidindo em $C4$.
* **Regra Clássica de Incidências Oblíquas da Cervical:**
  * **Oblíquas Anteriores (OAE / OAD):** O feixe central possui angulação **caudal ($15^\circ$)** e demonstra os **forames intervertebrais mais próximos do receptor** (o lado homolateral/de apoio). A OAE demonstra os forames do lado **esquerdo**.
  * **Oblíquas Posteriores (OPD / OPE):** O feixe central possui angulação **cefálica ($15^\circ$)** e demonstra os **forames contralaterais**.
* **Cálculo Técnico:**
  $$kV = 81\text{ kV} \quad (\text{com compensação de DFOFI a 150 cm})$$
  $$mAs = 40,5\text{ mAs}$$
  $$t = 0,27\text{ s}$$
* **Marcos Anatômicos Avaliados:** Forames intervertebrais de conjugação (avaliando estenoses, compressão radicular ou osteofitose foraminal), pedículos em perfil e espaços articulares.

### 2.4. Incidência AP Transoral (Boca Aberta / Odontoide)
* **Espessura Média Medida ($E$):** $13\text{ cm}$
* **Distância Foco-Receptor (DFOFI):** $100\text{ cm}$
* **Posicionamento e Alinhamento:** Paciente em decúbito dorsal ou ortostase com a boca aberta ao máximo durante a emissão sonora ("ahhh" suave para rebaixar a língua). A linha formada pela borda inferior dos incisivos superiores e a base do crânio (processo mastoide) deve estar **rigorosamente perpendicular** à mesa/chassi.
* **Raio Central (RC):** Perpendicular, centralizado no ponto médio da cavidade oral aberta.
* **Cálculo Técnico:**
  $$kV = (13 \times 2) + 35 = 61\text{ kV}$$
  $$mAs = 30,5\text{ mAs}$$
  $$t = \frac{30,5}{150} \approx 0,20\text{ s}$$
* **Marcos Anatômicos Obrigatórios na Imagem:**
  1. Processo odontoide (dente do Áxis - $C2$) íntegro e centrado
  2. Massas laterais simétricas do Atlas ($C1$)
  3. Articulações atlanto-axiais laterais bilaterais abertas e sem assimetrias (afastamento de fratura em anel de Jefferson)
  4. Articulações atlanto-occipitais
  5. Corpo e processo espinhoso de $C2$

---

## 3. Rotinas de Coluna Torácica

A coluna torácica compõe-se de 12 vértebras ($T1$ a $T12$) com curvatura cifótica primária. A anatomia radiológica torácica é desafiadora pela sobreposição do coração, grandes vasos e grade costal, exigindo manipulação consciente da física do feixe de radiação.

```mermaid
flowchart TD
    subgraph Toracica["Rotina Canônica — Coluna Torácica"]
        T1["AP de Coluna Torácica<br/>(RC em T7 / Efeito Anódico)"]
        T2["Perfil de Coluna Torácica<br/>(RC em T7 / Respiração ou Apneia)"]
    end
```

### 3.1. Incidência AP de Coluna Torácica
* **Espessura Média Medida ($E$):** $22\text{ cm}$ (diâmetro anteroposterior)
* **Distância Foco-Receptor (DFOFI):** $100\text{ cm}$
* **Raio Central (RC):** Perpendicular, incidindo em $T7$ (localizado aproximadamente 8 a 10 cm abaixo da incisura jugular, ou no plano horizontal do ângulo inferior da escápula).
* **Aplicação do Efeito Anódico (Heel Effect):**
  Devido à conformação triangular do tronco torácico (a porção superior próximo ao pescoço é muito menos densa e espessa do que a porção inferior próxima ao diafragma e abdômen), deve-se posicionar a extremidade do **Cátodo (maior intensidade de feixe)** voltada para a porção inferior ($T8-T12$) e a extremidade do **Ânodo (menor intensidade de feixe)** voltada para a porção superior ($T1-T4$), uniformizando a densidade óptica final em todo o filme.
* **Cálculo Técnico:**
  $$kV = (22 \times 2) + 35 = 79\text{ kV}$$
  $$mAs = 39,5\text{ mAs}$$
  $$t = \frac{39,5}{150} = 0,26\text{ s}$$
* **Marcos Anatômicos Obrigatórios na Imagem:**
  1. Corpos vertebrais de $T1$ a $T12$ alinhados
  2. Pedículos vertebrais bilaterais simétricos (aspecto clássico de "olhos" da vértebra)
  3. Processos espinhosos alinhados na linha média sobrepostos aos corpos vertebrais
  4. Espaços intervertebrais desobstruídos
  5. Articulações costotransversárias e costovertebrais articulando com as costelas

### 3.2. Incidência Perfil de Coluna Torácica
* **Espessura Média Medida ($E$):** $32\text{ cm}$ (diâmetro látero-lateral no nível das axilas)
* **Distância Foco-Receptor (DFOFI):** $100\text{ cm}$
* **Raio Central (RC):** Perpendicular, centrado em $T7$ no plano mediocoronal.
* **Técnica de Respiração (*Breathing Technique*):**
  Para eliminar as sombras das costelas e da vasculatura pulmonar que se sobrepõem aos corpos vertebrais torácicos, pode-se optar por uma técnica de respiração superficial lenta e contínua com baixo $mA$ e tempo de disparo prolongado (ex: $2$ a $3$ segundos). Quando operamos com alto $mA$ ($150\text{ mA}$), o exame é executado em **apneia expiratória total** para rebaixar o diafragma.
* **Cálculo Técnico:**
  $$kV = (32 \times 2) + 35 = 99\text{ kV}$$
  $$mAs = 49,5\text{ mAs}$$
  $$t = \frac{49,5}{150} = 0,33\text{ s}$$
* **Marcos Anatômicos Obrigatórios na Imagem:**
  1. Corpos vertebrais torácicos em perfil retangular, avaliando altura anterior e posterior (rastreamento de fraturas em cunha)
  2. Espaços dos discos intervertebrais torácicos abertos
  3. Forames intervertebrais torácicos bem visíveis
  4. Visualização nítida de $T3$ a $T12$ (as vértebras superiores $T1-T2$ frequentemente requerem incidência em Nadador / Twining devido à sobreposição das cabeças dos úmeros)

---

## 4. Tabela Síntese dos Fatores de Exposição e Geometria do Feixe

A consolidação dos dados laboratoriais produz a seguinte matriz operacional comparativa:

| Incidência | Espessura ($E$) | DFOFI | Raio Central ($RC$) | $kV$ Final | $mAs$ | Tempo ($t$) | Foco | Grade |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **Cervical AP Axial** | $12\text{ cm}$ | $100\text{ cm}$ | $15^\circ-20^\circ$ cefálico em C4 | **$59\text{ kV}$** | $29,5$ | $0,20\text{ s}$ | Fino/Grosso | Sim (Bucky) |
| **Cervical Perfil** | $13\text{ cm}$ | **$150\text{ cm}$** | Perpendicular em C4 | **$81\text{ kV}$** | $40,5$ | $0,27\text{ s}$ | Grosso | Sim (Mural) |
| **Cervical OAE** | $13\text{ cm}$ | **$150\text{ cm}$** | $15^\circ$ caudal em C4 | **$81\text{ kV}$** | $40,5$ | $0,27\text{ s}$ | Grosso | Sim (Mural) |
| **Cervical Transoral** | $13\text{ cm}$ | $100\text{ cm}$ | Perpendicular na boca aberta | **$61\text{ kV}$** | $30,5$ | $0,20\text{ s}$ | Fino/Grosso | Sim (Mural/Mesa) |
| **Torácica AP** | $22\text{ cm}$ | $100\text{ cm}$ | Perpendicular em T7 (Heel) | **$79\text{ kV}$** | $39,5$ | $0,26\text{ s}$ | Grosso | Sim (Mesa/Mural) |
| **Torácica Perfil** | $32\text{ cm}$ | $100\text{ cm}$ | Perpendicular em T7 (PMC) | **$99\text{ kV}$** | $49,5$ | $0,33\text{ s}$ | Grosso | Sim (Mesa/Mural) |

---

## 5. Conclusões e Relevância para o Plantão Radiológico

O domínio dos cálculos de Charbonnier associado à leitura dos marcos anatômicos demonstra que o técnico em radiologia não é um mero reprodutor de tabelas pré-fixadas no console, mas um profissional capaz de modular grandezas físicas em função da morfologia individual de cada paciente. 

Na coluna vertebral, um erro de cálculo de $5\text{ kV}$ pode subexpor o exame e ocultar um colapso vertebral osteoporótico, ou superexpor e velar a imagem por excesso de radiação espalhada Compton. Da mesma forma, compreender por que o Perfil Cervical exige $150\text{ cm}$ de DFOFI e por que a OAE demanda angulação caudal de $15^\circ$ é o que diferencia o operador de console do especialista em diagnóstico por imagem seguro e resolutivo.
