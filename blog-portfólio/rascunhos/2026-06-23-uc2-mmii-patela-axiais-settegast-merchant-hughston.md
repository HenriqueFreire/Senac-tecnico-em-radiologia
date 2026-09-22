---
title: "Radiografia Axial de Patela e Joelho Especial: Anatomia Femoropatelar, Sulco Troclear e Métodos de Settegast, Merchant e Hughston"
date: 2026-06-23 10:00:00 -0300
categories: [Técnico em Radiologia, UC2 - Membros Inferiores e Superiores]
tags: [membros-inferiores, joelho, patela, axial-de-patela, settegast, merchant, hughston, sulco-troclear, condromalacia, rotinas-radiograficas, posicionamento]
math: true
mermaid: true
image:
  path: /assets/img/posts/uc2-patela-articulacao-femoropatelar-axial.jpg
  alt: "Anatomia Radiológica da Articulação Femoropatelar, Sulco Troclear e Projeção Axial da Patela"
---

A articulação do joelho não se limita ao contato de suporte de peso entre o fêmur e a tíbia. Em sua face anterior opera uma engrenagem biomecânica de precisão milimétrica: a **Articulação Femoropatelar (ou Patelofemoral)**. Nela, o maior osso sesamoide do corpo humano — a **Patela** — desliza sobre a vertente sinuosa da **superfície patelar do fêmur (o sulco troclear)**.

Nas salas de pronto-socorro ortopédico e ambulatórios de medicina esportiva, as queixas de "dor anterior no joelho", "estalos ao agachar", sensações de falseio e traumas diretos contra o painel do carro em colisões frontais são extremamente comuns. No entanto, as radiografias convencionais em AP e Perfil apresentam uma limitação crítica: o AP sobrepõe a patela à densa massa dos côndilos femorais, enquanto o perfil sobrepõe as facetas articulares medial e lateral.

Para "abrir" o espaço femoropatelar e avaliar com precisão subluxações, displasias trocleares e fraturas verticais, recorre-se às **incidências axiais tangenciais de patela**. Durante as aulas da **UC2 (Realizar exames radiológicos em membros inferiores e membros superiores)** no Senac, exploramos as indicações, a geometria e o rigor técnico dos clássicos métodos de **Merchant, Settegast e Hughston**, desvendando inclusive uma contraindicação clínica vital que todo técnico em radiologia deve respeitar.

---

## 🦴 1. Anatomia Funcional e Biomecânica da Articulação Femoropatelar

A patela é um osso sesamoide triangular localizado no interior do tendão do músculo quadríceps femoral, funcionando como uma roldana móvel que amplia a vantagem mecânica de alavanca do quadríceps na extensão da perna:

![Articulação Femoropatelar em Axial](/assets/img/posts/uc2-patela-articulacao-femoropatelar-axial.jpg)
*Figura 1: Representação esquemática axial da articulação femoropatelar distal. Visualização da patela articulada sobre o sulco intercondilar (sulco troclear), delimitado pelos côndilos e epicôndilos medial e lateral do fêmur, com a fossa intercondilar posterior.*

```mermaid
flowchart TD
    Complexo["Complexo Patelofemoral"]
    
    Complexo --> Patela["Patela (Osso Sesamoide)"]
    Complexo --> Troclea["Tróclea Femoral (Superfície Patelar)"]
    
    Patela --> Base["Base (Superior): Inserção do tendão quadricipital"]
    Patela --> Apice["Ápice (Inferior): Origem do ligamento patelar"]
    Patela --> Facetas["Face Posterior Articular:<br/>• Faceta Lateral (Mais ampla e inclinada)<br/>• Faceta Medial (Mais estreita e íngreme)"]
    
    Troclea --> Sulco["Sulco Troclear em 'V' aberto<br/>Vertente lateral mais alta que a medial<br/>(Estabilizador ósseo contra luxação lateral)"]
```

### 1.1. As Facetas Articulares e o Encaixe Troclear
A face articular posterior da patela é revestida pela camada de cartilagem hialina mais espessa de todo o esqueleto humano (podendo atingir até $5    ext{ a }6    ext{ mm}$ de espessura no adulto jovem), projetada para dissipar forças de compressão que chegam a mais de $7$ vezes o peso corporal durante um agachamento profundo.
* **Crista Vertical Central:** Divide a face posterior em duas facetas:
  * **Faceta Lateral:** Notoriamente mais larga, longa e côncava, articula-se com a vertente lateral da tróclea femoral.
  * **Faceta Medial:** Menor e mais íngreme.
