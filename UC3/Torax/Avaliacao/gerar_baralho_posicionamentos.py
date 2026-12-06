#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador do Baralho Anki Exclusivo de POSICIONAMENTO:
Avaliação Prática de Tórax & Arcos Costais (UC3 - Senac)
Data da Avaliação: 01/12/2026

Incidências Convocadas no Quadro:
* TÓRAX P.A + Perfil
* Arcos Costais AP ou PA
* Arcos Costais OAD ou OAE
* Arcos Costais OPD ou OPE
"""

import os
import shutil
import genanki

MEDIA_DIR = "/tmp/anki_media_posicionamentos"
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
    "arcos-costais-OPD.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/arcos-costais-OPD.jpg",
    "arcos-costais-OAD.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/arcos-costais-OAD.jpg",
}

packaged_media = []
for dest_name, src_path in media_sources.items():
    if os.path.exists(src_path):
        target = os.path.join(MEDIA_DIR, dest_name)
        shutil.copy2(src_path, target)
        packaged_media.append(target)

model_id = 1607393001
deck_id = 2059382001

card_css = """
.card {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  background-color: #0b1120;
  color: #f8fafc;
  padding: 16px;
  line-height: 1.5;
}
.card-box {
  max-width: 680px;
  margin: 0 auto;
  background: #1e293b;
  border-radius: 14px;
  padding: 24px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.5);
  border: 1px solid #334155;
}
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 14px;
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
  font-size: 20px;
  font-weight: 700;
  margin-bottom: 12px;
  line-height: 1.3;
}
.question {
  color: #f1f5f9;
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 8px;
}
.divider {
  border: 0;
  height: 1px;
  background: #334155;
  margin: 18px 0;
}
.answer {
  color: #e2e8f0;
  font-size: 15px;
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
  padding: 12px 14px;
  border-radius: 6px;
  margin-top: 14px;
}
.tip-title {
  color: #38bdf8;
  font-weight: 700;
  font-size: 13px;
  margin-bottom: 4px;
}
.tip-content {
  color: #cbd5e1;
  font-size: 13.5px;
}
.voice-box {
  background: rgba(16, 185, 129, 0.12);
  border-left: 4px solid #10b981;
  padding: 12px 14px;
  border-radius: 6px;
  margin-top: 14px;
}
.voice-title {
  color: #34d399;
  font-weight: 700;
  font-size: 13px;
  margin-bottom: 4px;
}
.voice-content {
  color: #a7f3d0;
  font-size: 14px;
  font-style: italic;
  font-weight: 500;
}
.image-box {
  margin-top: 18px;
  text-align: center;
}
.image-box img {
  max-width: 100%;
  max-height: 380px;
  border-radius: 8px;
  border: 1px solid #475569;
  box-shadow: 0 4px 12px rgba(0,0,0,0.3);
}
"""

model = genanki.Model(
    model_id,
    'Senac Radiologia - Modelo Posicionamento Prático',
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
            'name': 'Card de Posicionamento',
            'qfmt': '''
<div class="card-box">
  <div class="header">
    <span class="badge">{{Categoria}}</span>
    <span class="deck-tag">Prova Prática • 01/12/2026</span>
  </div>
  <div class="title">{{Titulo}}</div>
  <div class="question">{{Pergunta}}</div>
</div>
''',
            'afmt': '''
<div class="card-box">
  <div class="header">
    <span class="badge">{{Categoria}}</span>
    <span class="deck-tag">Prova Prática • 01/12/2026</span>
  </div>
  <div class="title">{{Titulo}}</div>
  <div class="question">{{Pergunta}}</div>
  
  <hr class="divider">
  
  <div class="answer">{{Resposta}}</div>
  
  {{#Dica_Pratica}}
  <div class="tip-box">
    <div class="tip-title">💡 Procedimento Prático em Sala (Profª Cleide):</div>
    <div class="tip-content">{{Dica_Pratica}}</div>
  </div>
  {{/Dica_Pratica}}
  
  {{#Comando_Voz}}
  <div class="voice-box">
    <div class="voice-title">🎙️ Comando Verbal de Apneia:</div>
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

deck = genanki.Deck(deck_id, 'Senac Radiologia :: UC3 - Posicionamentos Convocados (01/12/2026)')

cards_data = [
    # Card 0: Quadro de Convocação
    {
        "titulo": "Quadro Oficial — Incidências Convocadas para 01/12/2026",
        "pergunta": "Quais são exatamente as incidências convocadas no quadro branco para a prova prática de posicionamento de 01/12/2026?",
        "resposta": """<p>Conforme registrado no quadro da sala pelas professoras:</p>
