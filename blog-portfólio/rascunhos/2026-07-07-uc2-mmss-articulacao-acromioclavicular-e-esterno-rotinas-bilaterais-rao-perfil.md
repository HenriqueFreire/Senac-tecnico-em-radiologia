---
layout: post
title: "UC2 — Membros Superiores VI: Articulação Acromioclavicular (AC) Bilateral com e sem Carga e Estudo Radiológico do Esterno (Oblíqua RAO e Perfil)"
date: 2026-07-07 19:00:00 -0300
categories: [Técnico em Radiologia, UC2 - Membros Superiores e Inferiores]
tags: [radiologia, membros superiores, articulacao acromioclavicular, separacao acromioclavicular, metodo de pearson, estudo com carga, esterno, obliqua rao, perfil de esterno, borramento respiratorio, angulo de louis, biosseguranca, alara]
description: "Guia técnico sobre as incidências radiográficas da articulação acromioclavicular e esterno: o protocolo comparativo bilateral de Pearson com e sem carga (evitando o falso-negativo da preensão manual), a projeção em Oblíqua Anterior Direita (RAO) com borramento respiratório e o perfil esternal a 180 cm de DFOFI."
image:
  path: /assets/img/posts/uc2-esterno-acromioclavicular-anatomia.jpg
  alt: "Diagrama anatômico do esterno e da articulação acromioclavicular em vista anterior e oblíqua"
---

A transição entre o membro superior e a parede torácica anterior representa uma das regiões de maior convergência mecânica do corpo humano. Toda a força gerada pelo braço ou recebida por impactos diretos no ombro é canalizada através da **articulação acromioclavicular (AC)**, transmitida ao longo da clavícula e descarregada na face articular do **esterno** (articulação esternoclavicular).

No trauma ortopédico e na radiologia de urgência, quedas sobre a ponta do ombro (frequentes em ciclistas, motociclistas e praticantes de esportes de contato) lesionam com frequência os ligamentos acromioclaviculares e coracoclaviculares, exigindo uma avaliação radiográfica comparativa minuciosa. Paralelamente, traumas torácicos contusos (como impactos diretos contra o volante do automóvel em colisões frontais) demandam o estudo específico do osso esterno — um dos maiores desafios técnicos da radiologia convencional devido à sobreposição de estruturas anatômicas de densidades heterogêneas.

Nas aulas teóricas e práticas de Membros Superiores no laboratório de radiologia do Senac, aprofundamos os segredos operacionais dessas duas rotinas: o rigor do **Método de Pearson para articulações AC com e sem carga** (onde o erro clássico de mandar o paciente segurar o peso com as mãos pode gerar um laudo falsamente normal), a precisão angular da **Oblíqua Anterior Direita (RAO) do esterno** associada à **técnica de borramento respiratório**, e o **Perfil do esterno com DFOFI estendida a 180 cm**.

---

## 🦴 1. Anatomia Funcional e Biomecânica da Região Esternoclavicular e AC

![Anatomia do Esterno e Articulação Acromioclavicular](/assets/img/posts/uc2-esterno-acromioclavicular-anatomia.jpg)
*Figura 1: Representação anatômica em vista anterior e oblíqua anterolateral do gradil costal, esterno (manúbrio, ângulo de Louis, corpo e processo xifoide) e articulação acromioclavicular com os ligamentos coracoclaviculares (conoide e trapezoide).*

### A Articulação Acromioclavicular (AC)

A articulação AC é uma **sinovial plana (artrodia)** que conecta a extremidade acromial lateral da clavícula com a borda medial do acrômio da escápula:
1. **Ligamentos Acromioclaviculares (Superior e Inferior)**: Reforçam a cápsula articular e proporcionam a estabilidade estática no sentido ântero-posterior (horizontal).
2. **Ligamentos Coracoclaviculares (Conoide e Trapezoide)**: Fixam a face inferior do terço lateral da clavícula ao processo coracoide da escápula. São os estabilizadores verticais primários mais potentes da cintura escapular; quando se rompem, o peso do membro superior puxa a escápula para baixo, fazendo a clavícula saltar superiormente.

