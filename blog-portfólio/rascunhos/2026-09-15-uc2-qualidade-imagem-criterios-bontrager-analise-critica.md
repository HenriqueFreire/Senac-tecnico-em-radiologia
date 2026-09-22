---
layout: post
title: "UC2 — Análise Crítica da Qualidade da Imagem: Critérios de Avaliação do Bontrager e Diretrizes da RDC 611"
date: 2026-09-15 19:00:00 -0300
categories: [Técnico em Radiologia, UC2 - Membros Superiores e Inferiores]
tags: [radiologia, qualidade de imagem, criterios bontrager, rdc 611, anvisa, controle de repeticao, densidade, contraste, resolucao espacial, alara]
description: "Metodologia sistemática de controle de qualidade e auditoria da imagem radiográfica em extremidades: os 4 pilares do Tratado de Bontrager (anatomia demonstrada, alinhamento, fatores de exposição e marcadores/colimação) em conformidade com a RDC 611/2022 da ANVISA."
image:
  path: /assets/img/posts/uc1-avaliacao-pratica-painel-comando.jpg
  alt: "Painel de comando radiográfico e parâmetros de controle de qualidade"
---

A obtenção de uma imagem radiográfica de excelência não termina no acionamento do disparador no painel de comando: ela culmina na **auditoria crítica e analítica** que o técnico em radiologia realiza diante da tela da estação de trabalho antes de enviar o exame para o sistema PACS do hospital.

Liberar um exame com corte anatômico de margens, rotação involuntária da articulação, borramento cinético por movimento ou subexposição com ruído quântico degrada a acurácia diagnóstica do médico radiologista e expõe o serviço de saúde a não conformidades sanitárias perante a **Resolução RDC nº 611/2022 da ANVISA**.

Nas aulas de Análise Crítica da Imagem no Senac, adotamos o método sistemático estruturado em quatro etapas consagrado pelo clássico Tratado de Bontrager.

---

## 🎯 1. Os 4 Pilares de Avaliação Crítica do Bontrager

```mermaid
flowchart TD
    subgraph Pilares_Bontrager["Os 4 Pilares de Auditoria da Imagem (Bontrager)"]
        P1["1. Estruturas Anatômicas Demonstradas<br/>• Todos os ossos e articulações solicitados estão no filme?<br/>• Há corte de margens ou extremos de implantes?"]
        P2["2. Posicionamento e Alinhamento<br/>• Houve rotação indesejada do paciente?<br/>• Os eixos do membro, chassi e tubo estavam paralelos/ortogonais?"]
        P3["3. Fatores de Exposição e Densidade<br/>• Há penetração suficiente para ver trabéculas sem queimar partes moles?<br/>• O Índice de Exposição (EI) está na faixa ideal (sem Dose Creep)?"]
        P4["4. Marcadores Radiográficos e Colimação<br/>• Letra D/E visível na margem correta?<br/>• Colimação visível nos 4 lados reduzindo espalhamento?"]
    end

    P1 --> Aprovacao["DECISÃO TÉCNICA:<br/>Aprovar para o PACS ou Repetir com Correção Justificada"]
    P2 --> Aprovacao
    P3 --> Aprovacao
    P4 --> Aprovacao
```

---

## ⚖️ 2. Programa de Garantia da Qualidade (RDC 611 / ANVISA)

A legislação sanitária brasileira (RDC 611/2022) exige que todo serviço de radiologia mantenha um **Programa de Análise de Rejeição de Imagens**:
1. **Taxa de Rejeição / Repetição Aceitável**: A taxa média de repetição de radiografias em serviços bem gerenciados deve situar-se **abaixo de 5%**. Taxas superiores a 8-10% indicam falhas de treinamento técnico ou calibração de equipamentos.
2. **Registro de Causa Raiz**: Toda radiografia descartada deve ter seu motivo catalogado:
   * Erro de posicionamento (a causa mais frequente em extremidades: ~60% das rejeições).
   * Erro de técnica / dose (subexposição ou superexposição).
   * Artefato de movimento do paciente.
   * Artefato de grade ou corpo estranho radiopaco não retirado.

---

## 📱 Post Pronto para Divulgação no LinkedIn

```text
🔍 O Teste dos 4 Pilares: Você aprovaria a sua própria radiografia antes de enviá-la ao médico radiologista?

Na radiologia analógica ou digital, o disparador não é o ponto final do técnico — é o ponto de partida da sua responsabilidade técnica!

Segundo o método do consagrado Tratado de Bontrager e as normas da RDC 611 da ANVISA, todo exame passa por 4 perguntas inegociáveis:
1️⃣ Todas as estruturas requeridas estão contidas na imagem sem nenhum corte de margem?
2️⃣ O posicionamento está livre de rotações indesejadas (espaços articulares abertos e simétricos)?
3️⃣ Os fatores de exposição revelam trabéculas ósseas com nitidez e partes moles sem ruído digital?
4️⃣ O marcador D/E está correto e a colimação nos 4 lados é evidente?

A radiologia de alto nível não depende da sorte: depende de auditoria sistemática e compromisso ético com a segurança do paciente.

Confira a matriz completa de análise crítica de imagens no 1º comentário! 👇

#Radiologia #TecnicoEmRadiologia #QualidadeDeImagem #CriteriosBontrager #RDC611 #ANVISA #AuditoriaRadiologica #ALARA #Senac
```

---

## 📚 Referências Consolidadas

* BONTRAGER, Kenneth L.; LAMPIGNANO, John P. **Tratado de Posicionamento Radiográfico e Anatomia Associada**. 8. ed. Rio de Janeiro: Elsevier, 2015.
* BRASIL. Agência Nacional de Vigilância Sanitária (ANVISA). **Resolução RDC nº 611/2022**. Requisitos sanitários para serviços de radiologia diagnóstica.
* BUSHONG, Stewart C. **Ciência Radiológica para Tecnólogos: Física, Biologia e Proteção Radiológica**. 10. ed. Rio de Janeiro: Elsevier, 2014.
