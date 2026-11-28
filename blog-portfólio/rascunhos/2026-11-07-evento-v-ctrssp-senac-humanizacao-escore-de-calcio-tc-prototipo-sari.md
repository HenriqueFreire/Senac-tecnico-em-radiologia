---
title: "V CTRSSP Senac SP: Da Humanização no Cuidado à Tomografia Cardíaca e Inovação em Radioproteção"
date: 2026-11-07 13:00:00 -0300
categories: [Eventos e Visitas Técnicas, Congressos e Inovação]
tags: [v-ctrssp, congresso-radiologia, senac, humanizacao, tomografia-computadorizada, escore-de-calcio, siemens-healthineers, syngo-via, radioprotecao, prototipo-sari, alara]
description: "Cobertura técnica da participação no V CTRSSP (V Congresso de Técnicas Radiológicas do Senac SP): conferências magnas de acolhimento humanizado, oficina prática com workstation Siemens syngo.via para quantificação de Escore de Cálcio Coronariano (Agatston) em TC multislice e a mostra científica com o protótipo SARI para estabilização de receptores de imagem."
mermaid: true
math: true
image:
  path: /assets/img/posts/v-ctrssp-senac-2026-destaques.jpg
  alt: Painel representativo do V Congresso de Técnicas Radiológicas do Senac SP destacando workstation tomográfica de escore de cálcio e protótipo de suporte de receptor SARI
---

No dia **07 de novembro de 2026**, véspera da celebração mundial da descoberta dos raios X por Wilhelm Conrad Röntgen (08 de novembro — Dia do Profissional das Técnicas Radiológicas), participei do **V CTRSSP (V Congresso de Técnicas Radiológicas do Senac São Paulo)**.

O congresso consolidou-se como um dos espaços mais ricos de convergência acadêmica e profissional da área de diagnóstico por imagem no estado, reunindo estudantes, docentes, engenheiros biomédicos e profissionais do mercado de trabalho. A programação articulou os três pilares que definem a radiologia contemporânea: **humanização profunda no acolhimento**, **domínio de ferramentas avançadas de pós-processamento tomográfico** e **inovação em biossegurança e radioproteção**.

```mermaid
flowchart TD
    subgraph CTRSSP["V CTRSSP — V Congresso de Técnicas Radiológicas do Senac SP"]
        Eixo1["1. Humanização & Ética Clínica<br/>'Enxergar a pessoa por trás da imagem'"]
        Eixo2["2. TC Avançada (Siemens Healthineers)<br/>Escore de Cálcio Coronariano & ECG Gating"]
        Eixo3["3. Mostra Científica & Radioproteção<br/>Protótipo SARI (Suporte de Detector)"]
        
        Eixo1 --- Eixo2 --- Eixo3
    end
```

---

## 1. Humanização: O Olhar Além dos Escalares e Densidades

A conferência de abertura do auditório principal trouxe uma reflexão basilar que ecoou durante todo o evento:

> *"Na radiologia, a gente é treinado para olhar a imagem. Mas o mercado de trabalho não contrata apenas quem olha a imagem; contrata quem enxerga a pessoa por trás dela."*

Na rotina técnica, é comum que a complexidade dos parâmetros — quilovoltagem ($kV$), tempo de disparo, posicionamentos angulares de alta precisão e controle de radiação espalhada — monopolize a atenção do operador. Contudo, para o paciente deitado na mesa Bucky ou entrando no gantry da tomografia, aquele exame representa frequentemente um momento de medo, vulnerabilidade, dor aguda ou a suspeita de uma patologia grave.

O acolhimento humanizado, a escuta qualificada, a conferência de dois identificadores inequívocos antes da exposição e a explicação prévia do procedimento em linguagem acessível não são "detalhes de etiqueta": são salvaguardas essenciais de segurança do paciente, que reduzem a ansiedade, minimizam movimentações involuntárias e evitam a repetição desnecessária de doses de radiação (Princípio ALARA).

---

## 2. Pós-Processamento Tomográfico: Escore de Cálcio Coronariano (Siemens Healthineers)

Um dos pontos altos do congresso foi a oficina prática em estações de trabalho de Tomografia Computadorizada (TC) de alta resolução, utilizando a plataforma clínica **Siemens Healthineers syngo.via** com o módulo dedicado **CT CaScoring**.

```mermaid
flowchart LR
    A["Aquisição TC Sincronizada (ECG Gating)"] --> B["Identificação de Densidades > 130 HU"]
    B --> C["Segmentação das Artérias (LAD, LCx, RCA)"]
    C --> D["Cálculo do Escore de Agatston"]
    D --> E["Estratificação de Risco Cardiovascular"]
```

### 2.1. O Princípio Clínico do Escore de Cálcio
O estudo tomográfico de **Escore de Cálcio** é um exame rápido, sem contraste iodado endovenoso, cujo objetivo é detectar e quantificar placas ateroscleróticas calcificadas nas paredes das artérias coronárias epicárdicas. 

Como a calcificação é um marcador biológico direto da carga aterosclerótica coronariana, o exame serve como uma das ferramentas preditivas mais confiáveis para estratificação de risco de infarto agudo do miocárdio (IAM):