### Graus de Separação Acromioclavicular (Classificação de Rockwood / Allman)

```mermaid
flowchart TD
    subgraph AC_Graus["Espectro das Luxações Acromioclaviculares"]
        G1["Grau I: Entorse do ligamento AC<br/>• Ligamentos CC intactos<br/>• Radiografia sem desvio visível"]
        G2["Grau II: Ruptura do ligamento AC<br/>• Estiramento do ligamento CC<br/>• Subluxação com diástase < 50%"]
        G3["Grau III: Ruptura dos ligamentos AC e CC<br/>• Luxação completa (>100% de desnível)<br/>• Sinal da Tecla de Piano positivo"]
        G4["Graus IV a VI: Luxações Graves com Desvio<br/>• Desvio posterior no trapézio ou inferior"]
    end

    G1 --> G2 --> G3 --> G4
    style G1 fill:#2b9348,stroke:#007f5f,stroke-width:2px,color:#fff
    style G2 fill:#e9c46a,stroke:#e76f51,stroke-width:2px,color:#000
    style G3 fill:#e76f51,stroke:#d62828,stroke-width:2px,color:#fff
    style G4 fill:#d62828,stroke:#9d0208,stroke-width:2px,color:#fff
```

* **Sinal da Tecla de Piano**: No exame físico do paciente com lesão Grau III, a extremidade lateral da clavícula apresenta elevação anormal. Ao ser pressionada para baixo pelo examinador, ela reduz temporariamente e retorna imediatamente ao plano elevado assim que a pressão cessa, simulando a ação de uma tecla de piano.

---

## 🎯 2. Protocolo Radiográfico Bilateral da Articulação AC (Método de Pearson)

A avaliação da integridade dos ligamentos acromioclaviculares exige uma abordagem metodológica rigorosa. O exame deve obrigatoriamente seguir dois princípios fundamentais: **simetria bilateral simultânea** e **estudo dinâmico com estresse gravitacional (carga)**.

```mermaid
flowchart LR
    subgraph Metodo_Pearson["Protocolo Bilateral de Pearson (DFOFI 180 cm)"]
        F1["1ª Exposição: SEM CARGA<br/>(Avaliação basal em repouso)"] --> F2["2ª Exposição: COM CARGA<br/>(Pesos amarrados nos punhos)"]
        F2 --> F3["Análise Comparativa Simétrica<br/>(Diferença do espaço articular D vs E)"]
    end
```

### Por que o Exame DEVE ser Bilateral Simultâneo?

A largura do espaço articular acromioclavicular normal varia fisiologicamente entre indivíduos (de 1 mm a 3 mm). Sem uma incidência que inclua **ambas as articulações AC no mesmo filme e sob exatamente a mesma angulação e distância**, torna-se impossível determinar se uma assimetria discreta é uma variação anatômica congênita ou uma subluxação patológica traumática (Grau II de Rockwood).

### Parâmetros de Aquisição Básicos

* **Receptor de Imagem**: Chassi panorâmico 35x43 cm posicionado em sentido **transversal** na estativa vertical (Bucky mural).
* **Distância Foco-Receptor (DFOFI)**: **180 cm**.
  * *Justificativa*: A distância estendida de 180 cm reduz a divergência geométrica dos raios X periféricos, diminui a ampliação e permite captar os dois ombros em um único campo sem cortar as bordas laterais dos acrômios.
* **Raio Central**: Perpendicular (0°), incidindo na linha média corporal ao nível da **incisura jugular** (manúbrio esternal).

### O Erro Gravíssimo da Carga nas Mãos vs Pesos nos Punhos