* **A Vertente Lateral da Tróclea:** Anatomicamente, o lábio lateral da tróclea femoral é mais alto e proeminente do que o medial. Essa crista óssea lateral atua como um anteparo físico mecânico, impedindo que a patela seja tracionada para fora do trilho (luxação patelar lateral) pela linha de força oblíqua do quadríceps (**Ângulo Q**).

---

## 💥 2. Patologia, Traumatologia e Alertas Clínicos Mandatórios

```mermaid
flowchart TD
    Clinica["Apresentação Clínica e Padrão de Lesão"]
    
    Clinica --> T1["Trauma Direto / Impacto Agudo<br/>(Painel de carro / Queda sobre o joelho)"]
    Clinica --> T2["Entorse com Valgo e Rotação<br/>(Falseio súbito no esporte)"]
    Clinica --> T3["Dor Anterior Retropatelar Crônica<br/>(Piora ao descer escadas ou agachar)"]

    T1 --> SuspeitaFratura["Suspeita de Fratura Transversa da Patela"]
    SuspeitaFratura --> ALERTA["🚨 CONTRAINDICAÇÃO ABSOLUTA DE SETTEGAST!<br/>Nunca fletir o joelho além de 90°!<br/>Realizar Perfil Estrito ou Merchant Suave"]

    T2 --> Luxacao["Subluxação / Luxação Lateral da Patela<br/>Ruptura do Ligamento Patelofemoral Medial (LPFM)"]
    T3 --> Condro["Condromalácia Patelar / Displasia Troclear<br/>Avaliação do Ângulo de Merchant e Sulco"]
```

### 2.1. O Alerta Vital: Por que NÃO fazer Settegast em Suspeita de Fratura Aguda?
Uma das questões mais críticas de segurança do paciente no pronto-socorro:
* **Mecanismo da Fratura Transversa:** A fratura transversa da patela divide o osso em polo superior e polo inferior.
* **O Perigo da Flexão:** O tendão do quadríceps insere-se na base superior e o ligamento patelar no ápice inferior. Se o técnico flexionar agudamente o joelho do paciente a mais de $90^\circ$ (exigência do Método de Settegast), a contração reflexa do quadríceps traciona violentamente o fragmento proximal para cima, **deslocando e separando os fragmentos ósseos**, rompendo os retináculos laterais e transformando uma fissura cirurgicamente simples em uma lesão cominutiva com perda de congruência articular.
* 🚨 **Regra de Segurança:** Frente a trauma recente com suspeita de fratura de patela, realize primeiramente o **Perfil Estrito sem carga**. O exame axial só deve ser realizado se o perfil demonstrar integridade cortical ou através do **Método de Merchant a $45^\circ$ suave**, NUNCA com hiperflexão!

### 2.2. Condromalácia Patelar e Ângulo de Congruência
A condromalácia consiste no amolecimento e na degeneração progressiva da cartilagem articular patelar. Na incidência axial, avalia-se:
* **Ângulo do Sulco Troclear:** Formado pelas vertentes medial e lateral da tróclea (normal médio de **$138^\circ$**). Valores superiores a $145^\circ$ denunciam uma tróclea rasa (displasia troclear), incapaz de reter a patela.
* **Ângulo de Congruência de Merchant:** Traça-se a bissetriz do sulco e uma linha conectando o vértice do sulco à crista mais baixa da patela. Normalmente a crista patelar fica situada medialmente à bissetriz (valor médio de **$-6^\circ$**). Valores positivos iguais ou superiores a **$+16^\circ$** configuram lateralização e subluxação patelar.

---

## 📷 3. Métodos Radiográficos Axiais: Merchant vs. Settegast vs. Hughston

A radiografia axial de patela possui três técnicas consagradas na literatura (Bontrager), cada qual indicada para um cenário biomecânico específico:

