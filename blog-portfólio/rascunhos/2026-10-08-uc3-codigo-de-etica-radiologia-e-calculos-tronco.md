---
title: "UC3: Código de Ética dos Profissionais das Técnicas Radiológicas e Cálculos de Exposição em Tronco"
date: 2026-10-08 09:00:00 -0300
categories: [UC3, Deontologia e Prática Radiológica]
tags: [uc3, codigo-de-etica, conter, crtr, sigilo-profissional, lgpd, calculos-operacionais, kvp, mas, grade-bucky, senac]
description: "Análise do Código de Ética do CONTER/CRTR aplicado à rotina do Técnico em Radiologia: diferenciação entre ética, moral e normas, dilemas práticos (redes sociais, sigilo de laudo e limites de atuação) e exercícios de cálculo de kVp e mAs para a coluna vertebral."
mermaid: true
math: true
image:
  path: /assets/img/posts/uc3-codigo-de-etica-e-calculos-tronco.jpg
  alt: Esquema comparativo de direitos e deveres do Código de Ética dos Profissionais das Técnicas Radiológicas e tabela de cálculos de fatores de exposição para a coluna vertebral
---

O domínio da técnica radiográfica e o posicionamento anatômico rigoroso são apenas uma das faces da formação do profissional de diagnóstico por imagem. A outra face — igualmente vital e decisiva para a obtenção e manutenção do registro profissional no **Conselho Regional de Técnicos em Radiologia (CRTR)** — é a **deontologia**: o conjunto de princípios éticos, deveres e limites legais que regem a conduta do técnico.

Na segunda aula da **UC3**, abordamos o **Código de Ética dos Profissionais das Técnicas Radiológicas** (instituído pelo Conselho Nacional - **CONTER**), cruzando os dilemas reais do cotidiano hospitalar com exercícios práticos de **cálculos de fatores de exposição ($kVp$ e $mAs$)** aplicados à densidade da coluna vertebral.

---

## 1. Ética, Moral e Normas: O Alicerce Deontológico

Antes de memorizar artigos e resoluções, é fundamental compreender a hierarquia conceitual que sustenta a prática profissional:

```mermaid
flowchart TD
    subgraph Deontologia["Pilares da Conduta Profissional na Saúde"]
        direction TB
        E["1. Ética (Reflexão Teórica)<br/>O questionamento crítico sobre o que é justo, correto e bom nas relações humanas."]
        M["2. Moral (Prática Social e Costumes)<br/>O conjunto de valores, hábitos e tradições aceitos por uma comunidade."]
        N["3. Normas / Deontologia (Codificação Legal)<br/>Regras explícitas, mandatórias e fiscalizáveis (Código de Ética CONTER/CRTR)."]
        
        E --> M --> N
    end
```

Na área médica, a pessoa humana só pode ser plenamente respeitada quando o profissional entende a sua própria interferência sobre o bem-estar e a intimidade do paciente. Em exames de tronco (onde o paciente comumente necessita despir a vestimenta superior, expor o tórax ou abdômen e vestir o avental de exame), a postura do técnico define o limiar entre um atendimento humanizado e um constrangimento inaceitável.

---

## 2. Direitos, Deveres e Proibições: Os Dilemas do Plantão

Durante a aula teórica, foram debatidos cinco estudos de caso verídicos que testam o discernimento do profissional na rotina da sala de raios X:

### Caso 1: Redes Sociais e a Ilusão do Anonimato
> *"Você está realizando um exame e percebe que seu colega publicou no Instagram a imagem radiográfica de um paciente fraturado. O rosto do paciente não aparece. O que você faria?"*

* **Diretriz Ética:** É **terminantemente proibido** divulgar imagens diagnósticas de pacientes em redes sociais ou mídias públicas sem consentimento formal por escrito e expressa finalidade acadêmica/científica autorizada pela instituição. Mesmo que o rosto não apareça, dados contextuais (horário, tipo de lesão, tatuagens ou metadados da imagem DICOM) podem identificar o indivíduo, configurando violação grave do **Código de Ética** e da **Lei Geral de Proteção de Dados (LGPD)**.

### Caso 2: O Limite da Interpretação e o Laudo Médico
> *"Um paciente conhecido pede para você adiantar o resultado do exame antes do médico, dizendo: 'Você que fez a imagem, está tudo bem?'. Você identificou uma fratura. O que você responde?"*

* **Diretriz Ética:** O técnico em radiologia avalia a **qualidade técnica da imagem** (densidade, contraste, posicionamento, ausência de artefatos e colimação). **Emitir diagnóstico, prognóstico ou laudo radiológico é atribuição legal e privativa do médico radiologista**. O técnico deve tranquilizar o paciente com empatia, explicar com clareza o fluxo da instituição e encaminhar a imagem para a elaboração oficial do laudo médico.

### Caso 3: Registro Falso de Execução
> *"Um colega pede para você assinar que ele realizou determinado exame que, na verdade, foi executado por você."*

* **Diretriz Ética:** A identificação do operador no prontuário/sistema PACS é um registro médico-legal. Falsificar a autoria de procedimentos configura infração ética grave, falsidade ideológica e compromete a rastreabilidade da dose dosimétrica do paciente.

### Caso 4: Fotografar a Imagem no Monitor
> *"O paciente pede para tirar uma foto da radiografia na tela do console com o próprio smartphone."*

* **Diretriz Ética:** Imagens no console de comando contêm o cabeçalho DICOM com o prontuário completo, data e nome do paciente expostos. O técnico deve orientar o paciente de que o laudo e as imagens oficiais serão disponibilizados via portal seguro da instituição ou impressos pelo setor de laudos.

