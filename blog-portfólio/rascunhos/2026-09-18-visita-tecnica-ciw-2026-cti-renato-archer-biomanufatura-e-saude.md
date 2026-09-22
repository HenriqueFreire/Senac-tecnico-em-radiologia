---
layout: post
title: "Visita Técnica — Campinas Innovation Week (CIW 2026): A Revolução do InVesalius, Biomanufatura 3D do CTI Renato Archer e o Futuro da Radiologia"
date: 2026-09-18 10:00:00 -0300
categories: [Técnico em Radiologia, Visitas Técnicas e Inovação]
tags: [radiologia, ciw 2026, cti renato archer, promed, invesalius, biomanufatura, impressao 3d medica, tomografia computadorizada, ressonancia magnetica, biomodelos, proteses, sus, senac]
description: "Estudo aprofundado a partir do Campinas Innovation Week (CIW 2026): a biblioteca e software open-source InVesalius do CTI Renato Archer (Programa ProMED), sua arquitetura técnica para converter exames DICOM de TC e RM em malhas 3D para impressoras e próteses cirúrgicas no SUS."
image:
  path: /assets/img/posts/road-to-crtr-cover.jpg
  alt: "Interface da radiologia diagnóstica, tomografia computadorizada e reconstrução tridimensional"
---

Durante a semana de 14 a 18 de setembro de 2026, participamos de uma imersão técnica no **Campinas Innovation Week (CIW 2026)**, realizado no histórico Pátio Ferroviário de Campinas/SP. Em meio a discussões sobre inteligência artificial, robótica e tecnologias de ponta, um dos destaques mais expressivos para o setor da saúde foi o trabalho desenvolvido pelo **CTI Renato Archer (Centro de Tecnologia da Informação Renato Archer - MCTI)**, sediado em Campinas e pioneiro absoluto no Brasil e no mundo em **Tecnologias 3D, Biomanufatura e Reconstrução Médica Tridimensional**.

O CTI é o criador do **InVesalius**, uma consagrada suíte e biblioteca computacional de código aberto que transforma pilhas de imagens bidimensionais de **Tomografia Computadorizada (TC)** e **Ressonância Magnética (RM)** em modelos tridimensionais de alta fidelidade para impressoras 3D, planejamento cirúrgico e confecção de próteses personalizadas pelo **Sistema Único de Saúde (SUS)**.

---

## 🔬 1. A Biblioteca InVesalius e o Programa ProMED

Criado em **2001** no âmbito do **ProMED** (Programa de Pesquisa, Desenvolvimento e Inovação em Aplicações de Tecnologias 3D na Medicina/Saúde), o software público brasileiro **InVesalius** (homenagem a Andreas Vesalius, o pai da anatomia moderna) é distribuído gratuitamente sob licença **GNU GPLv2** e já é utilizado em mais de **170 países**.

```mermaid
flowchart TD
    subgraph Arquitetura_InVesalius["Arquitetura Computacional do InVesalius (CTI Renato Archer)"]
        A["1. Entrada: Exames Médicos DICOM<br/>(Tomografia Computadorizada ou Ressonância Magnética)"] --> B["2. Backend em Python & GDCM<br/>• Leitura e indexação da pilha de cortes axiais<br/>• Processamento matricial com NumPy / SciPy"]
        B --> C["3. Segmentação & Filtros (ITK / Limiarização HU)<br/>• Seleção por densidade radiológica ou intensidade de sinal<br/>• Criação de máscaras anatômicas 2D/3D"]
        C --> D["4. Renderização & Superfície 3D (VTK)<br/>• Algoritmo de Marching Cubes (extração de isosuperfícies)<br/>• Reconstrução Multiplanar (MPR) e Volume Rendering (3D VR)"]
        D --> E["5. Saída e Aplicação Biomédica<br/>• Exportação de Malhas 3D: STL, OBJ, PLY<br/>• Módulo de Neuronavigação Cirúrgica em Tempo Real<br/>• Impressão 3D e Modelagem CAD de Próteses Personalizadas"]
    end
```

