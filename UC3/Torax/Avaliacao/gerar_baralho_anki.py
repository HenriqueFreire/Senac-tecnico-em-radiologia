#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gerador do Baralho Anki Completo: Avaliação Prática de Tórax & Arcos Costais (UC3 - Senac)
Data da Avaliação: 01/12/2026
Baseado nas notas de aula das Professoras Cleide e Ana Paula,
fotos do caderno/lousa do smartphone conectado e Bontrager 10ª edição.
"""

import os
import shutil
import genanki

MEDIA_DIR = "/tmp/anki_media_uc3"
os.makedirs(MEDIA_DIR, exist_ok=True)

# Mídias fotográficas reais da aula e dos guias
media_sources = {
    "torax-pa.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/torax-pa.jpg",
    "torax-perfil.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/torax-perfil.jpg",
    "torax-laurel.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/torax-laurel.jpg",
    "torax-apicolordotica.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/torax-apicolordotica.jpg",
    "arcos-costais-ap.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/arcos-costais-ap.jpg",
    "arcos-costais-obliqua.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/arcos-costais-obliqua.jpg",
    "arcos-costais-OPD.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/arcos-costais-OPD.jpg",
    "arcos-costais-OAD.jpg": "/home/henrique/Modelos/guia_de_posicionamento/public/images/posicionamentos/arcos-costais-OAD.jpg",
    "esquema_lousa_desenhos_avaliacao.jpg": "/home/henrique/Modelos/0-Tecnico-em-Radiologia/UC3/Torax/Avaliacao/esquema_lousa_desenhos_avaliacao.jpg",
    "protocolo_torax_laurel.jpg": "/home/henrique/Modelos/0-Tecnico-em-Radiologia/UC3/Torax/Avaliacao/protocolo_torax_laurel.jpg",
    "visao_radiografica_caderno_pa_perfil.jpg": "/home/henrique/.gemini/antigravity-cli/brain/b767c280-ec0d-424a-b2e3-d2ad1f53b05b/phone_check/20261124_104158.jpg",
    "console_dr_phantom_costelas.jpg": "/home/henrique/.gemini/antigravity-cli/brain/b767c280-ec0d-424a-b2e3-d2ad1f53b05b/phone_check/20261124_111120.jpg",
}

packaged_media = []
for dest_name, src_path in media_sources.items():
    if os.path.exists(src_path):
        target = os.path.join(MEDIA_DIR, dest_name)
        shutil.copy2(src_path, target)
        packaged_media.append(target)

# Modelo Anki customizado e moderno
model_id = 1607392330
deck_id = 2059381760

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
  color: #94a3b8;
  font-size: 12px;
  font-weight: 600;
}
.title {
  color: #38bdf8;
  font-size: 19px;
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
    'Senac Radiologia UC3 - Prova Prática Completa',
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
            'name': 'Card de Revisão Prática',
            'qfmt': '''
<div class="card-box">
  <div class="header">
    <span class="badge">{{Categoria}}</span>
    <span class="deck-tag">UC3 Senac • Avaliação 01/12</span>
  </div>
  <div class="title">{{Titulo}}</div>
  <div class="question">{{Pergunta}}</div>
</div>
''',
            'afmt': '''
<div class="card-box">
  <div class="header">
    <span class="badge">{{Categoria}}</span>
    <span class="deck-tag">UC3 Senac • Avaliação 01/12</span>
  </div>
  <div class="title">{{Titulo}}</div>
  <div class="question">{{Pergunta}}</div>
  
  <hr class="divider">
  
  <div class="answer">{{Resposta}}</div>
  
  {{#Dica_Pratica}}
  <div class="tip-box">
    <div class="tip-title">💡 Dica Prática de Plantão / Senac:</div>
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

deck = genanki.Deck(deck_id, 'Senac Radiologia :: UC3 - Avaliação Prática Tórax e Arcos Costais (01/12/2026)')

cards_data = [
    # =========================================================================
    # 1. POSICIONAMENTO E ROTINA
    # =========================================================================
    {
        "titulo": "Tórax PA — Roteiro Técnico & Centralização",
        "pergunta": "Quais são a DFF, tamanho e orientação do receptor de imagem (RI), Raio Central (RC) e posicionamento do paciente para o Tórax PA?",
        "resposta": """<ul>
<li><strong>DFF:</strong> 1,80 m (para reduzir a magnificação cardíaca e a penumbra geométrica).</li>
<li><strong>Receptor de Imagem:</strong> 35×43 cm na longitudinal (ou transversal em hiperestênicos com tórax largo). Borda superior cerca de 3 a 4 cm acima dos ombros.</li>
<li><strong>Raio Central (RC):</strong> Perpendicular, incidindo ao nível de <strong>T7</strong> (cerca de 18–20 cm abaixo de C7 no homem / 18 cm na mulher, ou no ângulo inferior da escápula).</li>
<li><strong>Posicionamento do Paciente:</strong> Em ortostase, tórax anterior bem encostado no Bucky vertical; dorso das mãos apoiado sobre as asas ilíacas com cotovelos e ombros rodados para frente (para deslocar as escápulas para fora dos campos pulmonares); queixo elevado.</li>
</ul>""",
        "dica_pratica": "Protocolo Senac (Profª Cleide): acenda a luz colimada e alinhe o feixe transversal exatamente sobre C7 para regular a borda superior do chassi (3 a 4 cm acima do ombro). Depois desça o feixe transversal para o centro do receptor (T7).",
        "comando_voz": "“Puxe o ar bem fundo... solte todo o ar... puxe o ar fundo novamente e SEGURE! Não respira e não se mexa!”",
        "imagem": '<img src="torax-pa.jpg">',
        "categoria": "Posicionamento",
        "tags": ["Posicionamento", "Torax_PA", "Rotina"]
    },
    {
        "titulo": "Tórax Perfil Esquerdo — Roteiro Técnico & Justificativa",
        "pergunta": "Quais são os parâmetros de DFF, RI, incidência de RC e o motivo de realizar preferencialmente o Perfil Esquerdo?",
        "resposta": """<ul>
