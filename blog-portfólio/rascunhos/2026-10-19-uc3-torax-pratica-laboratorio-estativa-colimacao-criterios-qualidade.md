---
title: "UC3: Prática de Laboratório de Tórax — Estativa Vertical, Colimação Estrita e Critérios de Excelência"
date: 2026-10-19 09:00:00 -0300
categories: [UC3, Tórax e Cavidade Torácica]
tags: [uc3, torax-pa, estativa-mural, bucky-vertical, colimacao, criterios-bontrager, alara, inspiracao-profunda, escápulas, senac]
description: "Imersão prática no laboratório de radiologia da UC3 no Senac: execução das rotinas de tórax em estativa vertical (PA e Perfil esquerdo), ajuste do raio central em T7 a 180 cm de DFOFI, projeção lateral das escápulas, manobra de inspiração profunda (10 costelas posteriores) e os critérios canônicos de avaliação da qualidade da imagem radiográfica."
mermaid: true
math: true
image:
  path: /assets/img/posts/uc3-torax-pratica-laboratorio-estativa-colimacao.jpg
  alt: Treinamento prático em laboratório de radiologia com simulador posicionado em estativa mural para radiografia de tórax PA destacando colimação e raio central em T7
---

A radiografia de tórax em Posteroanterior (PA) é frequentemente considerada o "cartão de visitas" da competência técnica em radiologia. Embora pareça um exame simples à primeira vista, alcançar uma imagem com densidade óptica uniforme, sem rotação milimétrica, sem sobreposição escapular e com visualização das 10 costelas posteriores exige domínio refinado da geometria de projeção e disciplina operacional na sala de exames.

Nesta aula prática da **UC3** no laboratório do Senac, vivenciamos o treinamento intensivo de posicionamento na estativa vertical (Bucky Mural), combinando a simulação de pacientes com diferentes biotipos e a aplicação rigorosa dos **critérios de avaliação de imagem de Bontrager**.

```mermaid
flowchart TD
    subgraph FluxoPratico["Rotina de Execução Técnica: Tórax PA em Estativa Vertical"]
        E1["1. Acolhimento & Anamnese<br/>Retirada de colares, sutiãs e objetos radiopacos"]
        E2["2. Alinhamento Mecânico<br/>DFOFI a 180 cm / Borda superior do chassi 4-5 cm acima dos ombros"]
        E3["3. Posicionamento Postural<br/>Dorso das mãos nos quadris + Ombros rolados anteriormente"]
        E4["4. Centralização do Feixe<br/>Raio Central perpendicular em T7 (PMS)"]
        E5["5. Colimação Estrita (ALARA)<br/>Ajuste nos ápices, seios costofrênicos e paredes laterais"]
        E6["6. Comando de Voz & Apneia<br/>Inspiração profunda mantida no segundo ciclo"]
        
        E1 --> E2 --> E3 --> E4 --> E5 --> E6
    end
```

---

## 1. Geometria de Posicionamento na Estativa Vertical

O exame de tórax é executado preferencialmente em **Posteroanterior (PA)** e em **ortostase** por três razões fisiológicas e físicas decisivas:
1. **Redução da Magnificação Cardíaca:** Como o coração localiza-se no mediastino anterior, a projeção PA coloca a silhueta cardíaca colada ao receptor de imagem, minimizando a Distância Objeto-Receptor (DOR) e preservando as dimensões reais do índice cardiotorácico.
2. **Rebaixamento Gravitacional do Diafragma:** A posição ereta permite que a gravidade desloque as vísceras abdominais inferiormente, possibilitando que as cúpulas diafragmáticas descendam até $T10-T11$ e maximizem a aeração dos campos pulmonares.
3. **Níveis Hidroaéreos e Ar Livre:** Permite a identificação imediata de derrames pleurais nos seios costofrênicos ou pneumoperitônio sob as hemicúpulas diafragmáticas.

### 1.1. Localização Rápida de $T7$
O alinhamento do Raio Central (RC) deve atingir o ponto médio dos campos pulmonares, correspondente à **7ª vértebra torácica ($T7$)**. No laboratório, praticamos dois métodos canônicos de palpação anatômica:
* **Pelo Ângulo Inferior da Escápula:** Com os braços relaxados ao lado do corpo, a ponta inferior da escápula alinha-se diretamente com $T7$.
* **Pela Vértebra Proeminente ($C7$):** Palpa-se o processo espinhoso mais saliente na base da nuca ($C7$) e mede-se com a mão aberta cerca de **$18\text{ a }20\text{ cm}$ abaixo** no Plano Mediossagital (homens: cerca de um palmo aberto; mulheres: cerca de $18\text{ cm}$).

