---
title: "UC6: Classificação de Pessoas, Limites de Dose, Zoneamento de Áreas e o Uso de EPIs e Dosímetros"
date: 2026-06-27 10:00:00 -0300
categories: [UC6, Protecao Radiologica]
tags: [classificacao-de-pessoas, limites-de-dose, zoneamento-de-areas, area-controlada, epis, dosimetro, cnen-nn-301, rdc-611, senac]
description: "Um guia técnico completo sobre como a CNEN NN 3.01 e a ANVISA RDC 611 classificam indivíduos, delimitam doses anuais, categorizam áreas (controladas, supervisionadas e livres) e exigem o uso de dosímetros e EPIs."
math: true
image:
  path: /assets/img/posts/classificacao-pessoas-areas-epis.jpg
  alt: Esquema demonstrativo de classificação de pessoas, zoneamento de áreas radiológicas e equipamentos de proteção
---

![Classificação de pessoas, limites de dose, zoneamento de áreas e EPIs](/assets/img/posts/classificacao-pessoas-areas-epis.jpg)

Na **UC6** do curso Técnico em Radiologia, aprendemos que a segurança em um serviço de diagnóstico por imagem repousa sobre quatro pilares interligados:
1. Saber **quem** está exposto à radiação (**Classificação de Pessoas**).
2. Saber **quanto** de radiação cada um pode receber legalmente (**Limites de Dose**).
3. Saber **onde** a radiação está presente (**Zoneamento de Áreas**).
4. Saber **como** nos proteger e monitorar a exposição (**EPIs e Dosimetria**).

Tanto a **Norma CNEN NN 3.01** quanto a **RDC ANVISA nº 611/2022** estabelecem critérios rigorosos para essas categorias. Vamos analisar cada um desses pilares em detalhes.

---

## 1. Classificação de Pessoas na Legislação Radiológica

Nem todo indivíduo dentro de um hospital está sujeito às mesmas regras de exposição. A legislação divide os indivíduos em grupos específicos com responsabilidades e proteções distintas:

```mermaid
flowchart LR
    A["Indivíduos no Serviço de Radiologia"] --> B["1. IOE<br/>(Trabalhador Ocupacional)"]
    A --> C["2. Público Geral<br/>(Visitantes e Acompanhantes)"]
    A --> D["3. Paciente<br/>(Exposição Médica)"]
    A --> E["4. Gestante Ocupacional<br/>(Proteção Especial ao Feto)"]
```

### A. Indivíduo Ocupacionalmente Exposto (IOE)
É todo profissional que, em decorrência de sua atividade laboral regular, atua diretamente com equipamentos ou fontes de radiação ionizante (técnicos e tecnólogos em radiologia, médicos radiologistas, enfermeiros de hemodinâmica, físicos médicos, etc.).
* **Exigência**: Treinamento obrigatório em radioproteção, uso individual de dosímetro e controle médico ocupacional específico (PCMSO).

### B. Indivíduo do Público (Público Geral)
Qualquer pessoa da população em geral que não seja classificada como IOE e não esteja sendo submetida a uma exposição médica (ex.: pacientes em sala de espera, acompanhantes em corredores, funcionários administrativos e vizinhança da clínica).

### C. O Paciente (Exposição Médica)
O indivíduo submetido à radiação estritamente para fins de diagnóstico médico ou odontológico.
* ⚠️ **Atenção**: **O paciente NÃO possui limite de dose numérico**. A sua proteção baseia-se na **Justificação** do exame e na **Otimização (ALARA)** para que receba apenas a dose estritamente necessária para a imagem diagnóstica.

### D. Acompanhantes e Cuidadores Eventuais
Pessoas que, de forma voluntária e não ocupacional, auxiliam na contenção ou conforto de pacientes debilitados ou crianças durante o exame.
* **Regra da RDC 611**: É terminantemente proibido que menores de 18 anos e mulheres grávidas atuem como acompanhantes em sala de disparo. O acompanhante autorizado deve obrigatoriamente vestir avental plumbífero e protetor de tireoide.