<li><strong>DFF:</strong> 1,80 m.</li>
<li><strong>Receptor de Imagem:</strong> 35×43 cm na longitudinal, topo 3 a 4 cm acima dos ombros.</li>
<li><strong>Raio Central (RC):</strong> Perpendicular, incidindo ao nível de <strong>T7</strong> no <strong>Plano Coronal Médio</strong> (linha axilar média).</li>
<li><strong>Posicionamento:</strong> Paciente em ortostase em perfil estrito; hemitórax esquerdo firmemente encostado na estativa vertical; braços elevados acima da cabeça com as mãos segurando os cotovelos opostos (ou em suporte) para não sobrepor aos ápices; queixo erguido.</li>
<li><strong>Por que Perfil Esquerdo?</strong> Porque aproxima o coração do receptor de imagem, minimizando a ampliação e magnificação da silhueta cardíaca.</li>
</ul>""",
        "dica_pratica": "Garantir perfil estrito sem rotação: os planos coronais anteriores e posteriores devem estar perpendiculares ao chassi. A sobreposição dos arcos costais posteriores aceita no máximo 1 a 1,5 cm de divergência.",
        "comando_voz": "“Puxe o ar fundo... solte... puxe o ar fundo novamente e SEGURE! Não mexa!”",
        "imagem": '<img src="torax-perfil.jpg">',
        "categoria": "Posicionamento",
        "tags": ["Posicionamento", "Torax_Perfil", "Rotina"]
    },
    {
        "titulo": "Método de Laurel (Decúbito Lateral com Raios Horizontais)",
        "pergunta": "Qual a indicação clínica do Método de Laurel, como posicionar a maca/estativa e qual decúbito adotar para Derrame Pleural vs Pneumotórax?",
        "resposta": """<ul>
<li><strong>Indicação Clínica:</strong> Pesquisa de pequenos volumes de <strong>derrame pleural</strong> (líquido) ou <strong>pneumotórax</strong> (ar livre).</li>
<li><strong>Mecânica Gravitacional:</strong>
  <ul>
    <li><em>Derrame Pleural:</em> Decúbito lateral sobre o <strong>LADO AFETADO (para baixo)</strong> — o líquido decanta por gravidade contra a parede torácica inferior.</li>
    <li><em>Pneumotórax:</em> Decúbito lateral sobre o <strong>LADO SÃO (lado suspeito para cima)</strong> — o ar ascende por gravidade até a parede torácica superior.</li>
  </ul>
</li>
<li><strong>Posicionamento:</strong> Paciente na maca em decúbito lateral a 90° em relação à estativa vertical; braços erguidos acima da cabeça.</li>
<li><strong>Tempo de Espera Obrigatório:</strong> Manter o paciente na posição de decúbito por no mínimo <strong>5 minutos</strong> antes do disparo para garantir a sedimentação dos líquidos ou subida do ar livre.</li>
<li><strong>Uso do Coxim:</strong> Colocar coxim radiotransparente firme sob o tórax para elevar o paciente e impedir que o recesso costodiafragmático dependente seja cortado pela borda da maca.</li>
<li><strong>RC e DFF:</strong> Raio horizontal perpendicular em T7 (10 cm abaixo da fúrcula jugular); DFF de 1,80 m.</li>
</ul>""",
        "dica_pratica": "Protocolo Senac (Profª Cleide): Chassi 35×43 cm longitudinal na estativa. Alinhar a borda inferior do chassi exatamente com a borda da maca para não cortar a parede lateral inferior dependente.",
        "comando_voz": "“Puxe o ar fundo... solte... puxe novamente e SEGURE! Não respira e não se mexa!”",
        "imagem": '<img src="protocolo_torax_laurel.jpg">',
        "categoria": "Posicionamento",
        "tags": ["Posicionamento", "Torax_Laurel", "Especial"]
    },
    {
        "titulo": "Incidência Apicolordótica (Método de Fleischner)",
        "pergunta": "Qual o objetivo clínico da Apicolordótica, o posicionamento do paciente e qual a alternativa para pacientes debilitados?",
        "resposta": """<ul>