<ol>
<li><strong>TÓRAX P.A + Perfil</strong></li>
<li><strong>Arcos Costais AP ou P.A</strong></li>
<li><strong>Arcos Costais OAD ou OAE</strong> (Oblíquas Anteriores)</li>
<li><strong>Arcos Costais OPD ou OPE</strong> (Oblíquas Posteriores)</li>
</ol>
<p><em>Nota: A parte de Visão Radiográfica e Feedback será avaliada em 26/01/2027. A prova de amanhã (01/12) foca 100% no posicionamento, alinhamento de feixes, comando do paciente e apneia!</em></p>""",
        "dica_pratica": "Domine o alinhamento da estativa: raio transversal em C7 para regular o topo 3-4 cm acima do ombro, depois descer o transversal para o meio do RI (T7).",
        "comando_voz": "",
        "imagem": '<img src="lousa_convocacao_01_12_26.jpg">',
        "categoria": "Convocação Oficial",
        "tags": ["Posicionamento", "Convocacao", "Quadro"]
    },

    # 1. Tórax PA
    {
        "titulo": "1. Tórax PA — Posicionamento & Roteiro Técnico",
        "pergunta": "Como posicionar o paciente, quais a DFF, tamanho do RI, Raio Central e orientação das escápulas para o Tórax PA?",
        "resposta": """<ul>
<li><strong>DFF:</strong> 1,80 m (obrigatória para minimizar a magnificação da silhueta cardíaca).</li>
<li><strong>Receptor de Imagem (RI):</strong> 35×43 cm longitudinal (ou transversal se tórax muito largo/hiperestênico). Borda superior regulada de <strong>3 a 4 cm acima dos ombros</strong>.</li>
<li><strong>Raio Central (RC):</strong> Perpendicular ao RI, incidindo na linha média ao nível de <strong>T7</strong> (18 a 20 cm abaixo de C7 no homem / 18 cm na mulher, ou no ângulo inferior da escápula).</li>
<li><strong>Posicionamento do Paciente:</strong>
  <ul>
    <li>Em ortostase, tórax anterior bem encostado no centro da estativa vertical.</li>
    <li>Pés ligeiramente afastados para distribuir o peso e dar estabilidade.</li>
    <li>Dorso das mãos colocado na cintura/quadris com as palmas voltadas para fora.</li>
    <li><strong>Cotovelos e ombros rodados para frente e para baixo</strong> firmemente contra o bucky (afasta as escápulas dos campos pulmonares).</li>
    <li>Queixo erguido e apoiado sobre a estativa.</li>
  </ul>
</li>
</ul>""",
        "dica_pratica": "Protocolo Senac: Ligue o colimador e alinhe a linha horizontal transversal em C7 para ajustar a borda superior do chassi. Depois desça o tubo até centralizar o feixe horizontal no meio do chassi (T7).",
        "comando_voz": "“Puxe o ar bem fundo... solte todo o ar... puxe o ar fundo novamente e SEGURE! Não respira e não se mexa!” (Disparo na 2ª inspiração profunda).",
        "imagem": '<img src="torax-pa.jpg">',
        "categoria": "Tórax",
        "tags": ["Posicionamento", "Torax_PA"]
    },

    # 2. Tórax Perfil
    {
        "titulo": "2. Tórax Perfil Esquerdo — Posicionamento & Roteiro Técnico",
        "pergunta": "Como posicionar o paciente, qual a DFF, Raio Central e por que sempre realizar preferencialmente o Perfil Esquerdo?",
        "resposta": """<ul>
