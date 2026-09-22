#!/usr/bin/env python3
"""
notion_sync.py
Ferramenta de Sincronização Inteligente entre o Kanban do Notion e o GitHub Pages.
"""

import os
import sys
import json
import re
import urllib.request

def load_env():
    env_paths = [
        os.path.join(os.path.dirname(__file__), '../blog-portfólio/.env'),
        os.path.join(os.path.dirname(__file__), '../blog/.env'),
        os.path.join(os.path.dirname(__file__), '../.env')
    ]
    api_key = None
    database_id = None
    
    for path in env_paths:
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line.startswith('NOTION_API_KEY='):
                        val = line.split('=', 1)[1].strip()
                        if val and val != 'cole_seu_token_aqui':
                            api_key = val
                    elif line.startswith('NOTION_PAGE_ID='):
                        val = line.split('=', 1)[1].strip()
                        if val and val != 'cole_seu_id_da_pagina_ou_banco_aqui':
                            database_id = val
        if api_key and database_id:
            break
    return api_key, database_id

def fetch_database_items(api_key, database_id):
    url = f"https://api.notion.com/v1/databases/{database_id}/query"
    req = urllib.request.Request(url, data=json.dumps({}).encode('utf-8'), headers={
        'Authorization': f'Bearer {api_key}',
        'Notion-Version': '2022-06-28',
        'Content-Type': 'application/json'
    })
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode('utf-8')).get('results', [])

def fetch_page_blocks(api_key, page_id):
    url = f"https://api.notion.com/v1/blocks/{page_id}/children"
    req = urllib.request.Request(url, headers={
        'Authorization': f'Bearer {api_key}',
        'Notion-Version': '2022-06-28'
    })
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode('utf-8')).get('results', [])

def slugify(text):
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '-', text).strip('-')
    return text

def convert_blocks_to_markdown(blocks):
    content = ""
    for b in blocks:
        btype = b.get('type')
        if btype == 'code':
            r_text = b.get('code', {}).get('rich_text', [])
            code_str = "".join([rt.get('plain_text', '') for rt in r_text])
            lang = b.get('code', {}).get('language', '')
            content += f"```{lang}\n{code_str}\n```\n\n"
        elif btype == 'paragraph':
            r_text = b.get('paragraph', {}).get('rich_text', [])
            p_str = "".join([rt.get('plain_text', '') for rt in r_text])
            if p_str.strip():
                content += p_str + '\n\n'
        elif btype in ['heading_1', 'heading_2', 'heading_3']:
            level = '#' * int(btype[-1])
            r_text = b.get(btype, {}).get('rich_text', [])
            h_str = "".join([rt.get('plain_text', '') for rt in r_text])
            content += f"{level} {h_str}\n\n"
        elif btype == 'bulleted_list_item':
            r_text = b.get('bulleted_list_item', {}).get('rich_text', [])
            l_str = "".join([rt.get('plain_text', '') for rt in r_text])
            content += f"* {l_str}\n"
        elif btype == 'numbered_list_item':
            r_text = b.get('numbered_list_item', {}).get('rich_text', [])
            l_str = "".join([rt.get('plain_text', '') for rt in r_text])
            content += f"1. {l_str}\n"
        elif btype == 'quote':
            r_text = b.get('quote', {}).get('rich_text', [])
            q_str = "".join([rt.get('plain_text', '') for rt in r_text])
            content += f"> {q_str}\n\n"
        elif btype == 'callout':
            r_text = b.get('callout', {}).get('rich_text', [])
            icon = b.get('callout', {}).get('icon', {}).get('emoji', '💡')
            c_str = "".join([rt.get('plain_text', '') for rt in r_text])
            content += f"> {icon} {c_str}\n\n"
        elif btype == 'divider':
            content += "---\n\n"
        elif btype == 'image':
            img_data = b.get('image', {})
            img_url = img_data.get('file', {}).get('url') or img_data.get('external', {}).get('url', '')
            caption_objs = img_data.get('caption', [])
            caption = caption_objs[0].get('plain_text', 'Imagem') if caption_objs else 'Imagem'
            if img_url:
                content += f"![{caption}]({img_url})\n\n"
    return content

def export_page_to_jekyll(api_key, page_id, title, target_dir):
    blocks = fetch_page_blocks(api_key, page_id)
    md_content = convert_blocks_to_markdown(blocks)
    
    date_match = re.search(r'date:\s*([0-9]{4}-[0-9]{2}-[0-9]{2})', md_content)
    date_prefix = date_match.group(1) if date_match else "2026-04-09"

    if not md_content.startswith('---'):
        md_content = f"---\ntitle: \"{title}\"\ndate: {date_prefix} 12:00:00 -0300\ncategories: [Radiologia, Estudos]\ntags: [radiologia, senac]\n---\n\n" + md_content

    slug = slugify(title)
    filename = f"{date_prefix}-{slug}.md"
    target_path = os.path.join(target_dir, filename)

    with open(target_path, 'w', encoding='utf-8') as f:
        f.write(md_content)

    return filename

def main():
    api_key, database_id = load_env()
    if not api_key or not database_id:
        print("❌ Erro: NOTION_API_KEY ou NOTION_PAGE_ID não configurados.")
        sys.exit(1)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(base_dir, '../blog/_posts'),
        os.path.join(base_dir, '../../henriquefreire.github.io/_posts')
    ]
    target_dir = candidates[0]
    for c in candidates:
        if os.path.exists(os.path.dirname(c)):
            target_dir = c
            break
    os.makedirs(target_dir, exist_ok=True)

    print("==================================================")
    print("📊 KANBAN NOTION -> GITHUB PAGES SYNC")
    print("==================================================\n")
    
    items = fetch_database_items(api_key, database_id)
    
    exported_count = 0
    pending_count = 0

    for idx, item in enumerate(items, 1):
        props = item.get('properties', {})
        name = "Sem título"
        status = "Sem status"
        
        for p in props.values():
            if p.get('type') == 'title':
                t_objs = p.get('title', [])
                if t_objs:
                    name = t_objs[0].get('plain_text', name)
            elif p.get('type') == 'status':
                s_obj = p.get('status')
                if s_obj:
                    status = s_obj.get('name', status)

        page_id = item.get('id')
        status_norm = status.lower()

        # Critérios para exportação automática:
        # Status "Pronto", "Pronto p/ Sync", "Publicado" ou posts do blog finalizados
        if status_norm in ["pronto", "pronto p/ sync", "publicado"] or "blog" in name.lower():
            fname = export_page_to_jekyll(api_key, page_id, name, target_dir)
            print(f"✅ [{status.upper()}] {name}")
            print(f"   └── Exportado para: _posts/{fname}\n")
            exported_count += 1
        else:
            print(f"⏳ [{status.upper()}] {name} (Ignorado no build por ser rascunho)\n")
            pending_count += 1

    print("==================================================")
    print(f"🎉 Sincronização concluída: {exported_count} post(s) exportado(s), {pending_count} rascunho(s) pendente(s).")
    print("==================================================")

if __name__ == "__main__":
    main()