### E. Gestante Ocupacional (Trabalhadora Grávida)
A trabalhadora IOE que notificar a gravidez à instituição deve ter suas condições de trabalho imediatamente adaptadas para garantir que o feto receba a mesma proteção de um membro do público em geral.

---

## 2. Limites Anuais de Dose: Quanto cada um pode receber?

Os limites de dose estabelecidos pela **CNEN NN 3.01** e adotados pela **ANVISA RDC 611** têm caráter mandatório:

| Categoria do Indivíduo | Corpo Inteiro (Dose Efetiva) | Cristalino (Olhos) | Pele e Extremidades (Mãos/Pés) |
| :--- | :---: | :---: | :---: |
| **IOE (Profissional)** | **$20\text{ mSv/ano}$** *(média em 5 anos consecutivos, não podendo exceder $50\text{ mSv}$ em nenhum ano isolado)* | **$20\text{ mSv/ano}$** | **$500\text{ mSv/ano}$** |
| **Público Geral** | **$1\text{ mSv/ano}$** | **$15\text{ mSv/ano}$** | **$50\text{ mSv/ano}$** |
| **Gestante Trabalhadora** | **$1\text{ mSv}$** na superfície do abdômen durante todo o restante da gestação | — | — |
| **Acompanhante Eventual** | Restrição de dose de **$5\text{ mSv}$** por episódio/procedimento | — | — |
| **Paciente** | **Sem limite pré-fixado** *(rege-se por Justificação e Níveis de Referência - DRD)* | — | — |

> 💡 **Nota Técnica de Prova**: A dose para o IOE é calculada com base na média ponderada em 5 anos ($100\text{ mSv}$ no quinquênio), com teto anual estrito de $50\text{ mSv}$.

---

## 3. Zoneamento de Áreas no Serviço de Radiologia

Para controlar o acesso e evitar exposições indevidas, a clínica ou hospital deve ter suas instalações divididas em três tipos de áreas:

```mermaid
flowchart TD
    subgraph AC["🔴 ÁREA CONTROLADA (Sala de Exames / Comando)"]
        A1["• Acesso restrito a IOEs e paciente em exame<br/>• Sinalização: Trevo Trifólio + Luz Vermelha<br/>• Blindagem em paredes, portas e biombos"]
    end

    subgraph AS["🟡 ÁREA SUPERVISIONADA (Cabines, Corredores Técnicos)"]
        A2["• Trânsito restrito de funcionários e pacientes chamados<br/>• Monitoração periódica de níveis de radiação<br/>• Doses anuais improváveis de superar 3/10 do limite de IOE"]
    end

    subgraph AL["🟢 ÁREA LIVRE (Recepção, Espera, Banheiros)"]
        A3["• Livre circulação de acompanhantes e público<br/>• Níveis de dose equivalentes ao limite do público (< 1 mSv/ano)"]
    end

    AC --- AS
    AS --- AL
```

### 1. Área Controlada (🔴 Faixa Vermelha)
Área sujeita a regras especiais de proteção e segurança para controlar exposições normais e prevenir contaminações.
* **Exemplos**: Sala de raios X, sala de tomografia, gantry, sala de hemodinâmica e cabine de comando.
* **Requisitos obrigatórios**:
  * Acesso restrito apenas a profissionais autorizados e ao paciente no momento do exame.
  * **Símbolo Internacional de Radiação Ionizante (Trevo Trifólio)** fixado nas portas.
  * **Sinalizador luminoso vermelho** acima da porta externa ("Raio-X em Operação"), aceso durante o preparo/disparo.
  * Paredes, pisos e portas com blindagem de chumbo ou argamassa baritada calculada por projeto de radioproteção.

### 2. Área Supervisionada (🟡 Faixa Amarela)
Área na qual as condições de trabalho são mantidas sob contínua vigilância, embora não sejam exigidas todas as medidas de uma área controlada.
* **Exemplos**: Cabines de troca de roupa contíguas às salas de exame, corredores técnicos internos e áreas de preparo de contraste.
* **Critério**: Locais onde é improvável que as doses anuais ultrapassem $3/10$ ($30\%$) dos limites de dose para IOE (ou seja, $\le 6\text{ mSv/ano}$).