<li><strong>DFF:</strong> 1,80 m.</li>
<li><strong>Receptor de Imagem (RI):</strong> 35×43 cm longitudinal, topo 3 a 4 cm acima dos ombros.</li>
<li><strong>Raio Central (RC):</strong> Perpendicular ao RI, incidindo no <strong>Plano Coronal Médio</strong> (linha axilar média) ao nível de <strong>T7</strong>.</li>
<li><strong>Posicionamento do Paciente:</strong>
  <ul>
    <li>Em perfil estrito com o <strong>hemitórax esquerdo firmemente encostado na estativa</strong>.</li>
    <li>Braços elevados acima da cabeça, com as mãos segurando os cotovelos opostos (ou segurando o suporte da estativa) para que os braços não se sobreponham aos ápices pulmonares.</li>
    <li>Plano coronal estritamente perpendicular ao receptor (sem rotação anterior ou posterior).</li>
    <li>Queixo erguido para a frente.</li>
  </ul>
</li>
<li><strong>Por que Perfil Esquerdo?</strong> Porque posiciona o coração mais próximo do receptor de imagem, diminuindo a magnificação cardíaca e fornecendo o contorno mais nítido do mediastino.</li>
</ul>""",
        "dica_pratica": "Garantir ausência de rotação: os planos dos ombros e dos quadris devem formar 90° exatos com a estativa vertical.",
        "comando_voz": "“Puxe o ar fundo... solte... puxe novamente e SEGURE! Não mexa!”",
        "imagem": '<img src="torax-perfil.jpg">',
        "categoria": "Tórax",
        "tags": ["Posicionamento", "Torax_Perfil"]
    },

    # 3. Arcos Costais AP
    {
        "titulo": "3. Arcos Costais AP Unilateral — Posicionamento (Profª Cleide)",
        "pergunta": "Descreva o posicionamento do paciente, DFF, chassi, alinhamento do Raio Central e membros para Arcos Costais AP:",
        "resposta": """<ul>
<li><strong>DFF:</strong> 1,00 m (100 cm).</li>
<li><strong>Receptor de Imagem:</strong> 35×43 cm na longitudinal na estativa vertical.</li>
<li><strong>Alinhamento da Borda Superior:</strong> Localizar a vértebra <strong>C7</strong> com o raio transversal e ajustar a borda superior do chassi cerca de 3 a 4 cm acima dos ombros.</li>
<li><strong>Posição do Paciente:</strong>
  <ul>
    <li>Paciente em pé, de costas para a estativa (decúbito dorsal se costelas inferiores).</li>
    <li><strong>Mão do lado examinado na cabeça</strong> (ou braço abduzido/elevado) para tracionar as escápulas e abrir a caixa torácica.</li>
    <li>Mão contralateral apoiada ao lado do corpo ou no quadril.</li>
  </ul>
</li>
<li><strong>Alinhamento do Raio Central (RC):</strong>
  <ul>
    <li>Perpendicular, incidindo a meio caminho <strong>entre o Plano Sagital Médio (PMS) e a margem lateral</strong> da caixa torácica afetada (ou no meio da clavícula afetada).</li>
    <li>Ajustar o feixe transversal no meio do RI (T7).</li>
  </ul>
</li>
</ul>""",
        "dica_pratica": "Procedimento da aula prática da Profª Cleide: Primeiro centraliza-se o raio no meio do chassi; depois ajusta-se o paciente colocando o hemitórax de interesse centrado no feixe.",
        "comando_voz": "Costelas Gerais/Superiores: 2ª inspiração profunda (“Puxe o ar fundo e segure!”). Costelas Inferiores: expiração total (“Solte todo o ar e segure vazio!”).",
        "imagem": '<img src="protocolo_arcos_costais.jpg">',
        "categoria": "Arcos Costais",
        "tags": ["Posicionamento", "Arcos_Costais_AP"]
    },

    # 4. Arcos Costais PA
    {
        "titulo": "4. Arcos Costais PA — Posicionamento & Indicação",
        "pergunta": "Como posicionar o paciente para Arcos Costais PA e quando esta incidência é indicada?",
        "resposta": """<ul>