A segunda fase do exame consiste na realização de uma radiografia idêntica com aplicação de carga (pesos de 3 kg a 5 kg em cada membro para adultos):

> 🚨 **REGRA DE OURO INEGOCIÁVEL (CUIDADO COM O FALSO-NEGATIVO)**:  
> Os pesos **NUNCA DEVEM SER SEGURADOS PELAS MÃOS DO PACIENTE**! Eles devem ser **amarrados aos punhos** com tiras de velcro, faixas elásticas ou sacos de areia suspensos.

#### Fisiopatologia do Falso-Negativo por Preensão Manual:
1. Quando o paciente **segura os pesos ativamente com as mãos**, ocorre contração isométrica vigorosa dos músculos flexores do antebraço, bíceps braquial, peitoral maior e deltoide.
2. Essa contração muscular comprime o membro superior cranialmente contra a escápula, atuando como um "elevador" mecânico do ombro.
3. Como resultado, a escápula é puxada ativamente para cima em direção à clavícula, **fechando artificialmente a diástase articular** e fazendo com que uma luxação de Grau II ou III apareça normal no filme!
4. Com os **pesos fixados exclusivamente nos punhos** e os membros relaxados, os músculos do ombro permanecem inativos. A gravidade exerce uma força de tração caudal contínua e pura sobre a escápula: se os ligamentos estiverem íntegros, a articulação mantém o alinhamento; se estiverem rompidos, o acrômio cai e a diástase torna-se evidente.

---

## 🦴 3. Anatomia e Topografia Radiográfica do Esterno

O osso esterno é um osso plano e esponjoso localizado na linha média da parede torácica anterior, dividindo-se em três porções fundamentais:

```mermaid
flowchart TD
    subgraph Esterno_Estrutura["Anatomia e Marcos Topográficos do Esterno"]
        M["Manúbrio Esternal<br/>• Incisura Jugular (Nível T2-T3)<br/>• Incisuras Clavicualres"]
        A["Ângulo Esternal / Ângulo de Louis<br/>• Sínfise Manubrioesternal (Nível T4-T5)<br/>• Nível do 2º Arco Costal"]
        C["Corpo do Esterno (Gladiolus)<br/>• Incisuras Costais (3º ao 7º arcos)<br/>• Nível de T5 a T9"]
        X["Processo Xifoide<br/>• Extremidade Cartilaginosa/Óssea<br/>• Nível Topográfico de T9-T10"]
    end

    M --> A --> C --> X
    style M fill:#1d3557,stroke:#457b9d,stroke-width:2px,color:#fff
    style A fill:#e63946,stroke:#d62828,stroke-width:2px,color:#fff
    style C fill:#457b9d,stroke:#1d3557,stroke-width:2px,color:#fff
    style X fill:#a8dadc,stroke:#457b9d,stroke-width:2px,color:#000
```

### O Dilema da Projeção Anteroposterior (AP/PA) Simples

Se realizarmos uma radiografia do tórax em AP ou PA pura com o raio central incidindo perpendicularmente no esterno, a imagem do osso desaparece quase por completo. Isso ocorre porque o esterno (uma lâmina óssea delgada de baixa densidade) fica posicionado exatamente na frente dos **densos corpos vertebrais da coluna torácica**, das massas costais paravertebrais e dos grandes vasos do mediastino.

Para dissociar o esterno da coluna torácica sem deformá-lo, o técnico em radiologia recorre a duas projeções especializadas: a **Oblíqua Anterior Direita (RAO)** e o **Perfil Verdadeiro**.

---

## 🧭 4. Incidência do Esterno em Oblíqua Anterior Direita (RAO)

A projeção em RAO (*Right Anterior Oblique*) é a chave para desenhar o corpo e o manúbrio esternal com contraste excepcional.

### Por que RAO e Jamais LAO?