### 3. Área Livre / Não Controlada (🟢 Faixa Verde)
Qualquer dependência do estabelecimento onde os níveis de radiação são tão baixos que qualquer pessoa pode circular sem controle radiológico.
* **Exemplos**: Recepção, salas de espera, consultórios médicos externos, banheiros de visitantes e calçadas.
* **Critério**: A dose máxima acumulada nessa área não pode ultrapassar o limite do público geral ($1\text{ mSv/ano}$).

---

## 4. EPIs Plumbíferos e o Uso Correto do Dosímetro

### A. Equipamentos de Proteção Individual (EPIs)
Os EPIs radiológicos são fabricados em borracha plumbífera para atenuar a radiação espalhada (Efeito Compton):

1. **Avental Plumbífero**:
   * Espessura padrão: $0,25\text{ mm}$ a $0,50\text{ mm}$ equivalente de Chumbo ($\text{Pb}$).
   * Atenua mais de $90\%$ a $99\%$ da radiação secundária em exames diagnósticos convencionais.
2. **Protetor de Tireoide**:
   * Espessura mínima: $0,35\text{ mm}$ a $0,50\text{ mm Pb}$. Protege uma das glândulas mais radiossensíveis do corpo humano.
3. **Óculos Plumbíferos (com abas laterais)**:
   * Protegem o cristalino contra a opacificação e formação de catarata radioinduzida ($0,50\text{ mm Pb}$).
4. **Protetores Gonadais e Saias Plumbíferas**:
   * Utilizados para proteger gônadas (ovários e testículos) de pacientes e profissionais quando a estrutura não interfere no campo diagnóstico.

> 🚫 **Regra de Ouro da Conservação**: **NUNCA dobre ou amasse um avental de chumbo!** A dobra quebra a camada interna de chumbo, criando fissuras invisíveis por onde a radiação passa livremente. Os aventais devem ser armazenados sempre esticados em cabides ou suportes próprios.

---

### B. O Dosímetro Individual: Regras de Uso e Cuidados

O dosímetro pessoal (geralmente TLD - Termoluminescente ou OSL - Luminescência Opticamente Estimulada) é o documento legal que registra a dose ocupacional recebida pelo profissional.

```mermaid
flowchart TD
    D["Regras Práticas do Dosímetro Individual"]
    D --> D1["📍 Onde usar: Tórax, na altura do bolso do jaleco"]
    D --> D2["🛡️ Com Avental de Chumbo: SEMPRE POR BAIXO do avental"]
    D --> D3["🔒 Dosímetro Adicional: No punho/dedo ou sobre o avental (Hemodinâmica)"]
    D --> D4["🏷️ Fora do Turno: Guardar no suporte junto com o Dosímetro Padrão (Controle)"]
```

#### Diretrizes Mandatórias do Dosímetro:
* **Uso estritamente pessoal e intransferível**: É crime ético e regulatório emprestar o dosímetro para outro colega ou usá-lo em outra instituição.
* **Posição correta com avental plumbífero**: O dosímetro de tórax deve ser colocado **POR BAIXO do avental de chumbo** para medir a dose efetiva recebida pelos órgãos vitais do profissional.
* **Procedimentos intervencionistas (Hemodinâmica)**: Exigem um **segundo dosímetro**, colocado **sobre o avental de chumbo** no colarinho (para estimar a dose no cristalino e tireoide) e dosímetro de pulso/anel.
* **Armazenamento**: Ao terminar o plantão, o dosímetro deve ser deixado na canaleta de dosimetria junto ao **dosímetro padrão/controle (background)** em local livre de radiação e longe de fontes de calor excessivo.

---

## 💡 Conclusão

Conhecer a **classificação de pessoas**, respeitar os **limites de dose**, manter a disciplina no **zoneamento das áreas** e exigir o uso rigoroso de **EPIs e dosímetros** é o que transforma o serviço de radiologia em um ambiente 100% seguro para a equipe e para os pacientes.

Para o Técnico em Radiologia, a proteção radiológica não é uma teoria em livro: **é a nossa conduta prática em cada minuto do plantão**.