<li><strong>Indicação:</strong> Quando a queixa de trauma ou dor do paciente localiza-se na porção <strong>anterior</strong> dos arcos costais (reduz a distância objeto-receptor dos arcos anteriores).</li>
<li><strong>DFF:</strong> 1,00 m (100 cm).</li>
<li><strong>Receptor de Imagem:</strong> 35×43 cm longitudinal na estativa. Borda superior cerca de 3 a 4 cm acima dos ombros.</li>
<li><strong>Posicionamento do Paciente:</strong>
  <ul>
    <li>Paciente de frente para a estativa vertical (tórax anterior encostado).</li>
    <li>Mão do lado de interesse apoiada na cabeça ou ombros rodados para frente para tirar as escápulas da frente dos arcos costais.</li>
  </ul>
</li>
<li><strong>Raio Central (RC):</strong>
  <ul>
    <li>Perpendicular, centralizado a meio caminho <strong>entre o Plano Sagital Médio (PMS) e a margem lateral/Plano Médio Coronal (PMC)</strong> do hemitórax afetado ao nível de T7.</li>
  </ul>
</li>
</ul>""",
        "dica_pratica": "No esquema da lousa da prova: para PA de arcos costais, o RC é posicionado exatamente entre o PMS e o PMC do lado examinado.",
        "comando_voz": "“Puxe o ar bem fundo e SEGURE!” (ou expiração forçada se costelas inferiores anteriores 8ª a 10ª).",
        "imagem": '<img src="esquema_lousa_desenhos.jpg">',
        "categoria": "Arcos Costais",
        "tags": ["Posicionamento", "Arcos_Costais_PA"]
    },

    # 5. Arcos Costais Oblíquas Posteriores (OPD / OPE)
    {
        "titulo": "5. Arcos Costais Oblíquas Posteriores (OPD ou OPE) — Regra de Ouro",
        "pergunta": "Como realizar a Oblíqua Posterior (OPD/OPE a 45°), qual a posição dos membros, alinhamento do feixe e a Regra de Ouro?",
        "resposta": """<ul>
<li><strong>Regra Fundamental (Profª Cleide & Bontrager):</strong>
  <br>Suspeita de lesão <strong>POSTERIOR ou AXILAR</strong> → <strong>Oblíqua Posterior (OPD ou OPE)</strong>.
  <br><strong>O LADO AFETADO FICA ENCOSTADO NO RECEPTOR DE IMAGEM!</strong>
</li>
<li><strong>Posicionamento do Paciente:</strong>
  <ul>
    <li>Paciente parte de AP e roda o tronco em <strong>45° em direção ao lado de interesse</strong>.</li>
    <li><em>Exemplo (OPE - lado esquerdo de interesse):</em> hemitórax esquerdo encostado na estativa em 45°.</li>
    <li><strong>Membros:</strong> A mão do lado encostado (afetado) vai <strong>na cabeça</strong>; a mão oposta vai <strong>no quadril</strong>.</li>
  </ul>
</li>
<li><strong>Alinhamento do Feixe (Chave da Profª Cleide):</strong>
  <ul>
    <li>O raio transversal vai no meio do RI (T7).</li>
    <li>O <strong>raio longitudinal é alinhado no ESTERNO</strong> (ou na lateral do esterno), centralizando perfeitamente a curvatura axilar do lado examinado no receptor.</li>
  </ul>