```mermaid
flowchart LR
    subgraph Pos_RAO["Incidência em RAO (Correta)"]
        R1["Giro oblíquo direito (15°-20°)"] --> R2["Esterno projetado sobre a SILHUETA CARDÍACA"]
        R2 --> R3["Fundo homogêneo de densidade líquida/músculo"]
        R3 --> R4["Contorno do esterno destacado com nitidez"]
    end

    subgraph Pos_LAO["Incidência em LAO (Incorreta)"]
        L1["Giro oblíquo esquerdo"] --> L2["Esterno projetado sobre o HILO e VÉRTEBRAS"]
        L2 --> L3["Superposição densa e heterogênea"]
        L3 --> L4["Imagem poluída e sem valor diagnóstico"]
    end

    style Pos_RAO fill:#2d6a4f,stroke:#1b4332,stroke-width:2px,color:#fff
    style Pos_LAO fill:#6a040f,stroke:#370617,stroke-width:2px,color:#fff
```

* Na posição RAO, o paciente encosta a face anterior direita do tórax na estativa e roda o hemitórax esquerdo para fora.
* O coração situa-se primariamente no hemitórax esquerdo anterior. A rotação em RAO desloca a projeção do esterno **diretamente sobre a sombra densa e uniforme do coração (silhueta cardiovascular)**, enquanto a coluna vertebral torácica densa é desviada lateralmente para o lado esquerdo da imagem.
* O coração funciona como um filtro natural e homogêneo de tecido mole que gera um fundo de densidade estável contra o qual o contorno trabecular e cortical do esterno se destaca com perfeição.

### Grau de Rotação Corporal de Acordo com o Biotipo

O grau de obliquidade do paciente em RAO deve ser rigorosamente personalizado conforme a geometria do tórax:

| Biotipo Torácico | Morfologia do Tórax | Profundidade Ântero-Posterior | Obliquidade Corporal Necessária |
|:---|:---|:---|:---|
| **Astênico / Longilíneo** | Tórax estreito, delgado e plano | Raso (pouca profundidade AP) | **20° a 22° de rotação** |
| **Normostênico** | Tórax proporcional padrão | Moderada | **17° a 18° de rotação** |
| **Hiperstênico / Brevilíneo** | Tórax largo, musculoso e em barril | Muito profundo (grande diâmetro AP) | **15° a 16° de rotação** |

* **Regra Prática**: Quanto mais fino for o paciente no sentido ântero-posterior, maior deve ser o giro do tórax para separar o esterno da coluna dorsal!

### A Técnica de Borramento Respiratório (Autotomografia)

A incidência de esterno em RAO é o melhor exemplo clínico do uso deliberado do movimento respiratório para otimizar o diagnóstico:
1. Em vez de ordenar apneia (prender a respiração), o operador instrui o paciente a realizar **respirações curtas, contínuas, suaves e lentas** durante todo o disparo.
2. O painel radiográfico é configurado com **baixa corrente de filamento (mA baixo, entre 25 mA e 50 mA)** e **tempo de exposição longo (2 a 3 segundos)**:

$$mAs = mA \times t$$

3. O movimento das costelas e o fluxo vascular no parênquima pulmonar durante a respiração contínua **borram completamente as tramas pulmonares e as sombras costais**, tornando-as uma névoa uniforme. Como o esterno permanece imóvel em contato rígido contra o Bucky mural, sua arquitetura óssea surge límpida e cristalina!

---

## 🦴 5. Incidência do Esterno em Perfil (Perfil Verdadeiro a 180 cm)

A incidência em Perfil é indispensável para detectar afundamentos da cortical anterior, angulações em fraturas transversas de corpo ou manúbrio esternal e luxações retroesternais traumáticas.

### Posicionamento Passo a Passo

