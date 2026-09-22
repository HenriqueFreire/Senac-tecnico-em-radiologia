---
title: "UC1: Avaliação Prática Final — Rotina Operacional Completa na Sala de Raios X, Mesa Bucky e Estativa Vertical"
date: 2026-06-18 08:30:00 -0300
categories: [UC1 - Preparo de Equipamentos e Acessórios, Aulas Práticas e Laboratório]
tags: [avaliacao pratica, sala de raios x, mesa bucky, estativa vertical, rotina operacional, colimacao, console de comando, senac campinas, crtr]
description: "A consolidação prática da UC1: simulação em tempo real de um plantão radiológico, manipulação de mesa Bucky e estativa vertical, cálculo de dose, posicionamento de identificadores e critérios de desempenho para o CRTR."
image:
  path: /assets/img/posts/uc1-avaliacao-pratica-mesa-bucky.jpg
  alt: Avaliação prática de operação de mesa de exames e alinhamento de tubo de raios X no laboratório
---

A conclusão da primeira grande etapa da formação técnica em radiologia médica não se dá em uma prova de múltipla escolha no papel, mas no ambiente dinâmico, rigoroso e desafiador da **sala de exames radiológicos**. 

No dia **18 de junho de 2026**, encerramos as 108 horas de formação da **UC 1** (*Preparar equipamentos e acessórios para a realização de exames radiológicos convencionais*) no Senac Campinas com a **Avaliação Prática Formativa e Somativa Individual**. O objetivo foi testar em tempo real a autonomia, a velocidade de raciocínio técnico, a segurança biológica e o domínio eletromecânico dos equipamentos.

![Operação de mesa de exames e alinhamento do tubo no laboratório](/assets/img/posts/uc1-avaliacao-pratica-mesa-bucky.jpg)
*Alinhamento preciso do cabeçote de raios X com o Bucky de mesa durante a avaliação prática de laboratório.*

---

## 🧭 1. O Fluxo Operacional Completo do Técnico em Radiologia

Durante a prova prática, cada estudante foi avaliado na execução fluida e metódica de uma rotina completa de atendimento, desde a checagem da ordem de serviço até o pós-disparo:

```mermaid
flowchart TD
    A["1. Recepção da Ordem de Serviço<br/>• Checagem do pedido médico<br/>• Análise da hipótese clínica e região"] --> B["2. Preparo Inicial do Ambiente<br/>• Desinfecção prévia da mesa/chassi<br/>• Seleção do chassi e identificador D/E"]
    B --> C["3. Acolhimento e Tríplice Checagem<br/>• 2 Identificadores (Nome + Data Nasc.)<br/>• Anamnese dirigida + Triagem de gestação"]
    C --> D["4. Posicionamento e Geometria<br/>• Ajuste de DFOFI (100 ou 180 cm)<br/>• Alinhamento do RC com chassi/Bucky<br/>• Colimação luminosa restrita"]
    D --> E["5. Programação no Console<br/>• Medição com espessômetro<br/>• Cálculo de kV, mA, tempo e mAs<br/>• Foco fino vs Foco grosso"]
    E --> F["6. Comando de Voz e Disparo<br/>• Orientações de apneia<br/>• Disparo na cabine blindada"]
    F --> G["7. Conclusão e Biossegurança<br/>• Auxílio na saída do paciente<br/>• Higienização terminal e guarda dos EPIs"]
```

---

## ⚙️ 2. Domínio Mecânico e Espacial: Mesa Bucky vs. Estativa Vertical

A destreza na manipulação das travas eletromagnéticas e no alinhamento óptico-mecânico é um dos critérios eliminatórios mais rigorosos na rotina radiológica:

![Alinhamento da estativa vertical e ajuste de altura](/assets/img/posts/uc1-avaliacao-pratica-estativa-vertical.jpg)
*Ajuste de altura e centralização de grade na estativa vertical (Bucky mural) para exames em ortostase.*

### A. A Mesa de Exames (Bucky Horizontal):
* **Tampo Flutuante**: Acionamento suave do pedal mecânico/eletromagnético para liberar os movimentos longitudinal e transversal da mesa, posicionando o paciente sob a cruz luminosa do colimador sem exigir esforço físico desnecessário da pessoa acamada.
* **Gaveta da Bandeja Bucky**: Inserção do chassi, ajuste das presilhas autocentralizadoras e travamento do conjunto sob a grade antidifusora móvel.
* **Trava de Alinhamento Central**: O tubo de raios X deve estar rigidamente alinhado com a linha de centro da mesa para evitar o temido **corte de grade (*grid cutoff*)**, que degrada a densidade lateral do exame.