</li>
<li><strong>DFF:</strong> 1,00 m (100 cm). <strong>Chassi:</strong> 35×43 cm longitudinal.</li>
</ul>""",
        "dica_pratica": "Consulte a foto da lousa e do protocolo prático: na OPE, o lado afetado esquerdo encosta, a mão esquerda vai na cabeça, a direita no quadril e o feixe longitudinal bate no esterno.",
        "comando_voz": "“Respira, solta, respira novamente, solta TODO o ar e SEGURE!”",
        "imagem": '<img src="protocolo_obliquas_costais.jpg">',
        "categoria": "Arcos Costais",
        "tags": ["Posicionamento", "Arcos_Costais_OP"]
    },

    # 6. Arcos Costais Oblíquas Anteriores (OAD / OAE)
    {
        "titulo": "6. Arcos Costais Oblíquas Anteriores (OAD ou OAE) — Regra de Ouro",
        "pergunta": "Como realizar a Oblíqua Anterior (OAD/OAE a 45°), qual o lado afetado em relação ao receptor e alinhamento do feixe?",
        "resposta": """<ul>
<li><strong>Regra Fundamental (Profª Cleide & Bontrager):</strong>
  <br>Suspeita de lesão <strong>ANTERIOR ou AXILAR</strong> → <strong>Oblíqua Anterior (OAD ou OAE)</strong>.
  <br><strong>O LADO AFETADO FICA AFASTADO DO RECEPTOR DE IMAGEM!</strong>
</li>
<li><strong>Posicionamento do Paciente:</strong>
  <ul>
    <li>Paciente parte de PA e roda o tronco em <strong>45° afastando o lado de interesse</strong> da estativa.</li>
    <li><em>Exemplo:</em> Dor nas costelas anteriores direitas → realiza-se <strong>OAE a 45°</strong> (o hemitórax esquerdo encosta e o direito afetado fica afastado, projetando e alongando os arcos anteriores direitos).</li>
    <li><em>Exemplo:</em> Dor anterior esquerda → realiza-se <strong>OAD a 45°</strong> (hemitórax anterior direito encosta e o esquerdo afetado fica afastado e aberto).</li>
    <li><strong>Membros:</strong> Braço do lado que encosta repousa para baixo; braço do lado elevado apoia-se acima na estativa/cabeça.</li>
  </ul>
</li>
<li><strong>Alinhamento do Feixe (RC):</strong>
  <ul>
    <li>Perpendicular ao RI, incidindo entre o <strong>Plano Sagital Médio (PMS) e a margem lateral/PMC</strong> do lado que ficou afastado/de interesse.</li>
  </ul>
</li>
<li><strong>DFF:</strong> 1,00 m (100 cm). <strong>Chassi:</strong> 35×43 cm longitudinal.</li>
</ul>""",
        "dica_pratica": "Dica mnemônica infalível da prova: Oblíqua POSTERIOR = lado afetado no filme (afetado colado). Oblíqua ANTERIOR = lado afetado LONGE do filme (afetado afastado).",
        "comando_voz": "“Respira, solta, respira novamente, solta todo o ar e SEGURE!”",
        "imagem": '<img src="esquema_lousa_desenhos.jpg">',
        "categoria": "Arcos Costais",
        "tags": ["Posicionamento", "Arcos_Costais_OA"]
    },

    # 7. Procedimento de Alinhamento da Estativa
    {
        "titulo": "7. Alinhamento da Estativa Vertical — Método dos 3 Passos (Senac)",
        "pergunta": "Descreva exatamente o método dos 3 passos ensinado pela Profª Cleide para alinhamento na estativa vertical:",
        "resposta": """<ol>
<li><strong>1º Passo — Linha Horizontal na C7:</strong>
  Acender a luz do colimador e alinhar a linha horizontal (feixe transversal) exatamente sobre o processo espinhoso da vértebra proeminente <strong>C7</strong> do paciente.
  <br><em>Resultado:</em> O topo superior do chassi fica perfeitamente posicionado de <strong>3 a 4 cm acima dos ombros</strong>, garantindo que os ápices pulmonares nunca sejam cortados.
</li>
<li><strong>2º Passo — Descer o Feixe ao Meio do RI (T7):</strong>
  Sem alterar a altura do chassi já ajustado, descer o tubo de raios X até que a linha transversal do colimador coincida com o <strong>centro do chassi / receptor</strong> (que corresponderá ao nível de <strong>T7</strong>).