### Caso 5: Direito de Recusa Ética e Proteção Radiológica
> *"Seu supervisor manda você realizar um exame no leito de UTI sem disponibilizar avental plumbífero para você nem protetor de tireoide."*

* **Diretriz Ética:** É direito inalienável do Técnico em Radiologia **recusar-se a executar atos que contrariem as normas de proteção radiológica** (**CNEN NN 3.01**, **RDC ANVISA 611/2022** e **NR-32**), quando não houver os meios adequados para garantir a sua segurança e a de terceiros.

---

## 3. Aplicação Prática: Cálculos de Exposição em Segmentos da Coluna

Para conectar a ética do cuidado à precisão operacional, resolvemos os exercícios de dosimetria e fatores de exposição do módulo de coluna vertebral:

### 3.1. Caso 1: Coluna Torácica em Incidência AP
* **Parâmetros:**
  * Espessura torácica ($e$): $32\text{ cm}$
  * Constante do aparelho ($C$): $35$
  * Corrente ($mA$): $150\text{ mA}$
  * Distância foco-filme ($dFoFi$): $120\text{ cm}$

#### Cálculo da Tensão ($kVp$):
$$kVp = (2 \times e) + C = (2 \times 32) + 35 = 64 + 35 = 99\text{ kVp}$$

* **Análise Técnica:** Para vencer a atenuação do mediastino e a espessura das vértebras torácicas, selecionamos aproximadamente **$99\text{ kVp}$**. Em virtude da variação de espessura entre a porção superior e inferior do tórax, posiciona-se o catodo (maior intensidade de feixe pelo **Efeito Anódico**) voltado para o abdômen/porção inferior e o anodo para a região cervical.

---

### 3.2. Caso 2: Coluna Sacro e Cóccix em Incidência AP
* **Parâmetros:**
  * Espessura pélvica ($e$): $27\text{ cm}$
  * Constante do aparelho ($C$): $35$
  * Corrente ($mA$): $150\text{ mA}$

#### Cálculo da Tensão ($kVp$):
$$kVp = (2 \times e) + C = (2 \times 27) + 35 = 54 + 35 = 89\text{ kVp}$$

* **Análise Técnica:** No sacro ($15^\circ$ cefálico) e cóccix ($10^\circ$ podálico), a angulação do feixe projeta os ossos sacrais livres da sobreposição da sínfise púbica. A tensão de **$89\text{ kVp}$** assegura penetração adequada na pelve densa.

---

### 3.3. Caso 3: Coluna Lombar em Incidência AP
* **Parâmetros:**
  * Espessura abdominal ($e$): $37\text{ cm}$
  * Constante do aparelho ($C$): $35$
  * Corrente ($mA$): $150\text{ mA}$

#### Cálculo da Tensão ($kVp$):
$$kVp = (2 \times e) + C = (2 \times 37) + 35 = 74 + 35 = 109\text{ kVp}$$

* **Análise Técnica:** A coluna lombar apresenta os maiores corpos vertebrais e a maior massa muscular e de vísceras sobrepostas. Uma tensão em torno de **$109\text{ kVp}$** com uso imprescindível de grade Bucky móvel (razão mínima de 10:1 ou 12:1) é mandatória para evitar o embaçamento da imagem decorrente do intenso espalhamento Compton.

---

## 4. Síntese Comparativa dos Segmentos da Coluna

| Segmento Vertebral | Número de Vértebras | Espessura Média Adulto | Tensão Típica ($kVp$) | Alinhamento do Feixe Central (RC) |
| :--- | :---: | :---: | :---: | :--- |
| **Coluna Cervical** | 7 (C1 a C7) | 12 a 15 cm | 65 a 75 kVp | C4 (nível da cartilagem tireoide) com $15^\circ$ a $20^\circ$ cefálico no AP. |
| **Coluna Torácica** | 12 (T1 a T12) | 28 a 34 cm | 85 a 100 kVp | T7 (8 a 10 cm abaixo da incisura jugular), perpendicular. |
| **Coluna Lombar** | 5 (L1 a L5) | 32 a 40 cm | 95 a 115 kVp | L4-L5 (nível da crista ilíaca), perpendicular. |
| **Sacro e Cóccix** | 1 Sacro + 1 Cóccix | 24 a 30 cm | 80 a 95 kVp | Ponto médio entre EIAS e sínfise púbica, angulado. |

---

## 📌 Conclusão

Ética profissional e física das radiações caminham juntas na formação do técnico em radiologia. Saber calcular o $kVp$ exato para uma coluna lombar protege o paciente contra doses desnecessárias de radiação (ALARA); saber manter o sigilo do exame e acolher com empatia protege a integridade humana e consolida a respeitabilidade do nosso registro no CRTR.

No próximo encontro, aprofundaremos a **osteologia descritiva das vértebras atípicas** (C1 Atlas, C2 Áxis e C7 proeminente) e os critérios essenciais de posicionamento radiográfico.

---

## 📚 Referências Técnicas
* **CONTER.** *Código de Ética dos Profissionais das Técnicas Radiológicas*. Resolução CONTER nº 15/2011 e atualizações.
* **BRASIL.** *Lei Federal nº 7.394, de 29 de outubro de 1985*. Regula o exercício da profissão de Técnico em Radiologia.
* **BONTRAGER, Kenneth L.; LAMPIGNANO, John P.** *Tratado de Posicionamento Radiográfico e Anatomia Associada*. 8ª edição. Elsevier.
* **SENAC SP.** *Unidade Curricular 3: Realizar Exames Radiológicos de Tórax, Abdômen e Coluna Vertebral*. Material instrucional.