### B. A Estativa Vertical (Bucky Mural):
* **Contra-peso e Trava Vertical**: Deslocamento vertical suave para adequação à altura do paciente em pé (ortostase) ou sentado (sedestação).
* **Padronização para Tórax**: Ajuste rigoroso da Distância Foco-Receptor para **$1,80\text{ metro}$ ($180\text{ cm}$)**, centralizando o feixe central no nível da 7ª vértebra torácica (T7 — linha inferior das escápulas).

---

## 🎛️ 3. Programação do Console de Comando e Cálculos em Tempo Real

No console de disparo blindado, o técnico precisa converter a espessura física do paciente em grandezas elétricas ideais em questão de segundos:

![Programação no console de comando de raios X](/assets/img/posts/uc1-avaliacao-pratica-painel-comando.jpg)
*Seleção coordenada de kilovoltagem ($kV$), corrente ($mA$) e tempo de disparo ($s$) no painel de comando.*

```mermaid
flowchart LR
    subgraph CalculoDeBancada ["Raciocínio Matemático do Técnico"]
        E["Espessura (e) em cm"] --> KV["kV = 2e + C"]
        KV --> MAS["mAs = kV × CMR"]
        MAS --> MA_T["mAs = mA × t"]
    end
```

### Critérios Práticos Exigidos na Bancada:
1. **Uso Preciso do Espessômetro**: Medição no trajeto exato do raio central, sem folgas e sem compressão tecidual excessiva.
2. **Seleção de Foco do Tubo**:
   * **Foco Fino ($0,6\text{ mm}$ / baixo $mA$)**: Para extremidades (mão, punho, antebraço, pé), priorizando a máxima nitidez e resolução espacial geométrica.
   * **Foco Grosso ($1,2\text{ mm}$ / alto $mA$)**: Para estruturas densas e volumosas (tórax, abdômen, pelve, coluna), permitindo tempos de exposição ultracurtos para congelar movimentos involuntários (cardíacos e peristálticos).
3. **Seleção de $mAs$ e Tempo**: Minimização do tempo de exposição ($t$) associado ao aumento correspondente do $mA$ para garantir que o produto $mAs = mA \times s$ mantenha a densidade óptica perfeita com menor risco de borramento cinético.

---

## 🛡️ 4. Segurança Radiológica, EPIs e Gestão do Espaço

A disciplina de biossegurança e proteção radiológica foi avaliada continuamente durante a simulação:

* **Higienização das Mãos (ANVISA)**: Execução antes de tocar o paciente e imediatamente após a conclusão do exame.
* **Uso e Guarda dos EPIs Plumbíferos**: 
  * Vestir corretamente o avental de chumbo e o protetor de tireoide quando necessária a permanência na sala.
  * **Regra Fundamental**: Aventais de chumbo **nunca devem ser dobrados ou jogados sobre a mesa**; devem ser acomodados imediatamente em cabides apropriados para evitar trincas internas na blindagem.
* **Marcadores de Lateralidade (Identificadores de Chumbo)**: Fixação do identificador (**D** ou **E**) no lado anatômico real do paciente, na borda da área de colimação, sem sobrepor tecidos de interesse.

---

## 📊 5. Checklist de Avaliação e Competências Consolidadas

| Domínio de Competência | Indicadores de Desempenho Avaliados | Status de Validação |
| :--- | :--- | :---: |
| **1. Biossegurança e Assepsia** | Higienização das mãos, desinfecção de chassis e uso correto dos EPIs. | ✅ Consolidado |
| **2. Segurança do Paciente** | Aplicação dos 2 identificadores, triagem de gestação e anamnese dirigida. | ✅ Consolidado |
| **3. Manuseio Eletromecânico** | Destravamento, alinhamento óptico, centralização de feixe e ajuste da Bucky. | ✅ Consolidado |
| **4. Cálculos Operacionais** | Medição com espessômetro, fórmula de $kV$ e definição de $mA$ e tempo. | ✅ Consolidado |
| **5. Identificação Médico-Legal** | Posicionamento correto do identificador plumbífero de lateralidade. | ✅ Consolidado |
| **6. Princípio ALARA** | Colimação estrita, otimização de dose e foco correto para evitar repetições. | ✅ Consolidado |

---

## 🎓 Conclusão da UC 1 e Próximos Desafios na UC 2

A conclusão da **UC 1** consolida a base estrutural que todo profissional das técnicas radiológicas precisa dominar: o equipamento deixa de ser uma caixa preta de botões e passa a ser uma extensão precisa do conhecimento físico, anatômico e ético do operador.

Com o preparo seguro do ambiente e o domínio dos acessórios plenamente validados, a jornada avança para a **Unidade Curricular 2 (UC 2)** — uma imersão profunda de 204 horas em **Anatomia Radiológica, Osteologia e Posicionamento Radiográfico de Membros Superiores (MMSS) e Membros Inferiores (MMII)**!