1. **Posição do Paciente**: Ortostase rigorosa em perfil estrito (lateral direito ou esquerdo) encostado no Bucky mural.
2. **A Manobra dos Braços e Ombros (Projeção Esternal)**:
   * O paciente deve **tracionar os dois ombros para trás**, cruzando as mãos atrás das costas na região lombar ou segurando os pulsos firmemente.
   * Essa manobra provoca a **retração escapular máxima** e empurra o esterno para a frente, eliminando a sobreposição indesejada dos músculos peitorais maiores, das cabeças umerais e dos tecidos moles dos braços sobre a cortical anterior do osso.
3. **Distância Foco-Receptor (DFOFI)**: **180 cm**.
   * *Por que 180 cm?* Na posição de perfil do tórax, a distância física real entre o plano do esterno (localizado na linha média anterior) e o filme radiográfico (encostado na pele lateral do tórax) é bastante grande (grande Distância Objeto-Filme - DOF). Uma DFOFI padrão de 100 cm causaria magnificação geométrica excessiva e penumbra prejudicial. Ao ampliar a distância para 180 cm, os raios centrais tornam-se quase paralelos, restaurando a nitidez geométrica das margens ósseas.
4. **Respiração**: **Inspiração profunda mantida (apneia inspiratória)**.
   * O ar retido no espaço aéreo retroesternal cria uma zona radiotransparente (escura) imediatamente atrás da cortical posterior do esterno, conferindo alto contraste à borda óssea interna.

---

## 📊 6. Matriz Técnica Comparativa e Fórmulas de Exposição

O cálculo da Kilovoltagem operacional segue o princípio da densidade tecidual e da espessura métrica:

$$kV = (2 \times \text{espessura em cm}) + C_{aparelho}$$

| Projeção / Exame | RC | Ponto Anatômico de Entrada | Posição dos Membros | Conduta Respiratória | DFOFI | Grade Bucky | Parâmetros Médios (kVp / mAs) |
|:---|:---|:---|:---|:---|:---|:---|:---|
| **Articulação AC Bilateral Sem Carga** | Perpendicular (0°) | Incisura Jugular (Linha média) | Membros relaxados ao lado do corpo | Apneia pós-expiração | 180 cm | Sim | 65 - 70 kVp / 14 - 18 mAs |
| **Articulação AC Bilateral Com Carga** | Perpendicular (0°) | Incisura Jugular (Linha média) | Pesos (3-5 kg) amarrados aos punhos | Apneia pós-expiração | 180 cm | Sim | 65 - 70 kVp / 14 - 18 mAs |
| **Esterno Oblíqua RAO** | Perpendicular (0°) | Meio do esterno (entre jugular e xifoide, 3 cm à esq. da coluna) | Tronco rodado 15°-20° (RAO) | Borramento respiratório (2-3s suaves) | 100 cm | Sim | 68 - 74 kVp / 30 - 45 mAs |
| **Esterno Perfil** | Perpendicular (0°) | Ponto médio da borda lateral do corpo esternal | Braços estendidos para trás com mãos unidas | Apneia inspiratória máxima | 180 cm | Sim | 75 - 80 kVp / 25 - 35 mAs |

---

## 🛡️ 7. Proteção Radiológica e Boas Práticas ALARA

O estudo radiográfico do esterno e da articulação acromioclavicular exige vigilância estrita quanto aos riscos de superexposição de órgãos vizinhos radiosensíveis:

1. **Proteção da Glândula Tireoide e Gônadas**:
   * Sempre que o protetor tireoidiano não se sobrepuser à incisura jugular ou às articulações esternoclaviculares, seu emprego é recomendado.
   * O avental plumbífero deve ser devidamente adaptado sobre a região pélvica do paciente em ortostase para atenuar o espalhamento gonadal.
2. **Colimação Colateral Rigorosa no Esterno**:
   * O esterno mede apenas 2 a 3 cm de largura. Permitir que o colimador permaneça aberto em largura de tórax total gera uma quantidade imensa de radiação espalhada (efeito Compton) pelo ar e pelas costelas, o que degrada gravemente a resolução de contraste da cortical esternal. Colimar o feixe estritamente em uma faixa vertical estreita de 8 a 10 cm de largura eleva a qualidade diagnóstica e protege as mamas e os pulmões contra doses desnecessárias.