<li><strong>Objetivo Clínico:</strong> Projetar as clavículas <strong>acima</strong> dos ápices pulmonares, desobstruindo a visualização dos ápices e identificando calcificações, lesões por tuberculose ou massas apicais (tumor de Pancoast).</li>
<li><strong>Método Convencional (Fleischner):</strong> Paciente em pé a cerca de 30 cm de distância da estativa vertical em posição AP; inclina o corpo para trás em lordose máxima até apoiar os ombros, nuca e dorso na estativa; mãos nos quadris com ombros rodados anteriormente. Raio Central <strong>perpendicular</strong> incidindo no meio do esterno (T5–T6).</li>
<li><strong>Alternativa para Paciente Debilitado/Geriátrico:</strong> Paciente mantido ereto em AP normal sem inclinar; <strong>angula-se o Raio Central de 15° a 20° cefálico</strong> centrado no meio do esterno.</li>
<li><strong>DFF:</strong> 1,80 m (ou 1,00 m a 1,50 m dependente de protocolo institucional).</li>
</ul>""",
        "dica_pratica": "Critério de aceitação: as clavículas devem aparecer quase horizontais e totalmente projetadas acima do nível dos ápices pulmonares, sem sobreposição nas costelas 1 e 2.",
        "comando_voz": "“Puxe o ar bem fundo... solte... puxe o ar novamente e SEGURE com o pulmão cheio!”",
        "imagem": '<img src="torax-apicolordotica.jpg">',
        "categoria": "Posicionamento",
        "tags": ["Posicionamento", "Apicolordotica", "Especial"]
    },
    {
        "titulo": "Arcos Costais AP Unilateral — Superior vs Inferior",
        "pergunta": "Como diferenciar a técnica de Arcos Costais AP para costelas Acima do Diafragma (Superiores) vs Abaixo do Diafragma (Inferiores)?",
        "resposta": """<ul>
<li><strong>Costelas Superiores (1ª à 9ª - Acima do Diafragma):</strong>
  <ul>
    <li><em>Posicionamento:</em> Em ortostase (a gravidade ajuda a descer o diafragma).</li>
    <li><em>Raio Central:</em> Perpendicular, centralizado a meio caminho entre o Plano Sagital Médio (PMS) e a margem lateral do hemitórax afetado, na altura de T7 (8 a 10 cm abaixo da incisura jugular).</li>
    <li><em>Respiração:</em> <strong>2ª Inspiração profunda máxima</strong> (empurra o diafragma para baixo, revelando as costelas superiores).</li>
    <li><em>kV:</em> Médio (65–75 kV) para garantir contraste ósseo.</li>
  </ul>
</li>
<li><strong>Costelas Inferiores (8ª à 12ª - Abaixo do Diafragma):</strong>
  <ul>
    <li><em>Posicionamento:</em> De preferência em <strong>decúbito dorsal</strong> (o diafragma sobe cerca de 4 cm).</li>
    <li><em>Raio Central:</em> Perpendicular, a meio caminho entre o PMS e a margem lateral, ao nível de T10 (entre o processo xifoide e o rebordo costal inferior / borda inferior do chassi na crista ilíaca).</li>
    <li><em>Respiração:</em> <strong>Expiração forçada e sustentada</strong> (o diafragma sobe, deixando as costelas inferiores livres sobre a densidade abdominal).</li>
    <li><em>kV:</em> Mais alto (75–85 kV) para atravessar o abdome denso.</li>
  </ul>
</li>
<li><strong>DFF:</strong> 1,00 m para ambas.</li>
</ul>""",
        "dica_pratica": "Arcos costais é exame para detectar fratura óssea fina. Nunca use o kV muito alto do tórax de rotina (110–120 kV), pois o contraste ósseo seria perdido.",
        "comando_voz": "Superiores: “Puxe o ar fundo e SEGURE!” | Inferiores: “Solte TODO o ar e SEGURE com o peito vazio!”",
        "imagem": '<img src="arcos-costais-ap.jpg">',
        "categoria": "Posicionamento",
        "tags": ["Posicionamento", "Arcos_Costais", "AP"]
    },
    {
        "titulo": "Oblíquas de Arcos Costais — Regra de Ouro (Profª Cleide & Bontrager)",
        "pergunta": "Qual é a Regra Fundamental para escolher entre Oblíqua Posterior (OP) e Oblíqua Anterior (OA) em Arcos Costais?",
        "resposta": """<ul>
<li><strong>Suspeita de Lesão Posterior ou Axilar:</strong>
  <ul>
    <li>Realizar <strong>Oblíqua Posterior (OPD ou OPE) a 45°</strong>.</li>
    <li><strong>Regra de Ouro:</strong> O <strong>LADO AFETADO FICA ENCOSTADO</strong> no receptor de imagem (RI).</li>
    <li><em>Exemplo:</em> Dor nas costelas posteriores/axilares esquerdas → Oblíqua Posterior Esquerda (OPE a 45°).</li>
    <li><em>Alinhamento do feixe (Profª Cleide):</em> Feixe longitudinal alinhado no esterno, centralizando a curvatura axilar do lado afetado no filme.</li>
  </ul>
</li>
<li><strong>Suspeita de Lesão Anterior ou Axilar:</strong>
  <ul>
    <li>Realizar <strong>Oblíqua Anterior (OAD ou OAE) a 45°</strong>.</li>
    <li><strong>Regra de Ouro:</strong> O <strong>LADO AFETADO FICA AFASTADO</strong> do receptor de imagem (RI).</li>
    <li><em>Exemplo:</em> Dor nas costelas anteriores esquerdas → Oblíqua Anterior Direita (OAD a 45°), pois alonga a porção anterior esquerda longe do filme.</li>
  </ul>