### Principais Componentes Tecnológicos da Biblioteca:
* **Linguagem Principal**: **Python**, garantindo modularidade e integração rápida com algoritmos científicos.
* **Manipulação de DICOM**: Integração com a biblioteca **GDCM (Grassroots DICOM)** para decodificação de metadados clínicos e matrizes de atenuação.
* **Processamento Gráfico e Visão Tridimensional**: Uso do **VTK (Visualization Toolkit)** para renderização volumétrica e geração da malha poligonal pelo algoritmo de *Marching Cubes*.
* **Interface e Computação**: **wxPython** para a interface gráfica multiplataforma e **NumPy/SciPy** para álgebra linear e manipulação de tensores volumétricos.

---

## 🦴 2. Da Imagem Radiológica à Prótese Sob Medida

A biblioteca permite um fluxo completo e determinístico que converte o exame realizado na sala de radiologia em uma peça cirúrgica de precisão milimétrica:

```mermaid
flowchart LR
    subgraph Pipeline_Protese["Pipeline Clínico: Tomografia -> Impressora 3D -> Prótese"]
        TC["1. Aquisição TC / RM<br/>(Cortes submilimétricos)"] --> SEG["2. Segmentação InVesalius<br/>(Limiar de Unidades HU)"]
        SEG --> STL["3. Malha STL<br/>(Topologia 3D)"]
        STL --> CAD["4. Modelagem CAD/CAM<br/>(Espelhamento Anatômico)"]
        CAD --> IMP["5. Impressão 3D / Usinagem<br/>(Titânio SLM / Polímero PEEK)"]
    end
```

### 1. Segmentação por Unidades Hounsfield (HU) na Tomografia:
O operador ou cirurgião seleciona a faixa de densidade radiológica no InVesalius para individualizar tecidos específicos:
* **Tecido Ósseo Compacto e Esponjoso**: $+200\text{ a }+3000\text{ HU}$;
* **Tecidos Moles e Músculos**: $+20\text{ a }+80\text{ HU}$;
* **Vasos com Contraste Iodado (Angiotomografia)**: $+150\text{ a }+500\text{ HU}$ (permitindo isolar aneurismas e malformações vasculares cerebrais ou aórticas).

### 2. Segmentação em Ressonância Magnética (RM):
Para tecidos moles sem densidade óssea acentuada (como fibrocartilagens articulares, discos intervertebrais, meniscos e tumores de partes moles), o software opera com gradientes de contraste em sequências $T1$, $T2$ e densidade de prótons.

### 3. Modelagem de Próteses Personalizadas (Cranioplastias e Bucomaxilofacial):
Em pacientes que sofreram perda óssea extensa (por exemplo, traumatismo craniano grave ou ressecção tumoral mandibular):
1. O InVesalius gera a malha 3D da falha óssea;
2. Em software CAD, realiza-se o **espelhamento digital da anatomia contralateral saudável** para desenhar o implante perfeito;
3. O arquivo é enviado para manufatura aditiva direta em **Titânio grau médico (fusão seletiva a laser / SLM)** ou **polímero PEEK**, resultando em uma prótese com encaixe anatômico perfeito.

---

## 🏥 3. O Impacto Social do Programa ProMED no SUS

O trabalho pioneiro do CTI Renato Archer com o SUS ao longo de mais de duas décadas consolidou avanços cirúrgicos extraordinários:

1. **Biomodelos Anatômicos 1:1**: Réplicas físicas esterilizáveis que o cirurgião manipula no centro cirúrgico. Permite a **pré-moldagem de placas e parafusos de fixação antes da incisão cirúrgica**.
2. **Redução do Tempo Cirúrgico e Anestésico**: Cirurgias de alta complexidade (como osteotomias pélvicas, deformidades craniofaciais e separação de gêmeos siameses) têm o tempo de mesa reduzido em até **duas horas (30% a 50%)**.
3. **Segurança do Paciente e Economia de Recursos**: Menor tempo cirúrgico traduz-se em menor sangramento, menor necessidade de transfusões de hemocomponentes, menor risco de infecção hospitalar e rápida rotatividade de leitos de UTI.
4. **Neuronavigação Guiada por Imagem**: O InVesalius conta com um módulo de navegação intracraniana em tempo real, integrando câmeras de rastreamento espacial para guiar biópsias cerebrais e aplicações de **Estimulação Magnética Transcraniana (EMT)**.