</li>
<li><strong>3º Passo — Alinhamento Longitudinal:</strong>
  Trazer o paciente ou o colimador para que a linha vertical coincida com o <strong>Plano Sagital Médio (no PA/AP de tórax)</strong> ou <strong>no Esterno (nas oblíquas posteriores de costelas)</strong> ou <strong>entre o PMS e a margem axilar (no unilateral de costelas)</strong>.
</li>
</ol>""",
        "dica_pratica": "Esse procedimento padronizado garante nota máxima em manuseio do equipamento na avaliação prática da Profª Cleide.",
        "comando_voz": "“Mantenha-se relaxado enquanto ajusto a luz da estativa nas suas costas.”",
        "imagem": '<img src="protocolo_arcos_costais.jpg">',
        "categoria": "Procedimento de Sala",
        "tags": ["Procedimento", "Estativa", "Alinhamento"]
    },

    # 8. Tórax Alongado
    {
        "titulo": "8. Conduta Prática para Tórax Alongado (Paciente Longilíneo)",
        "pergunta": "Qual a conduta técnica exigida pelo Senac quando o paciente for longilíneo (tórax alongado) e a caixa torácica não couber no chassi 35×43 cm?",
        "resposta": """<ul>
<li><strong>Problema:</strong> Em pacientes muito altos e magros (longilíneos), ao incluir os ápices com margem superior de 3–4 cm, os seios costofrênicos e costelas inferiores podem ser cortados na borda inferior do receptor.</li>
<li><strong>Conduta Obrigatória (Profª Cleide):</strong>
  <br>Deve-se realizar uma <strong>segunda incidência complementar</strong>:
  <ol>
    <li>A primeira incidência inclui os ápices normalmente com o topo 3–4 cm acima de C7.</li>
    <li>A segunda exposição é feita ajustando a <strong>borda inferior do receptor de imagem na altura da Crista Ilíaca</strong>.</li>
  </ol>
</li>
<li><strong>Resultado:</strong> Inclui com folga toda a base pulmonar, seios costofrênicos e as costelas inferiores 8ª à 12ª que ficaram faltando.</li>
</ul>""",
        "dica_pratica": "Protocolo escrito da foto: 'Se o paciente tiver o tórax alongado precisaremos fazer uma segunda exposição partindo da borda inferior do RI ajustado à Crista Ilíaca.'",
        "comando_voz": "",
        "imagem": '<img src="protocolo_arcos_costais.jpg">',
        "categoria": "Procedimento de Sala",
        "tags": ["Procedimento", "Torax_Alongado"]
    },

    # 9. Comandos de Apneia da Prova Prática
    {
        "titulo": "9. Comandos Verbais de Apneia — Guia Rápido da Prova",
        "pergunta": "Quais os comandos de voz que o aluno deve vocalizar para o avaliador no exame de Tórax vs Arcos Costais?",
        "resposta": """<ul>
<li><strong>Para Tórax (PA e Perfil):</strong>
  <br>🎙️ <em>“Puxe o ar bem fundo... solte... puxe o ar fundo novamente e SEGURE! Não respira e não se mexa!”</em>
  <br>👉 <strong>Disparo:</strong> Na 2ª inspiração profunda máxima (diafragma desce ao máximo).
</li>
<li><strong>Para Arcos Costais (Rotina Geral e Costelas Inferiores):</strong>
  <br>🎙️ <em>“Puxe o ar... solte... puxe novamente... solte TODO o ar e SEGURE com o pulmão totalmente vazio!”</em>
  <br>👉 <strong>Disparo:</strong> Em expiração total forçada (diafragma sobe, deixando as costelas inferiores livres sobre a densidade homogênea do abdome).