| Parâmetro | Método de Merchant | Método de Settegast | Método de Hughston |
| :--- | :--- | :--- | :--- |
| **Posicionamento do Paciente** | **Decúbito Dorsal** (confortável); pernas fletidas a **$45^\circ$** na borda da mesa ou sobre dispositivo específico. | **Decúbito Ventral** (prono); joelho fletido em ângulo agudo a **$90^\circ    ext{ a }110^\circ$**; paciente traciona o tornozelo com faixa. | **Decúbito Ventral** (prono); joelho fletido a **$50^\circ    ext{ a }60^\circ$**; pé apoiado no tubo ou suporte. |
| **Direção e Angulação do RC** | Angulado em **$30^\circ$ Caudal** (em relação ao plano horizontal da mesa). | Angulado em **$15^\circ    ext{ a }20^\circ$ Cefálico** (tangente ao espaço femoropatelar). | Angulado em **$45^\circ$ Cefálico** (tangente à articulação). |
| **Posição do Chassi / Receptor** | Vertical, perpendicular ao feixe, apoiado nas tíbias cerca de $30    ext{ cm}$ abaixo dos joelhos. | Horizontal na mesa, repousando sob a extremidade distal do fêmur e joelho. | Vertical ou horizontal sobre o joelho anterior. |
| **Vantagem Clínica Principal** | **Padrão-ouro indolor:** Estudo bilateral simultâneo comparativo; relaxamento muscular completo; exame realizável com mínima dor. | Excelente abertura das facetas em pacientes sem dor aguda; visualização de fraturas verticais antigas. | Menor flexão que Settegast, relaxamento intermediário do quadríceps. |
| **Limitação / Risco** | Requer suporte ou apoio para manter os $45^\circ$ estáveis. | ❌ **Contraindicado em trauma agudo e fraturas transversas.** | Desconfortável em pacientes idosos ou obesos em pronação. |

```mermaid
flowchart LR
    Axiais["Projeções Axiais de Patela"]
    
    Axiais --> Merchant["Método de Merchant<br/>• Decúbito Dorsal<br/>• Flexão Suave de 45°<br/>• RC 30° Caudal<br/>• Bilateral e Indolor"]
    Axiais --> Settegast["Método de Settegast<br/>• Decúbito Ventral<br/>• Flexão Aguda > 90°<br/>• RC 15°-20° Cefálico<br/>• Não fazer em trauma agudo!"]
    Axiais --> Hughston["Método de Hughston<br/>• Decúbito Ventral<br/>• Flexão Média de 50°-60°<br/>• RC 45° Cefálico"]
```

---

## ⚖️ 4. Projeções com Carga: Joelhos em Ortostase e Método de Rosenberg

Para além do estudo isolado da patela, a avaliação funcional completa do joelho requer a análise sob estresse gravitacional real:

### 4.1. Joelhos em AP com Carga Bipodal (Ortostase)
* **Objetivo:** Revelar o estreitamento do espaço articular femorotibial e deformidades axiais em **varo** (sobrecarga no compartimento medial — o mais comum no envelhecimento) ou em **valgo** (sobrecarga no compartimento lateral).
* **Execução:** Paciente em pé em ortostase na estativa vertical, distribuindo o peso igualmente em ambos os membros inferiores, pés apontados para a frente. O feixe perpendicular ($0^\circ$) incide no nível do platô tibial. Em decúbito dorsal sem peso, a perda cartilaginosa inicial é mascarada; sob carga corporal, o espaço colapsa!

### 4.2. Método de Rosenberg (PA com Flexão a $45^\circ$ sob Carga)
* **Conceito:** O desgaste cartilaginoso na artrose do joelho afeta primordialmente as zonas posteriores de contato dos côndilos femorais.
* **Técnica:** Paciente em pé de frente para a estativa em PA; joelhos fletidos a **$45^\circ$** sustentando o próprio peso; Raio Central angulado em **$10^\circ$ Caudal**, incidindo na interlinha articular posterior.
* **Sensibilidade:** É até três vezes mais sensível que o AP convencional para flagrar gonartrose em estágio inicial e corpos livres articulares.

---

## 🧮 5. Dosimetria, Fatores Técnicos e Radioproteção

### 5.1. Fatores Elétricos ($kV$ e $mAs$)
A articulação do joelho e a região patelar possuem densidade intermediária a alta:

$$kV = 2e + C$$

* **Axial de Patela no Bucky / Grade Antidifusora:**
  * Espessura patelar e femoral média: $e pprox 12    ext{ a }14    ext{ cm}$.
  * Constante com grade: $C pprox 30$.
  * Tensão: $kV = 2(13) + 30 = 56    ext{ kV}$; na prática digital de alta definição com detector direto (DR/CR), padroniza-se **$60    ext{ a }66    ext{ kV}$** com **$6{,}4    ext{ a }10    ext{ mAs}$**.
  * A utilização de grade antidifusora ($R = 8:1$ ou $10:1$) é altamente recomendada para eliminar o velamento por espalhamento Compton dos tecidos moles periarticulares.

