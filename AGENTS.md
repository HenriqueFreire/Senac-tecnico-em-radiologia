# 📌 Instruções do Projeto e Fluxo de Postagens — Técnico em Radiologia

Este documento orienta o **Antigravity CLI** e o usuário sobre a estrutura, objetivos, diretrizes de publicação e automação do projeto do curso **Técnico em Radiologia (Senac)**.

---

## 🎯 1. Visão Geral e Objetivo Estratégico

* **Objetivo Principal**: Construir autoridade técnica profissional na área de diagnóstico por imagem durante o curso técnico no Senac, visando posicionamento no mercado de trabalho e obtenção do registro no **CRTR (Conselho Regional de Técnicos em Radiologia)**.
* **Proposta de Conteúdo**: Registrar aulas práticas, teóricas, visitas técnicas e projetos integradores em um acervo técnico de alta qualidade (Blog + LinkedIn).

---

## 📂 2. Estrutura Centralizada do Projeto (`blog-portfólio/`)

Todo o fluxo de publicação e automação fica concentrado no diretório `blog-portfólio/`:

```text
blog-portfólio/
├── .env                  # Chaves da API do Notion (NOTION_API_KEY e NOTION_PAGE_ID)
├── blog/                 # Repositório do Blog no GitHub Pages (Jekyll Chirpy)
│   ├── _posts/           # Artigos prontos formatados em Markdown (.md)
│   └── assets/img/posts/ # Imagens e esquemas gráficos dos artigos
├── rascunhos/            # Rascunhos ordenados em Markdown (ex: 01-uc1-..., 02-uc1-...)
└── scripts/              # Automação em Python
    ├── notion_sync.py    # Sincroniza páginas do Notion -> Jekyll _posts/
    └── linkedin_auth.py  # Autenticador OAuth2 do LinkedIn
```

---

## 🔄 3. O Fluxo de Publicação em 4 Etapas

```mermaid
flowchart LR
    A["1. Notion (Kanban)<br/>Gestão & Rascunhos"] -->|notion_sync.py| B["2. Rascunhos / _posts<br/>Formatação & Imagens"]
    B -->|Git Push| C["3. GitHub Pages<br/>henriquefreire.github.io"]
    C -->|Link no 1º Comentário| D["4. LinkedIn (1 post/dia)<br/>Carrossel + Autoridade"]
```

1. **Notion (Central Interna)**: Rascunhos e controle no banco de dados `TR - Fluxo de posts`.
2. **Sincronização & Formatação (`notion_sync.py`)**:
   * O script lê posts marcados como `Pronto` ou `Pronto p/ Sync`.
   * Converte blocos ricos do Notion (citações, callouts 💡, imagens, código, KaTeX) em Markdown Jekyll com Frontmatter YAML.
3. **Publicação no Blog (GitHub Pages)**:
   * Arquivos salvos em `blog-portfólio/blog/_posts/`.
   * Imagens organizadas em `blog-portfólio/blog/assets/img/posts/`.
   * Deploy automático via `git push` no repositório do blog.
4. **Divulgação no LinkedIn**:
   * **Frequência**: 1 post estratégico por dia (7 dias por semana, incluindo finais de semana e feriados) para tirar o atraso das UCs (UC1, UC2, UC6).
   * **Boas Práticas**: Post em formato texto ou carrossel PDF direto no LinkedIn, com o link completo do blog no **1º comentário**.

---

## ⚠️ 4. Cuidados Éticos e Regulatórios na Radiologia

Ao gerar ou revisar qualquer artigo para publicação:

1. **LGPD e Anonimização Total**: NUNCA publicar nomes de pacientes, datas de nascimento, números de prontuário, laudos reais, nomes de instituições hospitalares ou **nomes de professores e docentes** nos posts e rascunhos públicos para preservar integralmente a privacidade individual. Utilizar sempre referências institucionais (ex: *"nas aulas práticas da UC1 no laboratório do Senac"*).
2. **Direitos de Imagem**: Fotos de visitas técnicas (ex: UNICAMP) ou de aulas não devem expor áreas restritas nem rostos de terceiros sem permissão.
3. **Rigor Técnico e Fontes**: Citar sempre referências consolidadas da literatura radiológica (Bontrager, Bushong, Biasoli, diretrizes da CNEN e ANVISA/RDC 611).
4. **Proteção Radiológica**: Enfatizar sempre a biossegurança e o Princípio ALARA (*As Low As Reasonably Achievable*). Lembrar que aventais de chumbo **nunca devem ser dobrados**.

---

## 🛠️ 5. Comandos Úteis para o Antigravity CLI

* **Sincronizar Rascunhos Locais com o Kanban do Notion**:
  ```bash
  python3 blog-portfólio/scripts/upload_to_notion.py
  ```
* **Sincronizar Páginas Prontas do Notion com o Blog**:
  ```bash
  python3 blog-portfólio/scripts/notion_sync.py
  ```
* **Formatação de Fórmulas Matemáticas (KaTeX)**:
  Fórmulas operacionais (como cálculo de kV: $kV = 2e + C$) devem usar a sintaxe KaTeX de cifrão duplo ou cifrão simples.