</li>
<li><strong>DFF:</strong> 1,00 m. <strong>Receptor:</strong> 35×43 cm longitudinal.</li>
</ul>""",
        "dica_pratica": "Consulte o desenho esquemático da lousa da prova: na Oblíqua Posterior Esquerda (OPE), o lado esquerdo encosta e o RC é na lateral direita do esterno; na Oblíqua Anterior Direita (OAD), o RC é entre o PMS e a margem axilar.",
        "comando_voz": "“Solte todo o ar e SEGURE!” (ou inspiração se avaliação específica de costelas superiores).",
        "imagem": '<img src="esquema_lousa_desenhos_avaliacao.jpg">',
        "categoria": "Posicionamento",
        "tags": ["Posicionamento", "Arcos_Costais", "Obliquas"]
    },
    {
        "titulo": "Alinhamento na Estativa Vertical (Procedimento Senac)",
        "pergunta": "Qual o passo a passo ensinado pela Profª Cleide para centralizar e ajustar a altura da estativa no Tórax e Arcos Costais?",
        "resposta": """<ol>
<li><strong>Ajuste Superior (Referência C7):</strong> Acender a luz do colimador e alinhar o feixe transversal exatamente sobre a vértebra proeminente <strong>C7</strong>. Com isso, ajusta-se a borda superior do chassi cerca de <strong>3 a 4 cm acima dos ombros</strong> (garantindo que os ápices pulmonares não sejam cortados).</li>
<li><strong>Descida ao Centro (T7):</strong> Descer o feixe transversal para o centro do receptor de imagem, atingindo a altura de <strong>T7</strong> (18–20 cm abaixo de C7 ou no ângulo inferior da escápula).</li>
<li><strong>Alinhamento do Plano Sagital Médio (PMS):</strong> Alinhar o feixe longitudinal exatamente sobre o PMS (espinha vertebral e dorso da coluna).</li>
<li><strong>Tórax Alongado (Longilíneo):</strong> Se o paciente for muito alto e longilíneo, realizar uma segunda incidência complementar ajustando a <strong>borda inferior do chassi na crista ilíaca</strong> para incluir os seios costofrênicos sem cortar ápices.</li>
</ol>""",
        "dica_pratica": "Mantenha o paciente bem encostado na estativa, cotovelos flexionados para frente e pés ligeiramente afastados para distribuir o peso e evitar oscilação corporal durante o disparo.",
        "comando_voz": "“Fique bem encostadinho, ombros relaxados e para frente, queixo para cima.”",
        "imagem": '<img src="esquema_lousa_desenhos_avaliacao.jpg">',
        "categoria": "Posicionamento",
        "tags": ["Posicionamento", "Alinhamento", "Senac"]
    },

    # =========================================================================
    # 2. VISÃO RADIOGRÁFICA — TÓRAX PA (14 PONTOS DO CADERNO)
    # =========================================================================
    {
        "titulo": "Tórax PA — Estrutura 1 do Caderno",
        "pergunta": "Identifique a estrutura número 1 na radiografia de Tórax PA e sua relevância clínica:",
        "resposta": """<p><strong>1 — Ápice Pulmonar:</strong> Porção cranial superior dos pulmões que se estende acima do nível das clavículas e da primeira costela. Local preferencial para pesquisa de infiltrados por tuberculose, lesões cavitárias e nódulos apicais.</p>""",
        "dica_pratica": "A borda superior do receptor deve ficar 3 a 4 cm acima dos ombros exatamente para não cortar o ápice pulmonar.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_1"]
    },
    {
        "titulo": "Tórax PA — Estrutura 2 do Caderno",
        "pergunta": "Identifique a estrutura número 2 na radiografia de Tórax PA e o sinal patológico típico:",
        "resposta": """<p><strong>2 — Seio Costofrênico Direito:</strong> Ângulo agudo lateral formado pela parede costal torácica e a curvatura da cúpula do hemidiafragma direito. Em radiografia normal é transparente e pontiagudo; o velamento (apagamento) é sinal clássico de derrame pleural.</p>""",
        "dica_pratica": "Pequenos derrames pleurais iniciam o velamento no seio costofrênico posterior (visto no perfil) antes de apagar o seio lateral no PA.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_2"]
    },
    {
        "titulo": "Tórax PA — Estrutura 3 do Caderno",
        "pergunta": "Identifique a estrutura número 3 na radiografia de Tórax PA:",
        "resposta": """<p><strong>3 — Seio Cardiofrênico Direito:</strong> Recesso anatômico medial agudo formado pela junção do contorno inferior da borda cardíaca direita (átrio direito) com o hemidiafragma direito.</p>""",
        "dica_pratica": "Pode conter coxim gorduroso pericárdico normal que não deve ser confundido com consolidação ou massa pulmonar.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_3"]
    },
    {
        "titulo": "Tórax PA — Estrutura 4 do Caderno",
        "pergunta": "Identifique a estrutura número 4 na radiografia de Tórax PA:",
        "resposta": """<p><strong>4 — Átrio Direito:</strong> Câmara cardíaca que compõe predominantemente a borda cardiovascular direita na projeção radiográfica em PA (estendendo-se entre a veia cava superior e o diafragma).</p>""",
        "dica_pratica": "O aumento lateral da borda cardíaca direita além de 2 a 3 cm da linha espinhal sugere sobrecarga ou aumento do átrio direito.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_4"]
    },
    {
        "titulo": "Tórax PA — Estrutura 5 do Caderno",
        "pergunta": "Identifique a estrutura número 5 na radiografia de Tórax PA e sua característica anatômica comparativa:",
        "resposta": """<p><strong>5 — Brônquio Principal Direito:</strong> Ramo brônquico que se bifurca a partir da carina traqueal. É <strong>mais curto, mais largo (calibroso) e mais verticalizado</strong> que o brônquio esquerdo, facilitando a descida acidental de corpos estranhos aspirados.</p>""",
        "dica_pratica": "Memorize: brônquio direito é mais vertical e largo; brônquio esquerdo é mais horizontal e longo.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_5"]
    },
    {
        "titulo": "Tórax PA — Estrutura 6 do Caderno",
        "pergunta": "Identifique a estrutura número 6 na radiografia de Tórax PA:",
        "resposta": """<p><strong>6 — Carina Traqueal:</strong> Crista cartilaginosa interna localizada na bifurcação inferior da traqueia ao nível das vértebras T4–T5, dividindo a via aérea nos brônquios principais direito e esquerdo.</p>""",
        "dica_pratica": "Marco de referência anatômico essencial para conferência de ponta de tubo endotraqueal (TOT), que deve ficar 3 a 5 cm acima da carina.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_6"]
    },
    {
        "titulo": "Tórax PA — Estrutura 7 do Caderno",
        "pergunta": "Identifique a estrutura número 7 na radiografia de Tórax PA:",
        "resposta": """<p><strong>7 — Brônquio Principal Esquerdo:</strong> Ramo brônquico que conduz o ar ao pulmão esquerdo. É <strong>mais longo, mais estreito e de trajeto mais horizontalizado</strong> para contornar a crossa da aorta e o átrio esquerdo.</p>""",
        "dica_pratica": "No PA ele se projeta abaixo do botão aórtico em direção ao hilo pulmonar esquerdo.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_7"]
    },
    {
        "titulo": "Tórax PA — Estrutura 8 do Caderno",
        "pergunta": "Identifique a estrutura número 8 na radiografia de Tórax PA:",
        "resposta": """<p><strong>8 — Traqueia:</strong> Coluna vertical radiotransparente (preta/aérea) situada na linha média sobreposta às vértebras cervicais e torácicas superiores. Deve estar rigorosamente centrada na radiografia normal.</p>""",
        "dica_pratica": "Desvio traqueal é emergência: desvio para o mesmo lado = atelectasia/colapso pulmonar; desvio para o lado oposto = pneumotórax hipertensivo ou grande derrame.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_8"]
    },
    {
        "titulo": "Tórax PA — Estrutura 9 do Caderno",
        "pergunta": "Identifique a estrutura número 9 na radiografia de Tórax PA:",
        "resposta": """<p><strong>9 — Botão Aórtico (Arco da Aorta):</strong> Saliência radiopaca arredondada na margem superior esquerda do mediastino formada pelo arco transverso e início da porção descendente da artéria aorta.</p>""",
        "dica_pratica": "Com o envelhecimento, o botão aórtico costuma apresentar ectasia (alongamento) ou calcificação intimal visível na radiografia.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_9"]
    },
    {
        "titulo": "Tórax PA — Estrutura 10 do Caderno",
        "pergunta": "Identifique a estrutura número 10 na radiografia de Tórax PA:",
        "resposta": """<p><strong>10 — Ventrículo Esquerdo:</strong> Câmara cardíaca que forma todo o contorno lateral inferior esquerdo do coração e o ápice cardíaco (ictus cordis), repousando sobre o hemidiafragma esquerdo.</p>""",
        "dica_pratica": "A cardiomegalia é calculada pelo Índice Cardiotorácico (ICT = diâmetro cardíaco máximo / diâmetro torácico interno máximo), devendo ser menor que 0,50 no PA em adulto.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_10"]
    },
    {
        "titulo": "Tórax PA — Estrutura 11 do Caderno",
        "pergunta": "Identifique a estrutura número 11 na radiografia de Tórax PA:",
        "resposta": """<p><strong>11 — Ventrículo Direito:</strong> Câmara cardíaca que ocupa a maior parte da face anterior/esternal do coração. Na projeção PA situa-se na região anteroinferior central da silhueta cardíaca.</p>""",
        "dica_pratica": "No PA o ventrículo direito não forma bordas livres proeminentes; seu aumento é melhor identificado no perfil oblíquo ou ocupando o espaço retroesternal.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_11"]
    },
    {
        "titulo": "Tórax PA — Estrutura 12 do Caderno",
        "pergunta": "Identifique a estrutura número 12 na radiografia de Tórax PA:",
        "resposta": """<p><strong>12 — Hemidiafragma Esquerdo:</strong> Cúpula diafragmática esquerda, localizada tipicamente 1 a 2 cm abaixo do hemidiafragma direito. Logo abaixo projeta-se a bolha gástrica (câmara gástrica preenchida por gás radiotransparente).</p>""",
        "dica_pratica": "Presença de ar livre subdiafragmático (abaixo do hemidiafragma direito ou esquerdo) é sinal de pneumoperitônio (perfuração de víscera oca).",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_12"]
    },
    {
        "titulo": "Tórax PA — Estruturas 13 e 14 do Caderno (Costelas)",
        "pergunta": "Identifique as estruturas 13 e 14 na radiografia de Tórax PA e como diferenciá-las visualmente:",
        "resposta": """<ul>