3. **Avaliação Cuidadosa da Aplicação de Carga em Traumas**:
   * Se o paciente apresentar dor aguda excruciante, deformidade óssea visível ou suspeita evidente de fratura de clavícula associada, **a manobra com carga NÃO deve ser realizada sem expressa indicação e avaliação do médico assistente**, sob risco de desvio de fragmentos fraturados.

---

## 📱 Post Pronto para Divulgação no LinkedIn

Abaixo, a estrutura completa para publicação do artigo no LinkedIn com linguagem técnica e alto poder de engajamento:

```text
⚖️ Articulação Acromioclavicular com Carga: Você ainda comete o erro clássico que gera falso-negativo no laudo?

Na radiologia de emergência e trauma esportivo, diagnosticar luxações acromioclaviculares (separações AC) exige a comparação dinâmica bilateral: a clássica incidência de Pearson (sem carga vs com carga).

Mas existe um detalhe de técnica radiográfica que separa o profissional experiente do novato desatento:

🚨 Por que os pesos NUNCA devem ser segurados com as mãos?
Se você pedir para o paciente segurar os halteres com as mãos, ele ativará involuntariamente os músculos flexores, bíceps e deltoide. Essa contração puxa o braço para cima, reduzindo o desnível articular e mascarando uma rotura ligamentar de Grau II ou III de Rockwood.
👉 A regra de ouro: Os pesos (3 a 5 kg) DEVEM ser amarrados exclusivamente nos PUNHOS! Com os ombros relaxados, a gravidade traciona caudalmente a escápula, tornando qualquer diástase patológica evidente.

Além da articulação AC, dominamos o estudo radiográfico do Esterno:
• Por que a Oblíqua Anterior Direita (RAO) e nunca LAO? Porque o giro em RAO projeta o esterno sobre a sombra homogênea do coração, desacoplando-o da coluna dorsal densa!
• A técnica de borramento respiratório (autotomografia com 2 a 3 segundos de exposição contínua) para borrar os arcos costais.
• O Perfil do esterno executado a 180 cm de DFOFI com retração escapular ativa e apneia inspiratória.

Confira a matriz completa de parâmetros técnicos, biomecânica articular e fórmulas de exposição no artigo detalhado no 1º comentário! 👇

#Radiologia #TecnicoEmRadiologia #ArticulacaoAcromioclavicular #Esterno #MetodoDePearson #OblíquaRAO #TraumaRadiologico #Biomecanica #ProtecaoRadiologica #ALARA #Senac
```

---

## 📚 Referências Consolidadas

* BONTRAGER, Kenneth L.; LAMPIGNANO, John P. **Tratado de Posicionamento Radiográfico e Anatomia Associada**. 8. ed. Rio de Janeiro: Elsevier, 2015.
* BUSHONG, Stewart C. **Ciência Radiológica para Tecnólogos: Física, Biologia e Proteção Radiológica**. 10. ed. Rio de Janeiro: Elsevier, 2014.
* BIASOLI JR., Antonio. **Técnicas Radiográficas: Princípios Físicos, Anatomia Básica e Posicionamento**. 2. ed. Rio de Janeiro: Rubio, 2016.
* BRASIL. Ministério da Saúde. Agência Nacional de Vigilância Sanitária (ANVISA). **Resolução RDC nº 611**, de 9 de março de 2022. Estabelece os requisitos sanitários para a organização e o funcionamento de serviços de radiologia diagnóstica ou intervencionista. Diário Oficial da União, 2022.
* COMISSÃO NACIONAL DE ENERGIA NUCLEAR (CNEN). **CNEN NN 3.01: Diretrizes Básicas de Proteção Radiológica**. Rio de Janeiro: CNEN, 2014.