* **Limiar Físico de Detecção:** Áreas contíguas de atenuação com valor superior a **$130\text{ Unidades Hounsfield (HU)}$** e volume mínimo de $1\text{ mm}^3$ (geralmente $\ge 3$ pixels contíguos).
* **Fórmula de Agatston:** O escore pondera a área da placa ($A$ em $\text{mm}^2$) multiplicada por um fator densitométrico ($F$ de 1 a 4) baseado no pico de HU da lesão:
  $$\text{Score} = A \times F$$
  * $F = 1$ para $130 - 199\text{ HU}$
  * $F = 2$ para $200 - 299\text{ HU}$
  * $F = 3$ para $300 - 399\text{ HU}$
  * $F = 4$ para $\ge 400\text{ HU}$

### 2.2. A Importância da Sincronização Eletrocardiográfica (ECG Gating)
A movimentação cardíaca em frequências de 60 a 80 batimentos por minuto inviabiliza a aquisição tomográfica convencional sem artefatos de borramento. O técnico em tomografia deve dominar a aplicação do **ECG Gating prospectivo**: o feixe de raios X é disparado exclusivamente na fase diastólica média/tardia (entre 70% e 75% do intervalo R-R), momento em que o miocárdio atinge sua menor velocidade de contratilidade.

Na workstation do evento, exploramos a segmentação multiaxial das artérias coronárias principais:
1. **LAD (*Left Anterior Descending* / Descendente Anterior):** Principal responsável pela irrigação da parede anterior e septo do ventrículo esquerdo.
2. **LCx (*Left Circumflex* / Circunflexa):** Irrigação da parede lateral e posterior ventricular.
3. **RCA (*Right Coronary Artery* / Coronária Direita):** Irrigação do ventrículo direito e nó sinoatrial.

O domínio do software demonstrou na prática como a atuação assertiva do operador na seleção de cortes, eliminação de artefatos de respiração e delimitação anatômica estrita garante um laudo cardiológico quantitativo de altíssima fidelidade.

---

## 3. Mostra Científica de Protótipos: Projeto SARI

No espaço destinado aos trabalhos científicos e projetos de conclusão, destacou-se o projeto **SARI — Suporte de Apoio de Receptor de Imagem**, desenvolvido por estudantes e pesquisadores da rede Senac.

```mermaid
flowchart TD
    subgraph SARI["SARI — Suporte de Apoio de Receptor de Imagem"]
        P1["Problema Clínico:<br/>Dificuldade de sustentação manual do detector digital/chassi em pacientes graves/acamados"]
        P2["Exigência Normativa:<br/>RDC ANVISA nº 611 proíbe sustentação do receptor por profissionais ou acompanhantes"]
        P3["Solução de Engenharia:<br/>Braço mecânico articulado, higienizável (PVC) com ajuste angular de altura e inclinação"]
        P4["Benefício Direto:<br/>Zero dose ocupacional por sustentação manual + conforto para o paciente acamado"]
        
        P1 --> P3
        P2 --> P3
        P3 --> P4
    end
```

### 3.1. Relevância para a Proteção Radiológica
A legislação sanitária brasileira (**RDC ANVISA nº 611/2022**, artigo 47) e as normas da CNEN são taxativas: *membros da equipe de radiologia ou acompanhantes jamais devem segurar o receptor de imagem durante o disparo*, a menos em condições absolutamente excepcionais onde todos os dispositivos mecânicos de contenção falharem (e, ainda assim, com blindagem total de EPIs plumbíferos).

Contudo, na realidade de prontos-socorros e leitos hospitalares, o técnico frequentemente atende pacientes idosos, politraumatizados ou com dor severa incapazes de apoiar o detector radiográfico nas costas ou membros.

### 3.2. Características Construtivas do Protótipo
O protótipo físico do SARI apresentou soluções funcionais elegantes e de baixo custo:
* **Estrutura Modular em PVC Industrial:** Material leve, resistente, quimicamente inerte a soluções desinfetantes hospitalares (álcool 70% e hipoclorito de sódio) e plenamente compatível com as normas da NR-32.
* **Articulação Multiaxial com Travamento Rápido:** Permite regular alturas e angulações diversas, adaptando-se a macas, cadeiras de rodas e leitos de UTI.
* **Redução de Repetições de Exame:** A estabilidade mecânica do suporte elimina o tremor manual ou a queda do chassi no instante da exposição, erradicando artefatos de movimento e poupando dose no paciente.

---

## 4. Conclusão: O Perfil do Novo Técnico em Radiologia

Participar de eventos de ponta como o **V CTRSSP** reforça que a formação técnica de excelência não se encerra nas quatro paredes do laboratório. 

O mercado contemporâneo de saúde busca um profissional que combine:
1. **Rigor Físico-Matemático e Tecnológico:** Capacidade de dialogar de igual para igual com ferramentas complexas de pós-processamento tomográfico (como o *CaScoring*) e sistemas PACS/RIS.
2. **Consciência de Engenharia e Radioproteção:** Postura proativa na busca e no desenvolvimento de soluções ergonômicas e mecânicas (como o *SARI*) para cumprir a RDC 611 e proteger vidas.
3. **Sensibilidade Humana Inegociável:** A convicção profunda de que atrás de cada densidade óssea, imagem DICOM ou reconstrução 3D existe um ser humano confiando sua integridade em nossas mãos.