<li><strong>13 — 8ª Costela Esquerda (Arco Posterior):</strong> Trajeto horizontalizado que parte da coluna vertebral torácica e segue em arco aberto posterior.</li>
<li><strong>14 — 6ª Costela Esquerda (Arco Anterior):</strong> Trajeto descendente oblíquo, inclinando-se para baixo e medialmente em direção à cartilagem costal e esterno.</li>
<li><strong>Como diferenciar arcos posteriores de anteriores?</strong>
  <ul>
    <li><em>Arcos posteriores:</em> São mais densos, horizontais e conectam-se diretamente às vértebras dorsais.</li>
    <li><em>Arcos anteriores:</em> Têm trajeto inclinado para baixo em ângulo de aproximadamente 45° e terminam antes do esterno (onde começa a cartilagem costal radiotransparente).</li>
  </ul>
</li>
</ul>""",
        "dica_pratica": "Critério de ouro para apneia inspiratória no PA: contam-se pelo menos 10 arcos posteriores (ou 6 arcos anteriores) acima do hemidiafragma direito.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica PA",
        "tags": ["Visao_Radiografica", "Torax_PA", "Estrutura_13_14"]
    },

    # =========================================================================
    # 3. VISÃO RADIOGRÁFICA — TÓRAX PERFIL ESQUERDO (12 PONTOS DO CADERNO)
    # =========================================================================
    {
        "titulo": "Tórax Perfil — Estruturas 1 a 4 do Caderno (Esterno)",
        "pergunta": "No Tórax Perfil Esquerdo, aponte os 4 acidentes anatômicos do esterno numerados de 1 a 4 na anotação de aula:",
        "resposta": """<ol>