### 1.2. A Rotação das Escápulas
Um dos erros técnicos mais comuns em exames de iniciantes é o obscurecimento dos campos pulmonares médios e superiores pelas bordas mediais das escápulas. Para retirá-las completamente da projeção:
* O paciente posiciona o **dorso das mãos sobre as cristas ilíacas/quadris** (com os cotovelos flexionados para frente).
* Os **ombros são rolados anteriormente** contra a estativa. Essa rotação anterior puxa a cintura escapular para frente e abre as escápulas lateralmente, desimpedindo os lobos pulmonares.
* Os ombros são ativamente **deprimidos**, impedindo que as clavículas subam e encubram os ápices.

---

## 2. Parâmetros Físicos: Por que Usamos Alta Voltagem ($kVp$ Elevado)?

Diferente do exame de membros (UC2), onde buscamos contraste de escala curta com quilovoltagens moderadas ($50-65\text{ kV}$), o tórax exige **escala longa de contraste (baixo contraste)** obtida por alta tensão ($110\text{ a }125\text{ kVp}$) e baixíssimo tempo de disparo:

* **Penetração Mediastinal:** A alta tensão permite que o feixe de raios X atravesse a densa massa cardíaca e os grandes vasos sem queimar os campos pulmonares hipertransparentes (repletos de ar).
* **Visualização da Trama Retrocardíaca:** Sob alta tensão, é possível enxergar os vasos e a anatomia brônquica atrás do coração e a coluna vertebral torácica tenuemente delineada através do mediastino.
* **Tempo de Disparo Curtíssimo ($t \le 0,02\text{ s}$):** Evita o borramento cinético provocado pelos batimentos cardíacos involuntários (que ocorrem em velocidades de até $20\text{ cm/s}$ durante a sístole ventricular).

---

## 3. Checklist Rigoroso de Avaliação da Imagem (Bontrager)

Durante a avaliação formativa em bancada, cada radiografia obtida no simulador foi submetida a uma rubrica estrita de quatro critérios essenciais:

```mermaid
flowchart LR
    subgraph Criterios["Critérios de Excelência da Imagem de Tórax PA"]
        A["1. Insuflação Adequada<br/>10 costelas posteriores visíveis"]
        B["2. Simetria (Sem Rotação)<br/>Extremidades mediais das clavículas equidistantes"]
        C["3. Sem Cortes Anatômicos<br/>Ápices até seios costofrênicos"]
        D["4. Colimação e Nitidez<br/>Limites colimados e trama sem tremor"]
        
        A --- B --- C --- D
    end
```

| Critério de Qualidade | Padrão Anatômico Esperado | Falha Operacional Típica |
| :--- | :--- | :--- |
| **Grau de Inspiração** | Contagem de **mínimo 10 costelas posteriores** (ou 6 costelas anteriores) acima da hemicúpula diafragmática direita. | Disparo precoce ou expiração parcial (simula falsa congestão pulmonar ou cardiomegalia). |
| **Ausência de Rotação** | As extremidades mediais (esternais) de ambas as clavículas devem estar **perfeitamente equidistantes** da linha dos processos espinhosos de $T2-T4$. | Paciente com um ombro mais encostado que o outro na estativa, distorcendo a silhueta cardiovascular. |
| **Enquadramento Anatômico** | Visualização completa desde os **ápices pulmonares** (superiormente) até os **seios costofrênicos laterais** e hemidiafragmas (inferiormente). | Chassi posicionado muito baixo (corta ápices) ou muito alto (corta seios costofrênicos). |
| **Projeção Escapular** | Escápulas projetadas para fora dos campos pleuropulmonares, sem sobreposição nas zonas médias. | Dorso das mãos não posicionado nos quadris ou ombros não rolados anteriormente. |
| **Penetração e Densidade** | Tênue visibilidade dos contornos das vértebras torácicas médias e discos através da sombra cardíaca. | Baixo $kVp$ gerando imagem muito branca (silhueta cardíaca opaca) ou subexposição. |

---

## 4. O Impacto da Colimação Estrita na Dose e no Contraste

Um dos aprendizados mais enfatizados no laboratório foi a calibração do colimador luminoso. Um colimador excessivamente aberto irradia a tireoide, as glândulas salivares e a cavidade abdominal sem qualquer benefício diagnóstico, gerando uma névoa densa de radiação espalhada Compton que reduz drasticamente o contraste da trama pulmonar.

Ao colimar rigidamente na borda das costelas laterais, no nível de $C7$ superiormente e na altura de $L1-L2$ inferiormente, o técnico protege o paciente e eleva a qualidade diagnóstica da imagem ao padrão exigido pelos centros de referência médica.