</li>
</ul>""",
        "dica_pratica": "Postura do aluno: fale em voz alta e clara voltado para o comando/biombo como se estivesse no interfone do console com o paciente real dentro da sala.",
        "comando_voz": "Voz firme e clara ao interfone!",
        "imagem": "",
        "categoria": "Procedimento de Sala",
        "tags": ["Comando_Voz", "Apneia"]
    }
]

print(f"Total de cards de posicionamento a criar: {len(cards_data)}")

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
print(f"✅ Baralho de Posicionamento gerado em: {apkg_path}")

desktop_path = "/home/henrique/Área de trabalho/Baralho_Posicionamentos_Avaliacao_01-12-2026.apkg"
if os.path.exists("/home/henrique/Área de trabalho"):
    shutil.copy2(apkg_path, desktop_path)
    print(f"✅ Cópia para Área de Trabalho criada em: {desktop_path}")

# Gerar também export em TSV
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

print(f"✅ Arquivo TSV gerado em: {tsv_path}")

# =========================================================================
# CARDS DE CENÁRIOS PRÁTICOS (SIMULAÇÃO DA PROVA)
# =========================================================================
extra_scenarios = [
    {
        "titulo": "Cenário de Prova 1 — Fratura Posterior Esquerda",
        "pergunta": "O paciente refere dor aguda por trauma nos arcos costais posteriores e axilares esquerdos. Qual oblíqua realizar, qual lado encosta e onde alinhar o feixe?",
        "resposta": """<ul>
<li><strong>Incidência Escolhida:</strong> <strong>Oblíqua Posterior Esquerda (OPE a 45°)</strong>.</li>
<li><strong>Posição do Lado Afetado:</strong> O <strong>lado esquerdo (afetado) fica ENCOSTADO</strong> na estativa vertical rodado a 45°.</li>
<li><strong>Posição dos Membros:</strong> Mão esquerda (lado afetado/encostado) colocada <strong>na cabeça</strong>; mão direita apoiada <strong>no quadril</strong>.</li>
<li><strong>Alinhamento do Feixe (Profª Cleide):</strong> O feixe transversal no meio do chassi (T7) e o <strong>feixe longitudinal alinhado no ESTERNO</strong>.</li>
<li><strong>DFF:</strong> 1,00 m (100 cm).</li>
</ul>""",
        "dica_pratica": "Regra de ouro infalível: dor posterior ou axilar = oblíqua posterior com o lado afetado encostado no chassi.",
        "comando_voz": "“Solte TODO o ar e segure sem respirar!”",
        "imagem": '<img src="protocolo_obliquas_costais.jpg">',
        "categoria": "Simulação Prática",
        "tags": ["Simulacao", "Arcos_Costais", "OPE"]
    },
    {
        "titulo": "Cenário de Prova 2 — Fratura Anterior Direita",
        "pergunta": "O paciente tem suspeita de fratura nas costelas anteriores direitas. Se a professora pedir uma Oblíqua Anterior, qual você faz e qual lado encosta?",
        "resposta": """<ul>
<li><strong>Incidência Escolhida:</strong> <strong>Oblíqua Anterior Esquerda (OAE a 45°)</strong>.</li>
<li><strong>Posição do Lado Afetado:</strong> O <strong>lado direito (afetado) fica AFASTADO</strong> do receptor de imagem. O hemitórax anterior esquerdo encosta na estativa rodado a 45°.</li>
<li><strong>Justificativa Técnica:</strong> Nas oblíquas anteriores, a porção anterior do hemitórax que fica longe do filme é aberta, alongada e projetada livre de sobreposição.</li>
<li><strong>Alternativa (se pedisse oblíqua posterior):</strong> Faria OPD a 45° com o lado direito encostado.</li>
</ul>""",
        "dica_pratica": "Mnemônica de prova: Oblíqua ANTERIOR = lado afetado AFASTADO (longe do receptor). Oblíqua POSTERIOR = lado afetado PERTO (encostado no receptor).",
        "comando_voz": "“Puxe o ar... solte... puxe novamente... solte TODO o ar e SEGURE!”",
        "imagem": '<img src="esquema_lousa_desenhos.jpg">',
        "categoria": "Simulação Prática",
        "tags": ["Simulacao", "Arcos_Costais", "OAE"]
    },
    {
        "titulo": "Cenário de Prova 3 — Rotação de Ombros no Tórax PA",
        "pergunta": "Por que no Tórax PA a professora exige colocar o dorso das mãos nos quadris e rodar cotovelos e ombros para a frente?",
        "resposta": """<p><strong>Justificativa Anatômica e Técnica:</strong></p>
