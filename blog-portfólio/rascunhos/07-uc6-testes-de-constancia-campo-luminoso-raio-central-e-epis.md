---
title: "UC6: Testes de Constância na Prática — Campo Luminoso, Exatidão do Raio Central e Inspeção de EPIs Plumbíferos"
date: 2026-06-28 10:00:00 -0300
categories: [UC6, Controle de Qualidade]
tags: [controle-de-qualidade, testes-de-constancia, campo-luminoso, raio-central, teste-de-epis, rdc-611, anvisa, senac]
description: "Aprenda o passo a passo prático dos testes de colimação (teste das moedas), perpendicularidade do feixe central e a rotina anual de inspeção radiológica em aventais de chumbo."
math: true
image:
  path: /assets/img/posts/testes-constancia-campo-raio-epis.jpg
  alt: Testes de controle de qualidade em radiodiagnóstico (teste das moedas, alinhamento do raio central e escopia de aventais)
---

![Testes de constância e controle de qualidade em equipamentos e acessórios](/assets/img/posts/testes-constancia-campo-raio-epis.jpg)

Na rotina hospitalar, a precisão diagnóstica de uma imagem e a proteção do paciente dependem diretamente do **Controle de Qualidade (CQ)** e dos **Testes de Constância** realizados nos equipamentos.

Conforme estabelecido pela **RDC ANVISA nº 611/2022**, os serviços de radiodiagnóstico devem manter um **Programa de Garantia da Qualidade (PGQ)** ativo. Na **UC6** do curso Técnico em Radiologia, aprendemos a executar e avaliar três dos testes práticos mais fundamentais do setor:

1. **Teste do Indicador do Campo Luminoso (Congruência Luz vs. Radiação)**.
2. **Teste de Exatidão e Perpendicularidade do Raio Central**.
3. **Teste e Inspeção de Integridade dos Acessórios e EPIs Plumbíferos**.

Vamos ao passo a passo técnico de cada um.

---

## 1. Teste de Alinhamento do Campo Luminoso vs. Campo de Radiação

### 🎯 Objetivo Clínico
O colimador possui um espelho interno e uma lâmpada que projetam na pele do paciente um campo luminoso que simula o feixe invisível de raios X. 
* Se o campo de radiação for **maior** que a luz: o paciente recebe radiação em órgãos sadios desnecessariamente.
* Se o campo de radiação for **menor** ou **deslocado**: a estrutura anatômica de interesse é "cortada", obrigando a repetição do exame (aumento injustificado de dose).

```mermaid
flowchart TD
    subgraph TesteMoedas["Passo a Passo: Teste das Moedas"]
        A["1. Posicionar chassi 24x30 cm a DFOFI = 100 cm"] --> B["2. Abrir colimador para tamanho conhecido (ex: 18x24 cm)"]
        B --> C["3. Posicionar moedas alinhadas nas 4 bordas da luz e 1 no centro"]
        C --> D["4. Realizar disparo de baixa carga (ex: 50 kV / 2 mAs)"]
        D --> E["5. Revelar/Processar imagem e medir as divergências em mm"]
    end
```

### 🔬 Procedimento Laboratorial (Método das Moedas)
1. Coloca-se um chassi ou detector digital sobre a mesa a uma distância foco-filme de **$dFoFi = 100\text{ cm}$**.
2. Liga-se a luz do colimador e ajusta-se a abertura para um campo retangular bem definido (ex.: $18\text{ cm} \times 24\text{ cm}$).
3. Posicionam-se **moedas ou marcadores radiopacos** perfeitamente tangenciando as bordas internas e externas da luz nos 4 lados do campo, além de uma moeda no cruzamento central do feixe.
4. Efetua-se uma exposição radiográfica de baixa dose.
5. Na imagem processada, mede-se com uma régua milimétrica a distância entre a borda do campo escurecido (campo de radiação real) e a posição dos marcadores luminosos.

### 📐 Critério de Aceitação / Tolerância Legal (RDC 611)
A divergência entre a borda do campo visual e a do campo de radiação não deve exceder **$2\%$ da distância foco-receptor ($dFoFi$)** em qualquer um dos eixos principais:

$$|\Delta X| \le 0,02 \times dFoFi \quad \text{e} \quad |\Delta Y| \le 0,02 \times dFoFi$$

$$\text{Para } dFoFi = 100\text{ cm: Tolerância Máxima } = \mathbf{2\text{ cm (20 mm)}}$$

> Além disso, a soma das diferenças absolutas em ambos os eixos ($|\Delta X| + |\Delta Y|$) não pode ultrapassar **$2\%$ da $dFoFi$**.

---

## 2. Teste de Exatidão e Perpendicularidade do Raio Central

### 🎯 Objetivo Clínico
Garantir que o feixe primário de raios X atinja o plano do receptor com uma inclinação perpendicular exata ($90^\circ$).
* Um raio central inclinado involuntariamente provoca **distorção geométrica** (alongamento ou encurtamento da estrutura anatômica) e perda severa de nitidez por penumbra.