---

## 💡 4. O Papel Estratégico do Técnico em Radiologia

Para que a biblioteca do InVesalius e os centros de biomanufatura consigam produzir modelos e próteses com precisão submétrica, a qualidade do exame gerado pelo técnico em radiologia na ponta é o fator determinante:

* **Voxel Isotrópico ($x = y = z$)**: O operador deve parametrizar cortes finos ($\le 0,5\text{ a }1,0\text{ mm}$) e matriz adequada ($512\times 512$), evitando o efeito de serrilhado/degrau (*step artifacts*) na reconstrução tridimensional.
* **Posicionamento e Estabilidade**: Qualquer micro-movimento do paciente durante o *scan* introduz artefatos de borramento que distorcem o cálculo da malha poligonal.
* **Visão Além da Tela**: Compreender que o arquivo DICOM exportado não é uma foto estática, mas um conjunto de coordenadas espaciais e biomédicas fundamentais para a cirurgia personalizada.

---

## 📱 Post Pronto para Divulgação no LinkedIn

```text
🔬 Do DICOM à Prótese de Titânio: Como o software livre InVesalius (CTI Renato Archer) revoluciona a Medicina 3D e o SUS!

Você sabia que o Brasil é referência mundial em software de reconstrução médica 3D de código aberto?

Desenvolvido pelo CTI Renato Archer (MCTI) em Campinas no âmbito do Programa ProMED, o InVesalius é uma suíte computacional em Python que transforma exames de Tomografia Computadorizada (TC) e Ressonância Magnética (RM) em modelos tridimensionais (STL) para impressoras 3D e confecção de próteses personalizadas!

🏥 Por que isso muda o jogo no SUS?
1️⃣ Biomodelos 1:1: Cirurgiões manuseiam a réplica anatômica real da fratura ou tumor antes de entrar na sala cirúrgica.
2️⃣ Pré-moldagem de Implantes: Placas de fixação são moldadas previamente, reduzindo o tempo cirúrgico em até 2 horas e diminuindo o risco de infecção!
3️⃣ Próteses Customizadas: Cranioplastias e reconstruções bucomaxilofaciais em titânio sob medida com encaixe perfeito.
4️⃣ Neuronavigação Integrada: Rastreamento cirúrgico intracraniano em tempo real.

E na base de tudo isso está o Técnico em Radiologia: a precisão do corte tomográfico e o voxel isotrópico determinam o sucesso do modelo 3D impresso!

Confira o artigo técnico completo com esquemas da arquitetura do InVesalius no 1º comentário! 👇

#Radiologia #TecnicoEmRadiologia #CTIRenatoArcher #InVesalius #ProMED #Biomanufatura #Impressao3DMedica #TomografiaComputadorizada #RessonanciaMagnetica #SUS #MedicinaPersonalizada #Senac
```

---

## 📚 Referências Consolidadas

* INVESALIUS. **InVesalius 3: Software Livre de Reconstrução Tridimensional de Imagens Médicas**. Campinas: Centro de Tecnologia da Informação Renato Archer (CTI/MCTI), 2026. Disponível em: <https://invesalius.github.io/>.
* SILVA, Jorge Vicente Lopes da; et al. **Tecnologias 3D na Saúde: Da Tomografia à Bioimpressão**. Campinas: CTI Renato Archer / MCTI, 2022.
* BONTRAGER, Kenneth L.; LAMPIGNANO, John P. **Tratado de Posicionamento Radiográfico e Anatomia Associada**. 8. ed. Rio de Janeiro: Elsevier, 2015.
* BUSHONG, Stewart C. **Ciência Radiológica para Tecnólogos: Física, Biologia e Proteção Radiológica**. 10. ed. Rio de Janeiro: Elsevier, 2014.
* BRASIL. Ministério da Ciência, Tecnologia e Inovação (MCTI). **ProMED: Tecnologias 3D aplicadas à Medicina e Saúde Pública**. Brasília: MCTI, 2024.