<p>Ao colocar o dorso das mãos nos quadris e tracionar os cotovelos e ombros para frente e para baixo contra o Bucky vertical, <strong>as escápulas são deslocadas lateralmente para fora dos campos pulmonares</strong>.</p>
<p>Se os ombros ficarem retos ou relaxados para trás, as bordas mediais das escápulas ficarão sobrepostas aos ápices e terços superiores dos pulmões, simulando ou mascarando lesões pulmonares.</p>""",
        "dica_pratica": "Critério de aceitação de imagem: as escápulas devem estar completamente projetadas fora da área parênquima pulmonar útil.",
        "comando_voz": "“Coloque as costas das mãos na cintura e jogue os cotovelos e ombros bem para a frente encostando na placa!”",
        "imagem": '<img src="torax-pa.jpg">',
        "categoria": "Simulação Prática",
        "tags": ["Simulacao", "Torax_PA"]
    },
    {
        "titulo": "Cenário de Prova 4 — Por que Perfil Esquerdo no Tórax?",
        "pergunta": "Qual a razão anatômica e física de realizar de rotina o Perfil Esquerdo de Tórax e não o Perfil Direito?",
        "resposta": """<p><strong>Justificativa Anatômica e Física:</strong></p>
<ol>
<li><strong>Redução da Magnificação Cardíaca:</strong> Como cerca de dois terços do coração situam-se à esquerda do plano sagital médio, o hemitórax esquerdo posicionado contra o receptor aproxima a silhueta cardíaca do filme (menor Distância Objeto-Receptor - DOR).</li>
<li><strong>Maior Nitidez e Definição:</strong> Menor DOR resulta em menor penumbra geométrica, gerando imagem mais fidedigna e sem aumento aparente do coração.</li>
<li><em>Exceção:</em> Somente se realiza Perfil Direito quando a área de interesse clínico estiver exclusivamente no hemitórax direito ou por solicitação expressa do médico.</li>
</ol>""",
        "dica_pratica": "Na sala, encoste firmemente o lado esquerdo do paciente na estativa e certifique-se de que ele não rode o quadril ou o tronco.",
        "comando_voz": "“Suba bem os braços acima da cabeça, segure nos cotovelos e olhe para frente.”",
        "imagem": '<img src="torax-perfil.jpg">',
        "categoria": "Simulação Prática",
        "tags": ["Simulacao", "Torax_Perfil"]
    }
]

# Recriar baralho completo com os cenários
deck = genanki.Deck(deck_id, 'Senac Radiologia :: UC3 - Posicionamentos Convocados (01/12/2026)')
for item in (cards_data + extra_scenarios):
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
package.write_to_file(apkg_path)
if os.path.exists("/home/henrique/Área de trabalho"):
    shutil.copy2(apkg_path, desktop_path)

with open(tsv_path, "w", encoding="utf-8") as f:
    f.write("#separator:Tab\n")
    f.write("#html:true\n")
    f.write("#tags column:8\n")
    f.write("#columns:Titulo\tPergunta\tResposta\tDica_Pratica\tComando_Voz\tImagem\tCategoria\tTags\n")
    for item in (cards_data + extra_scenarios):
        t = item["titulo"].replace("\t", " ").replace("\n", "<br>")
        q = item["pergunta"].replace("\t", " ").replace("\n", "<br>")
        a = item["resposta"].replace("\t", " ").replace("\n", "")
        tip = item.get("dica_pratica", "").replace("\t", " ").replace("\n", "<br>")
        v = item.get("comando_voz", "").replace("\t", " ").replace("\n", "<br>")
        img = item.get("imagem", "").replace("\t", " ")
        c = item.get("categoria", "Posicionamento")
        tags = " ".join(item.get("tags", ["Posicionamento"]))
        f.write(f"{t}\t{q}\t{a}\t{tip}\t{v}\t{img}\t{c}\t{tags}\n")

print(f"✅ Baralho de Posicionamento ATUALIZADO com {len(cards_data) + len(extra_scenarios)} cards!")