```mermaid
flowchart LR
    A["Feixe Perpendicular (90°)"] -->|Correto| B["✅ Esferas perfeitamente sobrepostas no centro da imagem"]
    C["Feixe Desalinhado / Angulado"] -->|Incorreto| D["❌ Esferas separadas (Desvio angular > 1,5°) -> Distorção"]
```

### 🔬 Procedimento com a Ferramenta de Alinhamento de Feixe
1. Utiliza-se um dispositivo cilíndrico de acrílico padronizado que possui **duas esferas de chumbo/aço**: uma localizada na base superior e outra na base inferior do cilindro.
2. O cilindro é posicionado exatamente no centro do campo luminoso demarcado pela cruzeta da luz.
3. Realiza-se um disparo radiográfico de baixa dose.
4. **Avaliação da Imagem**:
   * **Alinhamento Perfeito**: A esfera superior projeta-se exatamente no interior da esfera inferior (visão concêntrica).
   * **Desalinhamento**: A esfera superior projeta-se deslocada para fora do círculo central.

### 📐 Critério de Aceitação (RDC 611 / Padrões IEC)
* O desalinhamento angular do raio central com o eixo perpendicular não deve ultrapassar **$1,5^\circ$**.
* O centro do campo luminoso e o centro do campo de radiação devem coincidir com deslocamento inferior a **$1\%$ da $dFoFi$** ($1\text{ cm}$ para $100\text{ cm}$).

---

## 3. Teste e Inspeção de Acessórios e EPIs Plumbíferos

Os aventais, saias, protetores de tireoide e óculos plumbíferos contêm em seu interior uma manta de borracha associada ao chumbo. O desgaste natural, quedas ou o hábito inadequado de **dobrar o avental** geram microfissuras internas invisíveis a olho nu.

| Tipo de Inspeção | Periodicidade | O que é avaliado na prática? |
| :--- | :---: | :--- |
| **Inspeção Física / Visual** | **Diária / Mensal** | Verificação de rasgos no tecido externo, costuras rompidas, fechos de velcro danificados, deformidades mecânicas e perda de maleabilidade. |
| **Inspeção Radiológica (Imagem)** | **Anual (Obrigatória)** | Rastreamento radiográfico ou por escopia (fluoroscopia) de baixa dose para detectar trincas, quebras e buracos na camada de chumbo. |

---

### 🔬 Como é feito o Teste Radiológico de EPIs?

1. Estende-se o avental ou protetor de tireoide completamente plano sobre a mesa de exame ou sobre o detector de escopia.
2. Utiliza-se técnica de baixa tensão ($50\text{ kV}$ a $60\text{ kV}$) e baixo $mAs$.
3. Varre-se toda a extensão do EPI em busca de áreas radiolúcidas (linhas pretas ou manchas claras de passagem livre de radiação).

```mermaid
flowchart TD
    EPI["Inspeção Anual do EPI Plumbífero"]
    EPI --> V["Inspeção Visual / Tátil"]
    EPI --> R["Inspeção Radiográfica / Escopia"]
    
    R --> D1{"Identificou trinca ou buraco?"}
    D1 -->|Não| OK["✅ Aprovado: Etiquetar com data e registrar no livro de CQ"]
    D1 -->|Sim| D2{"Área do defeito > 5 mm² ou em região crítica (gônadas/tireoide)?"}
    D2 -->|Sim| REJ["❌ REPROVADO: Descarte imediato e notificação de não conformidade"]
    D2 -->|Não (Área periférica insignificante)| OBS["⚠️ Monitorar no próximo ciclo de CQ"]
```

### 🚫 Critérios Rígidos de Reprovação e Descarte (RDC 611)
* **Região Crítica (Tireoide e Gônadas)**: Qualquer defeito, trinca ou orifício superior a **$5\text{ mm}^2$** reprova o EPI sumariamente.
* **Corpo do Avental**: Fissuras lineares contínuas ou somatória de defeitos que exponham o tórax e abdômen do trabalhador a doses secundárias exigem descarte imediato.
* **Registro de Não Conformidade**: Todo EPI reprovado deve ser retirado de circulação, inutilizado (para evitar reuso indevido) e registrado no relatório anual de controle de qualidade do serviço.

---

## 💡 Resumo Prático para o Técnico em Radiologia

| Teste | Ferramenta Utilizada | Frequência Típica | Tolerância Máxima |
| :--- | :--- | :---: | :---: |
| **Campo Luminoso vs. Radiação** | Marcadores radiopacos / Moedas | Semestral / Anual | **$\le 2\%$ da $dFoFi$** ($2\text{ cm}$ em $1\text{ m}$) |
| **Perpendicularidade do Feixe** | Cilindro de alinhamento com esferas | Semestral / Anual | Desvio angular **$\le 1,5^\circ$** |
| **Integridade de EPIs de Chumbo** | Inspeção visual + Escopia/Raio-X | Visual (Diária) / Imagem (Anual) | **Sem fendas $> 5\text{ mm}^2$** em áreas vitais |

Garantir que esses testes estejam sempre em dia é a maior demonstração de respeito à segurança dos pacientes e de toda a equipe de saúde!