<li><strong>1 — Manúbrio do Esterno:</strong> Placa óssea superior triangular que se articula com as clavículas e 1ª costela.</li>
<li><strong>2 — Ângulo de Louis (Ângulo Esternal):</strong> Junção saliente entre manúbrio e corpo, no nível de T4–T5 e 2ª cartilagem costal.</li>
<li><strong>3 — Corpo do Esterno:</strong> Segmento médio longo que se articula da 2ª à 7ª cartilagem costal.</li>
<li><strong>4 — Processo Xifoide:</strong> Apêndice pontiagudo distal inferior do esterno (nível T9–T10).</li>
</ol>""",
        "dica_pratica": "O esterno deve ser demonstrado em perfil estrito e sem sobreposição com os tecidos moles dos braços, comprovando posicionamento correto.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica Perfil",
        "tags": ["Visao_Radiografica", "Torax_Perfil", "Esterno"]
    },
    {
        "titulo": "Tórax Perfil — Estruturas 5, 6 e 7 do Caderno (Recessos)",
        "pergunta": "No Tórax Perfil Esquerdo, identifique os recessos e seios pleurais numerados como 5, 6 e 7:",
        "resposta": """<ul>
<li><strong>5 — Seio Cardiofrênico Direito:</strong> Recesso anterior no perfil entre a margem cardíaca e a cúpula anterior do diafragma direito.</li>
<li><strong>6 — Seio Cardiofrênico Esquerdo:</strong> Recesso anterior correspondente à silhueta diafragmática esquerda anterior.</li>
<li><strong>7 — Seios Costofrênicos Posteriores:</strong> Recessos pleurais posteriores profundos e sobrepostos no perfil. São a área mais declive e dependente do tórax ereto, onde pequenos derrames pleurais (&gt; 50 mL) se acumulam primeiro.</li>
</ul>""",
        "dica_pratica": "Se os seios costofrênicos posteriores estiverem cortados na borda inferior do receptor, a radiografia de perfil deve ser repetida.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica Perfil",
        "tags": ["Visao_Radiografica", "Torax_Perfil", "Seios"]
    },
    {
        "titulo": "Tórax Perfil — Estruturas 8, 9, 10, 11 e 12 do Caderno",
        "pergunta": "No Tórax Perfil Esquerdo, identifique as estruturas 8, 9, 10, 11 e 12:",
        "resposta": """<ul>
<li><strong>8 — Hilo Pulmonar:</strong> Confluência central radiopaca no terço médio torácico onde se ramificam os vasos pulmonares e brônquios.</li>
<li><strong>9 — Escápulas:</strong> Sombras ósseas escapulares projetadas póstero-superiormente. Braços bem erguidos acima da cabeça removem as escápulas dos campos pulmonares.</li>
<li><strong>10 — Traqueia:</strong> Coluna de ar transparente que desce anteriormente aos corpos vertebrais torácicos superiores.</li>
<li><strong>11 — Esôfago (Espaço Retrocardíaco):</strong> Espaço radiológico livre entre a parede posterior do coração/átrio esquerdo e a coluna vertebral torácica anterior.</li>
<li><strong>12 — Ápice Pulmonar:</strong> Porção mais superior e cranial dos lobos pulmonares superiores em visão lateral.</li>
</ul>""",
        "dica_pratica": "A perda da transparência do espaço retrocardíaco sugere aumento do átrio/ventrículo esquerdo ou consolidação no lobo inferior.",
        "comando_voz": "",
        "imagem": '<img src="visao_radiografica_caderno_pa_perfil.jpg">',
        "categoria": "Visão Radiográfica Perfil",
        "tags": ["Visao_Radiografica", "Torax_Perfil", "Anatomia"]
    },

    # =========================================================================
    # 4. FÍSICA RADIOLÓGICA & CÁLCULOS OPERACIONAIS (SENAC)
    # =========================================================================
    {
        "titulo": "Cálculo de kV com Compensação de DFF (Profª Cleide)",
        "pergunta": "Qual a fórmula básica de kV e como é calculada a compensação de distância quando a DFF sobe de 1,00 m para 1,80 m?",
        "resposta": """<ul>
<li><strong>Fórmula Base:</strong> <code>kV = (Espessura × 2) + Constante (C)</code> (válida para DFF padrão de 1,00 m).</li>
<li><strong>Regra de Compensação Senac (Profª Cleide):</strong>
  Adiciona-se <strong>+4 kV para cada 10 cm a mais</strong> de DFF acima de 1,00 m.
