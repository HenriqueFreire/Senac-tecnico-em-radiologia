#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador do Baralho Anki Atômico de POSICIONAMENTO:
Avaliação Prática de Tórax & Arcos Costais (UC3 - Senac)
Data da Avaliação: 01/12/2026

Princípio da Informação Mínima:
Perguntas curtas, diretas, objetivas e fáceis de revisar rapidamente.
"""

import os
import shutil
import genanki

MEDIA_DIR = "/tmp/anki_media_posicionamentos_atomicos"
os.makedirs(MEDIA_DIR, exist_ok=True)

media_sources = {
    "lousa_convocacao_01_12_26.jpg": "/home/henrique/Modelos/0-Tecnico-em-Radiologia/UC3/Torax/Avaliacao/IMG-20261124-WA0002.jpg",
    "esquema_lousa_desenhos.jpg": "/home/henrique/Modelos/0-Tecnico-em-Radiologia/UC3/Torax/Avaliacao/esquema_lousa_desenhos_avaliacao.jpg",
    "protocolo_arcos_costais.jpg": "/home/henrique/Modelos/0-Tecnico-em-Radiologia/UC3/Torax/Avaliacao/protocolo_arcos_costais_cleide.jpg",
    "protocolo_obliquas_costais.jpg": "/home/henrique/Modelos/0-Tecnico-em-Radiologia/UC3/Torax/Avaliacao/protocolo_obliquas_costais_cleide.jpg",
    "torax-pa.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/torax-pa.jpg",
    "torax-perfil.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/torax-perfil.jpg",
    "arcos-costais-ap.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/arcos-costais-ap.jpg",
    "arcos-costais-obliqua.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/arcos-costais-obliqua.jpg",
}

packaged_media = []
for dest_name, src_path in media_sources.items():
    if os.path.exists(src_path):
        target = os.path.join(MEDIA_DIR, dest_name)
        shutil.copy2(src_path, target)
        packaged_media.append(target)

model_id = 1607394001
deck_id = 2059383001

card_css = """
.card {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  background-color: #0b1120;
  color: #f8fafc;
  padding: 16px;
  line-height: 1.5;
}
.card-box {
  max-width: 620px;
  margin: 0 auto;
  background: #1e293b;
  border-radius: 14px;
  padding: 22px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.5);
  border: 1px solid #334155;
}
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}
.badge {
  background: linear-gradient(135deg, #0284c7, #0369a1);
  color: #ffffff;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  padding: 4px 10px;
  border-radius: 9999px;
}
.deck-tag {
  color: #38bdf8;
  font-size: 12px;
  font-weight: 700;
}
.title {
  color: #38bdf8;
  font-size: 18px;
  font-weight: 700;
  margin-bottom: 10px;
  line-height: 1.3;
}
.question {
  color: #f1f5f9;
  font-size: 16.5px;
  font-weight: 600;
  margin-bottom: 8px;
}
.divider {
  border: 0;
  height: 1px;
  background: #334155;
  margin: 16px 0;
}
.answer {
  color: #e2e8f0;
  font-size: 15.5px;
  line-height: 1.6;
}
.answer strong {
  color: #38bdf8;
}
.answer ul, .answer ol {
  padding-left: 20px;
  margin: 8px 0;
}
.answer li {
  margin-bottom: 6px;
}
.tip-box {
  background: rgba(14, 165, 233, 0.12);
  border-left: 4px solid #0284c7;
  padding: 10px 12px;
  border-radius: 6px;
  margin-top: 12px;
}
.tip-title {
  color: #38bdf8;
  font-weight: 700;
  font-size: 12.5px;
  margin-bottom: 3px;
}
.tip-content {
  color: #cbd5e1;
  font-size: 13px;
}
.voice-box {
  background: rgba(16, 185, 129, 0.12);
  border-left: 4px solid #10b981;
  padding: 10px 12px;
  border-radius: 6px;
  margin-top: 12px;
}
.voice-title {
  color: #34d399;
  font-weight: 700;
  font-size: 12.5px;
  margin-bottom: 3px;
}
.voice-content {
  color: #a7f3d0;
  font-size: 13.5px;
  font-style: italic;
  font-weight: 500;
}
.image-box {
  margin-top: 16px;
  text-align: center;
}
.image-box img {
  max-width: 100%;
  max-height: 320px;
  border-radius: 8px;
  border: 1px solid #475569;
  box-shadow: 0 4px 12px rgba(0,0,0,0.3);
}
"""

model = genanki.Model(
    model_id,
    'Senac Radiologia - Posicionamento Atômico',
    fields=[
        {'name': 'Titulo'},
        {'name': 'Pergunta'},
        {'name': 'Resposta'},
        {'name': 'Dica_Pratica'},
        {'name': 'Comando_Voz'},
        {'name': 'Imagem'},
        {'name': 'Categoria'},
    ],
    templates=[
        {
            'name': 'Card de Pergunta Curta',
            'qfmt': '''
<div class="card-box">
  <div class="header">
    <span class="badge">{{Categoria}}</span>
    <span class="deck-tag">Prova 01/12/2026</span>
  </div>
  <div class="title">{{Titulo}}</div>
  <div class="question">{{Pergunta}}</div>
</div>
''',
            'afmt': '''
<div class="card-box">
  <div class="header">
    <span class="badge">{{Categoria}}</span>
    <span class="deck-tag">Prova 01/12/2026</span>
  </div>
  <div class="title">{{Titulo}}</div>
  <div class="question">{{Pergunta}}</div>
  
  <hr class="divider">
  
  <div class="answer">{{Resposta}}</div>
  
  {{#Dica_Pratica}}
  <div class="tip-box">
    <div class="tip-title">💡 Dica Prática de Sala:</div>
    <div class="tip-content">{{Dica_Pratica}}</div>
  </div>
  {{/Dica_Pratica}}
  
  {{#Comando_Voz}}
  <div class="voice-box">
    <div class="voice-title">🎙️ Comando Verbal:</div>
    <div class="voice-content">{{Comando_Voz}}</div>
  </div>
  {{/Comando_Voz}}
  
  {{#Imagem}}
  <div class="image-box">
    {{Imagem}}
  </div>
  {{/Imagem}}
</div>
''',
        },
    ],
    css=card_css
)

deck = genanki.Deck(deck_id, 'Senac Radiologia :: UC3 - Posicionamentos Convocados (Perguntas Curtas)')

cards_data = [
    # --- QUADRO OFICIAL ---
    {
        "titulo": "Quadro de Convocação Oficial",
        "pergunta": "Quais são as incidências de posicionamento convocadas para a avaliação de 01/12/2026?",
        "resposta": """<ol>
<li><strong>TÓRAX P.A + Perfil</strong></li>
<li><strong>Arcos Costais AP</strong></li>
<li><strong>Arcos Costais OAD ou OAE</strong> (Oblíquas Anteriores)</li>
<li><strong>Arcos Costais OPD ou OPE</strong> (Oblíquas Posteriores)</li>
</ol>""",
        "dica_pratica": "Visão Radiográfica e Feedback serão em 26/01/2027. Amanhã é 100% prática de posicionamento e rotina na sala!",
        "comando_voz": "",
        "imagem": '<img src="lousa_convocacao_01_12_26.jpg">',
        "categoria": "Convocação",
        "tags": ["Quadro", "Geral"]
    },

    # --- TÓRAX PA (PERGUNTAS CURTAS) ---
    {
        "titulo": "Tórax PA — Distância Foco-Receptor (DFF)",
        "pergunta": "Qual é a DFF utilizada no Tórax PA e qual a justificativa física para esse valor?",
        "resposta": """<p><strong>1,80 m (180 cm).</strong></p>
<p><strong>Justificativa:</strong> Reduzir a magnificação (ampliação) da silhueta cardíaca e diminuir o borramento geométrico (penumbra).</p>""",
        "dica_pratica": "Em 1,00 m o coração pareceria falso-aumentado (falsa cardiomegalia).",
        "comando_voz": "",
        "imagem": '<img src="torax-pa.jpg">',
        "categoria": "Tórax PA",
        "tags": ["Torax_PA", "DFF"]
    },
    {
        "titulo": "Tórax PA — Receptor de Imagem (Orientação na Estativa)",
        "pergunta": "Qual é a orientação e o tamanho do receptor de imagem no Tórax PA?",
        "resposta": """<p><strong>35×43 cm na TRANSVERSAL</strong> na estativa vertical.</p>""",
        "dica_pratica": "Protocolo prático da aula: no Tórax PA o chassi 35×43 cm é posicionado na transversal na estativa para acomodar a largura total dos campos pulmonares e evitar o corte dos seios costofrênicos laterais. Borda superior regulada cerca de 3 a 4 cm acima dos ombros.",
        "comando_voz": "",
        "imagem": '<img src="torax-pa.jpg">',
        "categoria": "Tórax PA",
        "tags": ["Torax_PA", "Chassi"]
    },
    {
        "titulo": "Tórax PA — Raio Central (RC)",
        "pergunta": "Onde deve incidir o Raio Central no Tórax PA e qual o ponto de referência anatômico para localizá-lo?",
        "resposta": """<p><strong>Perpendicular, incidindo ao nível de T7</strong> no Plano Sagital Médio.</p>
<p><strong>Referências:</strong></p>
<ul>
<li>18 a 20 cm abaixo da vértebra proeminente <strong>C7</strong> (no homem) / cerca de 18 cm (na mulher).</li>
<li>Ou no nível do <strong>ângulo inferior da escápula</strong>.</li>
</ul>""",
        "dica_pratica": "Protocolo Senac: feixe transversal em C7 para ajustar a borda superior do chassi, e depois desce o tubo para centralizar no meio do chassi (T7).",
        "comando_voz": "",
        "imagem": '<img src="torax-pa.jpg">',
        "categoria": "Tórax PA",
        "tags": ["Torax_PA", "RC"]
    },
    {
        "titulo": "Tórax PA — Posicionamento de Mãos e Ombros",
        "pergunta": "Como devem ser posicionadas as mãos, cotovelos e ombros do paciente no Tórax PA?",
        "resposta": """<ul>
<li><strong>Dorso das mãos</strong> apoiado sobre os quadris/cristas ilíacas com as palmas voltadas para fora.</li>
<li><strong>Cotovelos e ombros rodados para a frente</strong> e para baixo, encostados no Bucky vertical.</li>
</ul>""",
        "dica_pratica": "Essa postura faz o paciente abrir o peito contra a estativa e relaxar a musculatura escapular.",
        "comando_voz": "“Coloque o dorso das mãos na cintura e jogue os ombros para frente encostando na placa.”",
        "imagem": '<img src="torax-pa.jpg">',
        "categoria": "Tórax PA",
        "tags": ["Torax_PA", "Posicionamento"]
    },
    {
        "titulo": "Tórax PA — Por que Rodar os Ombros para Frente?",
        "pergunta": "Qual o objetivo técnico de rodar os cotovelos e ombros para a frente no Tórax PA?",
        "resposta": """<p><strong>Deslocar as escápulas lateralmente para FORA dos campos pulmonares.</strong></p>
<p>Se as escápulas não forem tracionadas para fora, suas bordas mediais se sobreporão aos ápices e terços médios dos pulmões, gerando falsas imagens patológicas.</p>""",
        "dica_pratica": "Critério de aprovação da radiografia: escápulas projetadas fora do parênquima pulmonar útil.",
        "comando_voz": "",
        "imagem": '<img src="torax-pa.jpg">',
        "categoria": "Tórax PA",
        "tags": ["Torax_PA", "Criterio"]
    },
    {
        "titulo": "Tórax PA — Comando de Apneia e Disparo",
        "pergunta": "Qual o comando verbal de voz para o paciente no Tórax PA e em qual momento ocorre o disparo?",
        "resposta": """<p>🎙️ <strong>Comando:</strong> <em>“Puxe o ar bem fundo... solte todo o ar... puxe o ar fundo novamente e SEGURE! Não respira e não se mexa!”</em></p>
<p>👉 <strong>Disparo:</strong> Realizado em apneia na <strong>2ª inspiração profunda máxima</strong>.</p>""",
        "dica_pratica": "A 2ª inspiração atinge a capacidade pulmonar total, rebaixando o diafragma até o 10º arco costal posterior.",
        "comando_voz": "“2ª inspiração profunda completa!”",
        "imagem": '<img src="torax-pa.jpg">',
        "categoria": "Tórax PA",
        "tags": ["Torax_PA", "Apneia"]
    },
    {
        "titulo": "Tórax PA — Posição da Cabeça e dos Pés",
        "pergunta": "Como devem estar a cabeça e os pés do paciente durante o Tórax PA?",
        "resposta": """<ul>
<li><strong>Queixo:</strong> Elevado e apoiado sobre o topo da estativa (para não sobrepor aos ápices pulmonares).</li>
<li><strong>Pés:</strong> Ligeiramente afastados, distribuindo o peso igualmente entre as duas pernas (evita oscilação do tronco).</li>
</ul>""",
        "dica_pratica": "Peça para o paciente olhar para cima ou manter o queixo descansando no topo do chassi.",
        "comando_voz": "",
        "imagem": '<img src="torax-pa.jpg">',
        "categoria": "Tórax PA",
        "tags": ["Torax_PA", "Posicionamento"]
    },

    # --- TÓRAX PERFIL ESQUERDO (PERGUNTAS CURTAS) ---
    {
        "titulo": "Tórax Perfil — Por que Perfil Esquerdo?",
        "pergunta": "Por que de rotina realiza-se o Perfil Esquerdo de Tórax e não o Perfil Direito?",
        "resposta": """<p>Porque cerca de <strong>dois terços do coração situam-se à esquerda</strong> do plano sagital médio.</p>
<p>O perfil esquerdo aproxima o coração do receptor (menor DOR), <strong>minimizando a magnificação cardíaca</strong> e proporcionando contornos cardiovasculares mais nítidos.</p>""",
        "dica_pratica": "Só se faz perfil direito se houver suspeita de lesão exclusiva no hemitórax direito ou pedido médico específico.",
        "comando_voz": "",
        "imagem": '<img src="torax-perfil.jpg">',
        "categoria": "Tórax Perfil",
        "tags": ["Torax_Perfil", "Justificativa"]
    },
    {
        "titulo": "Tórax Perfil — DFF e Receptor",
        "pergunta": "Quais são a DFF e o tamanho/orientação do receptor de imagem no Tórax Perfil?",
        "resposta": """<ul>
<li><strong>DFF:</strong> 1,80 m (180 cm).</li>
<li><strong>Receptor:</strong> 35×43 cm na longitudinal, na estativa vertical.</li>
<li><strong>Topo do Receptor:</strong> 3 a 4 cm acima dos ombros.</li>
</ul>""",
        "dica_pratica": "A mesma DFF e mesmo tamanho de chassi do Tórax PA facilitam a rotina na sala.",
        "comando_voz": "",
        "imagem": '<img src="torax-perfil.jpg">',
        "categoria": "Tórax Perfil",
        "tags": ["Torax_Perfil", "DFF"]
    },
    {
        "titulo": "Tórax Perfil — Raio Central (RC)",
        "pergunta": "Onde deve incidir o Raio Central no Tórax Perfil Esquerdo?",
        "resposta": """<p><strong>Perpendicular ao RI</strong>, incidindo no <strong>Plano Coronal Médio</strong> (linha axilar média) ao nível de <strong>T7</strong>.</p>""",
        "dica_pratica": "O feixe transversal fica na mesma altura de T7 usado no PA.",
        "comando_voz": "",
        "imagem": '<img src="torax-perfil.jpg">',
        "categoria": "Tórax Perfil",
        "tags": ["Torax_Perfil", "RC"]
    },
    {
        "titulo": "Tórax Perfil — Posição dos Braços do Paciente",
        "pergunta": "Como devem ser posicionados os braços do paciente no Tórax Perfil Esquerdo?",
        "resposta": """<p><strong>Braços elevados acima da cabeça</strong>, com o paciente segurando os cotovelos opostos (ou segurando o suporte próprio da estativa).</p>
<p><strong>Objetivo:</strong> Impedir que os tecidos moles dos braços se sobreponham aos ápices e campos pulmonares superiores.</p>""",
        "dica_pratica": "Se o paciente tiver limitação de mobilidade nos ombros, forneça um suporte alto para apoiar as mãos.",
        "comando_voz": "“Erga bem os braços acima da cabeça e segure nos cotovelos.”",
        "imagem": '<img src="torax-perfil.jpg">',
        "categoria": "Tórax Perfil",
        "tags": ["Torax_Perfil", "Posicionamento"]
    },
    {
        "titulo": "Tórax Perfil — Critério de Não-Rotação",
        "pergunta": "Qual o critério técnico para confirmar que o Tórax Perfil está em perfil estrito (sem rotação)?",
        "resposta": """<p><strong>Sobreposição dos arcos costais posteriores</strong> de ambos os lados.</p>
<p>Aceita-se no máximo <strong>1 a 1,5 cm de divergência</strong> (separação) entre as costelas posteriores direitas e esquerdas devido à divergência natural do feixe de raios X.</p>""",
        "dica_pratica": "Separação maior que 1,5–2 cm indica rotação do paciente e erro de posicionamento.",
        "comando_voz": "",
        "imagem": '<img src="torax-perfil.jpg">',
        "categoria": "Tórax Perfil",
        "tags": ["Torax_Perfil", "Criterio"]
    },

    # --- ARCOS COSTAIS AP (PERGUNTAS CURTAS) ---
    {
        "titulo": "Arcos Costais AP — DFF e Receptor",
        "pergunta": "Quais são a DFF e o tamanho/orientação do receptor para Arcos Costais AP?",
        "resposta": """<ul>
<li><strong>DFF:</strong> 1,00 m (100 cm).</li>
<li><strong>Receptor de Imagem:</strong> 35×43 cm na longitudinal, na estativa vertical.</li>
</ul>""",
        "dica_pratica": "Lembre-se: Tórax usa 1,80 m; Arcos Costais usa 1,00 m!",
        "comando_voz": "",
        "imagem": '<img src="protocolo_arcos_costais.jpg">',
        "categoria": "Arcos Costais AP",
        "tags": ["Arcos_Costais_AP", "DFF"]
    },
    {
        "titulo": "Arcos Costais AP — Posição do Paciente e dos Braços",
        "pergunta": "Como posicionar o paciente e a mão do lado examinado no Arcos Costais AP?",
        "resposta": """<ul>
<li><strong>Paciente:</strong> Em pé (ortostase), de costas para a estativa vertical.</li>
<li><strong>Mão do lado examinado/afetado:</strong> <strong>Colocada na cabeça</strong> (ou braço abduzido).</li>
<li><strong>Mão oposta:</strong> Apoiada ao lado do corpo ou no quadril.</li>
</ul>""",
        "dica_pratica": "Colocar a mão na cabeça traciona a escápula e abre a caixa torácica do lado que dói.",
        "comando_voz": "“Mão do lado da dor apoiada atrás da cabeça.”",
        "imagem": '<img src="protocolo_arcos_costais.jpg">',
        "categoria": "Arcos Costais AP",
        "tags": ["Arcos_Costais_AP", "Posicionamento"]
    },
    {
        "titulo": "Arcos Costais AP — Raio Central (RC)",
        "pergunta": "Onde incide o Raio Central no Arcos Costais AP (Unilateral)?",
        "resposta": """<p><strong>Perpendicular</strong>, incidindo a meio caminho <strong>entre o Plano Sagital Médio (PMS) e a margem lateral</strong> da caixa torácica afetada (ou na linha média da clavícula afetada), ao nível de <strong>T7</strong>.</p>""",
        "dica_pratica": "Profª Cleide: Primeiro centraliza o raio no meio do chassi; depois traz o hemitórax do paciente para o centro do feixe.",
        "comando_voz": "",
        "imagem": '<img src="esquema_lousa_desenhos.jpg">',
        "categoria": "Arcos Costais AP",
        "tags": ["Arcos_Costais_AP", "RC"]
    },
    {
        "titulo": "Arcos Costais AP — Costelas Superiores vs Inferiores",
        "pergunta": "Como difere a respiração em Arcos Costais Superiores (1ª à 9ª) vs Inferiores (8ª à 12ª)?",
        "resposta": """<ul>
<li><strong>Superiores (Acima do Diafragma):</strong> <strong>2ª Inspiração profunda</strong> (o diafragma desce e expõe as costelas superiores).</li>
<li><strong>Inferiores (Abaixo do Diafragma):</strong> <strong>Expiração total forçada</strong> (o diafragma sobe, deixando as costelas inferiores livres sobre a densidade homogênea abdominal).</li>
</ul>""",
        "dica_pratica": "Costelas inferiores são preferencialmente feitas em decúbito dorsal na mesa.",
        "comando_voz": "Superiores: “Puxe o ar e segure!” | Inferiores: “Solte TODO o ar e segure vazio!”",
        "imagem": '<img src="protocolo_arcos_costais.jpg">',
        "categoria": "Arcos Costais AP",
        "tags": ["Arcos_Costais_AP", "Apneia"]
    },

    # --- OBLÍQUAS POSTERIORES (OPD / OPE) (PERGUNTAS CURTAS) ---
    {
        "titulo": "Oblíquas Posteriores — Regra de Ouro (Profª Cleide)",
        "pergunta": "Qual a Regra de Ouro para Oblíquas Posteriores (OPD/OPE a 45°) de arcos costais?",
        "resposta": """<p><strong>Suspeita de lesão POSTERIOR ou AXILAR:</strong></p>
<p>👉 <strong>O LADO AFETADO FICA ENCOSTADO NO RECEPTOR DE IMAGEM!</strong></p>""",
        "dica_pratica": "Posterior = Perto do receptor (encostado). Rotação de 45°.",
        "comando_voz": "",
        "imagem": '<img src="protocolo_obliquas_costais.jpg">',
        "categoria": "Oblíquas Posteriores",
        "tags": ["Obliquas_Posteriores", "Regra_Ouro"]
    },
    {
        "titulo": "Oblíquas Posteriores — Posição dos Membros (OPE)",
        "pergunta": "Na Oblíqua Posterior Esquerda (OPE a 45°), onde vão as mãos do paciente?",
        "resposta": """<ul>
<li><strong>Mão esquerda (lado afetado/encostado):</strong> <strong>Na cabeça</strong>.</li>
<li><strong>Mão direita (lado oposto):</strong> <strong>No quadril / cintura</strong>.</li>
</ul>""",
        "dica_pratica": "Foto do protocolo: mão do lado encostado na cabeça, mão oposta na cintura.",
        "comando_voz": "",
        "imagem": '<img src="protocolo_obliquas_costais.jpg">',
        "categoria": "Oblíquas Posteriores",
        "tags": ["Obliquas_Posteriores", "Posicionamento"]
    },
    {
        "titulo": "Oblíquas Posteriores — Alinhamento do Feixe (Profª Cleide)",
        "pergunta": "Onde deve incidir o feixe LONGITUDINAL do colimador na Oblíqua Posterior de arcos costais?",
        "resposta": """<p>O feixe longitudinal vai alinhado <strong>no ESTERNO</strong> (ou na borda lateral do esterno voltada para o lado afetado).</p>
<p><strong>Efeito prático:</strong> Centraliza a curvatura axilar do hemitórax examinado exatamente no meio do filme.</p>""",
        "dica_pratica": "Anotação literal da Profª Cleide: 'O raio longitudinal vai no esterno'.",
        "comando_voz": "",
        "imagem": '<img src="protocolo_obliquas_costais.jpg">',
        "categoria": "Oblíquas Posteriores",
        "tags": ["Obliquas_Posteriores", "Feixe"]
    },
    {
        "titulo": "Oblíquas Posteriores — Grau de Obliquidade e DFF",
        "pergunta": "Qual o grau de rotação do tronco e a DFF nas Oblíquas Posteriores de costelas?",
        "resposta": """<ul>
<li><strong>Rotação do Tronco:</strong> <strong>45°</strong> em relação à estativa vertical.</li>
<li><strong>DFF:</strong> <strong>1,00 m (100 cm)</strong>.</li>
<li><strong>Receptor:</strong> 35×43 cm na longitudinal.</li>
</ul>""",
        "dica_pratica": "Com 45° de rotação, a curvatura axilar das costelas fica paralela ao receptor, evitando encurtamento geométrico.",
        "comando_voz": "",
        "imagem": '<img src="protocolo_obliquas_costais.jpg">',
        "categoria": "Oblíquas Posteriores",
        "tags": ["Obliquas_Posteriores", "Parametros"]
    },

    # --- OBLÍQUAS ANTERIORES (OAD / OAE) (PERGUNTAS CURTAS) ---
    {
        "titulo": "Oblíquas Anteriores — Regra de Ouro (Profª Cleide)",
        "pergunta": "Qual a Regra de Ouro para Oblíquas Anteriores (OAD/OAE a 45°) de arcos costais?",
        "resposta": """<p><strong>Suspeita de lesão ANTERIOR ou AXILAR:</strong></p>
<p>👉 <strong>O LADO AFETADO FICA AFASTADO DO RECEPTOR DE IMAGEM!</strong></p>""",
        "dica_pratica": "Anterior = Afastado do receptor (longe do filme).",
        "comando_voz": "",
        "imagem": '<img src="esquema_lousa_desenhos.jpg">',
        "categoria": "Oblíquas Anteriores",
        "tags": ["Obliquas_Anteriores", "Regra_Ouro"]
    },
    {
        "titulo": "Oblíquas Anteriores — Escolha de OAD vs OAE",
        "pergunta": "Se o paciente tem dor nas costelas ANTERIORES DIREITAS, qual oblíqua anterior você realiza?",
        "resposta": """<p><strong>Oblíqua Anterior Esquerda (OAE a 45°).</strong></p>
<p><strong>Por quê?</strong> Porque na OAE o lado esquerdo encosta na estativa e o <strong>lado direito (afetado) fica afastado</strong>, abrindo e alongando os arcos anteriores direitos.</p>""",
        "dica_pratica": "Se a dor é anterior direita, roda para a esquerda (OAE). Se a dor é anterior esquerda, roda para a direita (OAD).",
        "comando_voz": "",
        "imagem": '<img src="esquema_lousa_desenhos.jpg">',
        "categoria": "Oblíquas Anteriores",
        "tags": ["Obliquas_Anteriores", "Escolha"]
    },
    {
        "titulo": "Oblíquas Anteriores — Raio Central e DFF",
        "pergunta": "Onde incide o Raio Central e qual a DFF nas Oblíquas Anteriores de costelas?",
        "resposta": """<ul>
<li><strong>Raio Central (RC):</strong> Perpendicular, incidindo entre o <strong>Plano Sagital Médio (PMS) e a margem lateral</strong> do lado que ficou afastado/afetado, na altura de T7.</li>
<li><strong>DFF:</strong> 1,00 m (100 cm).</li>
<li><strong>Chassi:</strong> 35×43 cm longitudinal.</li>
</ul>""",
        "dica_pratica": "Mesma DFF e tamanho de receptor das oblíquas posteriores.",
        "comando_voz": "",
        "imagem": '<img src="esquema_lousa_desenhos.jpg">',
        "categoria": "Oblíquas Anteriores",
        "tags": ["Obliquas_Anteriores", "RC"]
    },

    # --- ALINHAMENTO DA ESTATIVA E TÉCNICA DE SALA ---
    {
        "titulo": "Alinhamento da Estativa — O 1º Passo (Referência C7)",
        "pergunta": "Qual é o 1º passo ensinado pela Profª Cleide para regular a altura da estativa vertical?",
        "resposta": """<p>Acender o colimador e alinhar a linha horizontal (feixe transversal) <strong>exatamente sobre o processo espinhoso da vértebra C7</strong>.</p>
<p><strong>Objetivo:</strong> Regular a borda superior do receptor cerca de <strong>3 a 4 cm acima dos ombros</strong>, garantindo que os ápices pulmonares nunca sejam cortados.</p>""",
        "dica_pratica": "Faça isso antes de mexer no tubo para o centro!",
        "comando_voz": "",
        "imagem": '<img src="protocolo_arcos_costais.jpg">',
        "categoria": "Alinhamento de Sala",
        "tags": ["Estativa", "Alinhamento"]
    },
    {
        "titulo": "Alinhamento da Estativa — O 2º Passo (Descida a T7)",
        "pergunta": "Qual é o 2º passo no alinhamento da estativa vertical após referenciar em C7?",
        "resposta": """<p><strong>Descer o tubo de raios X</strong> até que a linha transversal do colimador fique perfeitamente alinhada <strong>no centro do receptor de imagem (T7)</strong>.</p>""",
        "dica_pratica": "Assim a borda superior já fica travada na altura certa e o raio central fica perpendicular ao centro do detector.",
        "comando_voz": "",
        "imagem": '<img src="protocolo_arcos_costais.jpg">',
        "categoria": "Alinhamento de Sala",
        "tags": ["Estativa", "Alinhamento"]
    },
    {
        "titulo": "Conduta para Paciente Longilíneo (Tórax Alongado)",
        "pergunta": "O que fazer quando o paciente tiver tórax muito alongado e não couber no chassi 35×43 cm?",
        "resposta": """<p>Realizar uma <strong>segunda incidência complementar</strong>:</p>
<ol>
<li>A primeira incidência inclui os ápices normalmente (topo 3–4 cm acima de C7).</li>
<li>A segunda exposição é feita ajustando a <strong>borda inferior do chassi na altura da Crista Ilíaca</strong>.</li>
</ol>""",
        "dica_pratica": "Protocolo da aula: 'partindo da borda inferior do RI ajustado à Crista Ilíaca'. Garante que os seios costofrênicos e costelas inferiores apareçam com folga.",
        "comando_voz": "",
        "imagem": '<img src="protocolo_arcos_costais.jpg">',
        "categoria": "Alinhamento de Sala",
        "tags": ["Estativa", "Torax_Alongado"]
    },
    {
        "titulo": "Comando Verbal de Apneia — Arcos Costais",
        "pergunta": "Qual a frase exata de comando de voz para Arcos Costais na avaliação prática?",
        "resposta": """<p>🎙️ <em>“Puxe o ar... solte... puxe novamente... solte TODO o ar e SEGURE com o pulmão sem ar!”</em></p>
<p>👉 <strong>Disparo:</strong> Feito em apneia com <strong>pulmão totalmente vazio (expiração forçada)</strong>.</p>""",
        "dica_pratica": "Anotação literal da foto: 'respira, expira, respira novamente e expira novamente e segura (pulmão sem ar)'.",
        "comando_voz": "“Solte todo o ar e segura!”",
        "imagem": '<img src="protocolo_arcos_costais.jpg">',
        "categoria": "Comandos de Voz",
        "tags": ["Apneia", "Comando_Voz"]
    },

    # --- CENÁRIOS RÁPIDOS DE SIMULAÇÃO ---
    {
        "titulo": "Simulação de Prova 1 — Dor Posterior Direita",
        "pergunta": "O paciente refere trauma nos arcos costais posteriores direitos. Qual oblíqua realizar e qual lado encosta?",
        "resposta": """<p><strong>Oblíqua Posterior Direita (OPD a 45°).</strong></p>
<ul>
<li><strong>Lado que encosta:</strong> Hemitórax direito (lado afetado encostado no chassi).</li>
<li><strong>Mão direita:</strong> Na cabeça.</li>
<li><strong>Mão esquerda:</strong> No quadril.</li>
<li><strong>Feixe longitudinal:</strong> No esterno.</li>
</ul>""",
        "dica_pratica": "Dor posterior = oblíqua posterior do mesmo lado, lado afetado encostado.",
        "comando_voz": "",
        "imagem": '<img src="protocolo_obliquas_costais.jpg">',
        "categoria": "Simulação Rápida",
        "tags": ["Simulacao", "OPD"]
    },
    {
        "titulo": "Simulação de Prova 2 — Dor Anterior Esquerda",
        "pergunta": "O paciente refere dor nos arcos costais anteriores esquerdos. Se a professora pedir uma oblíqua anterior, qual você faz?",
        "resposta": """<p><strong>Oblíqua Anterior Direita (OAD a 45°).</strong></p>
<ul>
<li><strong>Lado que encosta:</strong> Hemitórax anterior direito.</li>
<li><strong>Lado afetado (esquerdo):</strong> Fica AFASTADO do chassi (aberto e alongado).</li>
</ul>""",
        "dica_pratica": "Oblíqua anterior: afasta o lado afetado!",
        "comando_voz": "",
        "imagem": '<img src="esquema_lousa_desenhos.jpg">',
        "categoria": "Simulação Rápida",
        "tags": ["Simulacao", "OAD"]
    },
    {
        "titulo": "Simulação de Prova 3 — Diferença de Braço (Tórax vs Costelas)",
        "pergunta": "Qual a diferença de posicionamento dos braços no Tórax PA vs Arcos Costais AP?",
        "resposta": """<ul>
<li><strong>Tórax PA:</strong> As <strong>duas mãos vão nos quadris</strong> com os cotovelos e ombros rodados para frente.</li>
<li><strong>Arcos Costais AP:</strong> A <strong>mão do lado afetado vai na cabeça</strong> (ou braço elevado) e a mão contralateral repousa no quadril.</li>
</ul>""",
        "dica_pratica": "Não confunda na hora da prova: no tórax as duas mãos na cintura; nas costelas a mão da dor vai na cabeça!",
        "comando_voz": "",
        "imagem": '<img src="protocolo_arcos_costais.jpg">',
        "categoria": "Simulação Rápida",
        "tags": ["Simulacao", "Diferenca"]
    },
    {
        "titulo": "Simulação de Prova 4 — T7 no Homem vs Mulher",
        "pergunta": "Qual a distância média em centímetros de C7 até T7 em homens vs mulheres no Tórax PA?",
        "resposta": """<ul>
<li><strong>Homens:</strong> Cerca de <strong>18 a 20 cm</strong> abaixo de C7.</li>
<li><strong>Mulheres:</strong> Cerca de <strong>18 cm</strong> abaixo de C7.</li>
</ul>
<p><em>Também corresponde à altura do ângulo inferior da escápula.</em></p>""",
        "dica_pratica": "Use a palma da mão aberta (do polegar ao dedo mínimo mede em média 18 a 20 cm) como guia prático de plantão.",
        "comando_voz": "",
        "imagem": '<img src="torax-pa.jpg">',
        "categoria": "Simulação Rápida",
        "tags": ["Simulacao", "T7"]
    }
]

print(f"Total de cards atômicos a criar: {len(cards_data)}")

for item in cards_data:
    note = genanki.Note(
        model=model,
        fields=[
            item["titulo"],
            item["pergunta"],
            item["resposta"],
            item.get("dica_pratica", ""),
            item.get("comando_voz", ""),
            item.get("imagem", ""),
            item.get("categoria", "Posicionamento"),
        ],
        tags=item.get("tags", ["Posicionamento", "Prova_Pratica"])
    )
    deck.add_note(note)

package = genanki.Package(deck)
package.media_files = packaged_media

OUTPUT_DIR = "/home/henrique/Modelos/0-Tecnico-em-Radiologia/UC3/Torax/Avaliacao"
apkg_path = os.path.join(OUTPUT_DIR, "Baralho_Posicionamentos_Avaliacao_01-12-2026.apkg")
package.write_to_file(apkg_path)
print(f"✅ Baralho Anki Atômico gerado em: {apkg_path}")

desktop_path = "/home/henrique/Área de trabalho/Baralho_Posicionamentos_Avaliacao_01-12-2026.apkg"
if os.path.exists("/home/henrique/Área de trabalho"):
    shutil.copy2(apkg_path, desktop_path)
    print(f"✅ Cópia para Área de Trabalho atualizada em: {desktop_path}")

tsv_path = os.path.join(OUTPUT_DIR, "Baralho_Posicionamentos_Avaliacao_01-12-2026_Import.tsv")
with open(tsv_path, "w", encoding="utf-8") as f:
    f.write("#separator:Tab\n")
    f.write("#html:true\n")
    f.write("#tags column:8\n")
    f.write("#columns:Titulo\tPergunta\tResposta\tDica_Pratica\tComando_Voz\tImagem\tCategoria\tTags\n")
    for item in cards_data:
        t = item["titulo"].replace("\t", " ").replace("\n", "<br>")
        q = item["pergunta"].replace("\t", " ").replace("\n", "<br>")
        a = item["resposta"].replace("\t", " ").replace("\n", "")
        tip = item.get("dica_pratica", "").replace("\t", " ").replace("\n", "<br>")
        v = item.get("comando_voz", "").replace("\t", " ").replace("\n", "<br>")
        img = item.get("imagem", "").replace("\t", " ")
        c = item.get("categoria", "Posicionamento")
        tags = " ".join(item.get("tags", ["Posicionamento"]))
        f.write(f"{t}\t{q}\t{a}\t{tip}\t{v}\t{img}\t{c}\t{tags}\n")

print(f"✅ TSV atômico atualizado em: {tsv_path}")