### 5.2. Radioproteção e Segurança Operacional (ANVISA RDC 611)
1. **Proteção Gonadal Plumbífera:** Como as incidências axiais (especialmente Merchant com RC caudal em direção às pernas ou Settegast com RC cefálico em direção à bacia) apresentam proximidade geométrica com o plano pélvico, o uso de **avental de borracha plumbífera sobre a bacia e região genital** é mandatório.
2. **Colimação Restrita:** Fechar rigorosamente os diafragmas luminosos sobre a articulação femoropatelar, minimizando a dose integral recebida pelo paciente.
3. **Ergonomia e Conforto do Paciente:** Priorizar sempre o **Método de Merchant** em pacientes debilitados ou com dor importante, evitando posturas forçadas que levem a quedas da mesa ou agravamento de lesões.

---

## 🎯 Síntese e Próximos Passos

O estudo radiográfico da patela é uma aula de biomecânica diagnóstica: saber quando aplicar o conforto comparativo do Método de Merchant e reconhecer a contraindicação absoluta do Método de Settegast frente ao trauma agudo são condutas que definem o profissional de radiologia diferenciado.

Na próxima publicação, avançaremos para a **Aula 10**, explorando o estudo minucioso de **Antebraço e Cotovelo: Rádio, Ulna, Apófise Coronóide, Cabeça do Rádio e Rotinas Oblíquas**.

---

## 📱 Conteúdo para Compartilhamento no LinkedIn

Abaixo, a publicação pronta para o LinkedIn:

---

**Por que fletir demais o joelho do paciente no raio X pode agravar uma fratura? 🦵⚡**

Imagine o seguinte cenário de pronto-socorro: o paciente bateu o joelho contra o painel do carro ou sofreu uma queda direta e chega com suspeita de fratura de patela. O pedido médico solicita *"Axial de Patela"*.

Você posiciona o paciente em decúbito ventral e pede para ele dobrar o joelho o máximo possível até puxar o pé com uma faixa (o clássico Método de Settegast). Cuidado! Você acabou de cometer um dos erros mais perigosos da traumatologia! ⚠️

Durante nossas aulas na UC2 (Membros Superiores e Inferiores) no Senac, analisamos a anatomia funcional e a responsabilidade clínica do técnico em radiologia:

1️⃣ **A Armadilha do Método de Settegast em Trauma Agudo:**
A patela é um osso sesamoide ancorado pelo tendão do quadríceps na parte superior e pelo ligamento patelar na parte inferior. Se o paciente apresentar uma fratura transversa (frequente em impactos diretos), a hiperflexão do joelho a mais de 90° faz o quadríceps tracionar o fragmento superior para cima, **deslocando e separando os pedaços ósseos** e rompendo retináculos articulares.
* Regra de ouro: Frente a trauma agudo, o exame axial só deve ser feito após a confirmação de integridade no Perfil, ou através de projeções com mínima flexão!

2️⃣ **O Padrão-Ouro Indolor: Método de Merchant:**
O paciente fica confortavelmente em decúbito dorsal (de barriga para cima), com os joelhos fletidos a apenas **45°** na borda da mesa e o feixe angulado a **30° Caudal**.
* Vantagens: Relaxamento muscular completo, exame bilateral simultâneo para comparação anatômica e realização sem sofrimento para o paciente.

3️⃣ **Avaliando a Condromalácia e a Displasia Troclear:**
A projeção axial é a única capaz de medir o **Ângulo do Sulco Troclear** (normal até 145°) e o **Ângulo de Congruência de Merchant**. Trócleas rasas não seguram a patela no lugar, levando a estalos, subluxações laterais e dor crônica ao descer escadas.

4️⃣ **Joelho em Ortostase e Método de Rosenberg:**
A perda cartilaginosa na artrose muitas vezes não aparece com o paciente deitado na mesa. Radiografar o joelho em pé com carga total (especialmente com flexão a 45° no Método de Rosenberg) desmascara o pinçamento articular que passa invisível no repouso.

O técnico em radiologia moderno não é um mero reprodutor de posicionamentos: ele compreende a biomecânica da lesão para garantir a segurança e o diagnóstico perfeito do paciente.

No seu serviço, qual método de axial de patela é a rotina padrão: Merchant ou Settegast? Comente sua rotina aqui embaixo! 👇

#Radiologia #TecnicoEmRadiologia #PosicionamentoRadiologico #Joelho #Patela #AxialDePatela #Merchant #Settegast #Traumatologia #Biomecanica #Senac