</li>
<li><strong>Compensação para 1,80 m de DFF:</strong>
  <ul>
    <li>Diferença: 180 cm − 100 cm = 80 cm a mais.</li>
    <li>Grupos de 10 cm: 80 / 10 = 8.</li>
    <li>Acréscimo: 8 × 4 kV = <strong>+32 kV</strong>!</li>
    <li><code>kV_final = (E × 2) + C + 32</code>.</li>
  </ul>
</li>
</ul>""",
        "dica_pratica": "Exemplo do protocolo da Profª Cleide (foto do caderno/maca): Espessura E = 23 cm, Constante C = 35. kV base = (23 × 2) + 35 = 81 kV. Compensação (+80 cm) = +32 kV. kV final = 81 + 32 = 113 kV!",
        "comando_voz": "",
        "imagem": '<img src="protocolo_torax_laurel.jpg">',
        "categoria": "Cálculos e Física",
        "tags": ["Calculo", "kV", "DFF", "Fisica"]
    },
    {
        "titulo": "Cálculo de mAs para Tórax (Regra da Profª Cleide)",
        "pergunta": "Como calcular o mAs para exames de Tórax conforme o protocolo da Profª Cleide no Senac?",
        "resposta": """<ul>
<li><strong>Fórmula de mAs para Tórax:</strong>
  <code>mAs = kV × CMR (0,05)</code>
</li>
<li><strong>Atenção Crucial de Prova:</strong>
  Para Tórax <strong>NÃO SE DIVIDE POR 2</strong>! (Em membros/ossos costuma-se dividir por 2 na grade, mas no tórax multiplica-se direto pelo CMR de 0,05).
</li>
<li><strong>Exemplo Prático (Protocolo Laurel da aula):</strong>
  <ul>
    <li>kV calculado = 113 kV</li>
    <li>mAs = 113 × 0,05 = <strong>5,65 mAs</strong></li>
    <li>Com corrente de mA = 250 mA:
      <code>tempo (t) = mAs / mA = 5,65 / 250 = 0,0226 s (≈ 23 ms)</code>!
    </li>
  </ul>
</li>
</ul>""",
        "dica_pratica": "Tórax requer mAs baixo e tempo de exposição ultra-rápido (em milissegundos) para paralisar o movimento cardíaco involuntário e respiração.",
        "comando_voz": "",
        "imagem": '<img src="protocolo_torax_laurel.jpg">',
        "categoria": "Cálculos e Física",
        "tags": ["Calculo", "mAs", "CMR", "Fisica"]
    },
    {
        "titulo": "Física do Tórax — Alto kV vs Baixo mAs",
        "pergunta": "Por que o exame radiográfico de tórax de rotina exige ALTO kV (110 a 125 kV) e BAIXO mAs com tempo de disparo ultracurto?",
        "resposta": """<ul>
<li><strong>1. Ampla Latitude de Tons de Cinza (Baixo Contraste):</strong> O tórax possui tecidos com densidades radicalmente diferentes (ar pulmonar hipertransparente vs mediastino/coração denso vs esqueleto torácico). O alto kV penetra o mediastino e a silhueta retrocardíaca sem 'queimar' ou hiper-esclarecer o parênquima pulmonar.</li>
<li><strong>2. Redução do Borramento Cinético:</strong> O coração pulsa continuamente e as artérias pulmonares transmitem ondas de pulso. Tempos de exposição ultracurtos (&lt; 20 a 30 milissegundos) 'congelam' esse movimento involuntário.</li>
<li><strong>3. Redução da Dose de Radiação na Pele:</strong> Feixes de alta energia são mais penetrantes e requerem menos elétrons totais (mAs), diminuindo a absorção cutânea na entrada do paciente.</li>
</ul>""",
        "dica_pratica": "No receptor digital DR (como visto no console da aula), o detector tem resposta linear ampla, facilitando a visualização de pequenos nódulos pulmonares sob as costelas com alto kV.",
        "comando_voz": "",
        "imagem": '<img src="console_dr_phantom_costelas.jpg">',
        "categoria": "Cálculos e Física",
        "tags": ["Fisica", "kV", "Contraste", "Protecao_Radiologica"]
    },

    # =========================================================================
    # 5. CRITÉRIOS DE ACEITAÇÃO & COMANDOS DE APNEIA
    # =========================================================================
    {
        "titulo": "Comandos Verbais de Apneia da Prova Prática",
        "pergunta": "Quais são as frases exatas de comando verbal de apneia exigidas na avaliação prática para Tórax vs Arcos Costais?",
        "resposta": """<ul>
<li><strong>Tórax (PA / Perfil / Laurel / Apicolordótica):</strong>
  <br>🎙️ <em>“Puxe o ar fundo... solte todo o ar... puxe o ar fundo novamente e SEGURE! Não respira e não se mexa!”</em>
  <br><strong>Momento do disparo:</strong> Em apneia na <strong>2ª inspiração profunda completa</strong>.
</li>
<li><strong>Arcos Costais Inferiores (Costelas 8ª à 12ª):</strong>
  <br>🎙️ <em>“Puxe o ar fundo... solte... puxe novamente... solte TODO o ar e SEGURE com o pulmão totalmente vazio!”</em>
  <br><strong>Momento do disparo:</strong> Em apneia em <strong>expiração forçada sustentada</strong>.
</li>
<li><strong>Por que 2ª inspiração profunda no tórax?</strong>
  Porque a primeira inspiração expande apenas parcialmente a musculatura intercostal e diafragma; a segunda permite expansão volumétrica torácica significativamente maior (mais 2 a 3 cm de excursão diafragmática).
</li>
</ul>""",
        "dica_pratica": "Fale com clareza e autoridade no interfone do console! A comunicação efetiva com o paciente faz parte da nota de postura técnica do avaliador.",
        "comando_voz": "“Atenção ao interfone: comando claro antes do botão de disparo!”",
        "imagem": "",
        "categoria": "Comandos e Critérios",
        "tags": ["Comandos", "Apneia", "Criterios_Aceitacao"]
    },
    {
        "titulo": "Critérios de Aceitação de Imagem — Tórax PA",
        "pergunta": "Quais são os 4 critérios técnicos primordiais para o avaliador aprovar uma radiografia de Tórax PA?",
        "resposta": """<ol>
<li><strong>Grau de Inspiração Adequado:</strong> Visualização de pelo menos <strong>10 arcos costais posteriores</strong> (ou 6 arcos anteriores) acima da cúpula diafragmática direita.</li>
<li><strong>Ausência de Rotação Torácica:</strong> As extremidades mediais/esternais de ambas as clavículas devem estar <strong>rigorosamente equidistantes</strong> em relação à linha mediana dos processos espinhosos de T2–T4.</li>
<li><strong>Escápulas Projetadas Fora dos Campos Pulmonares:</strong> Ombros e cotovelos rodados para frente, garantindo que as bordas mediais das escápulas não se sobreponham aos ápices e terços médios dos pulmões.</li>
<li><strong>Inclusão Anatômica Total:</strong> Desde os ápices pulmonares (com 3–4 cm de margem superior) até os seios costofrênicos laterais bilaterais sem qualquer corte de colimação.</li>
</ol>""",
        "dica_pratica": "Se a clavícula direita estiver mais próxima do processo espinhoso do que a esquerda, significa que o paciente estava rodado em OAD (hemitórax anterior direito mais próximo do receptor).",
        "comando_voz": "",
        "imagem": '<img src="torax-pa.jpg">',
        "categoria": "Comandos e Critérios",
        "tags": ["Criterios_Aceitacao", "Torax_PA", "Avaliacao"]
    },
    {
        "titulo": "Critérios de Aceitação de Imagem — Tórax Perfil Esquerdo",
        "pergunta": "Quais são os critérios anatômicos e de aceitação essenciais no Tórax Perfil Esquerdo?",
        "resposta": """<ol>
<li><strong>Sobreposição das Costelas Posteriores (Sem Rotação):</strong> As costelas posteriores de ambos os lados devem estar praticamente sobrepostas, aceitando-se no máximo <strong>1 a 1,5 cm de separação</strong> devido à divergência natural do feixe de raios X.</li>
<li><strong>Braços Fora dos Campos Pulmonares:</strong> Ausência de sombras dos tecidos moles dos braços sobrepostos aos ápices e campos pulmonares superiores.</li>
<li><strong>Visualização dos Recessos:</strong> Visualização clara do <strong>esterno em perfil estrito</strong>, hilo pulmonar no centro, espaço retrocardíaco transparente e <strong>seios costofrênicos posteriores</strong> inclusos na imagem.</li>
<li><strong>Penetração Adequada:</strong> Contornos dos corpos vertebrais torácicos inferiores visíveis através da silhueta cardíaca.</li>
</ol>""",
        "dica_pratica": "Se as costelas posteriores tiverem separação superior a 1,5–2 cm, o paciente sofreu rotação do tronco e a incidência deve ser corrigida.",
        "comando_voz": "",
        "imagem": '<img src="torax-perfil.jpg">',
        "categoria": "Comandos e Critérios",
        "tags": ["Criterios_Aceitacao", "Torax_Perfil", "Avaliacao"]
    }
]

print(f"Total de cards a criar: {len(cards_data)}")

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
            item.get("categoria", "Radiologia"),
        ],
        tags=item.get("tags", ["Radiologia", "UC3"])
    )
    deck.add_note(note)

package = genanki.Package(deck)
package.media_files = packaged_media

OUTPUT_DIR = "/home/henrique/Modelos/0-Tecnico-em-Radiologia/UC3/Torax/Avaliacao"
apkg_path = os.path.join(OUTPUT_DIR, "Avaliacao_Pratica_Torax_ArcosCostais_UC3.apkg")
package.write_to_file(apkg_path)
print(f"✅ Baralho Anki gerado com sucesso em: {apkg_path}")

desktop_path = "/home/henrique/Área de trabalho/Avaliacao_Pratica_Torax_ArcosCostais_UC3.apkg"
if os.path.exists("/home/henrique/Área de trabalho"):
    shutil.copy2(apkg_path, desktop_path)
    print(f"✅ Cópia para Área de Trabalho criada em: {desktop_path}")

tsv_path = os.path.join(OUTPUT_DIR, "Avaliacao_Pratica_Torax_ArcosCostais_UC3_Import.tsv")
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
        c = item.get("categoria", "Radiologia")
        tags = " ".join(item.get("tags", ["UC3"]))
        f.write(f"{t}\t{q}\t{a}\t{tip}\t{v}\t{img}\t{c}\t{tags}\n")

print(f"✅ Arquivo TSV alternativo gerado em: {tsv_path}")
