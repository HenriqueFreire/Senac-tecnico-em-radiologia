#!/usr/bin/env python3
"""
upload_to_notion.py
Sincroniza rascunhos locais (Markdown) para o banco de dados Kanban do Notion (TR - Fluxo de posts).
Garante atualização sem duplicatas, paginação completa, limpeza de blocos antigos e atualização de status (Rascunho no blog / Postado no blog / Postado no LinkedIn).
"""

import os
import sys
import glob
import json
import urllib.request
import urllib.parse
import urllib.error
import re

def load_env():
    env_paths = [
        os.path.join(os.path.dirname(__file__), "../.env"),
        os.path.join(os.path.dirname(__file__), "../../.env")
    ]
    api_key = os.environ.get("NOTION_API_KEY")
    database_id = os.environ.get("NOTION_PAGE_ID")
    
    for path in env_paths:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("NOTION_API_KEY="):
                        val = line.split("=", 1)[1].strip()
                        if val and val != "cole_seu_token_aqui":
                            api_key = val
                    elif line.startswith("NOTION_PAGE_ID="):
                        val = line.split("=", 1)[1].strip()
                        if val and val != "cole_seu_id_da_pagina_ou_banco_aqui":
                            database_id = val
    return api_key, database_id

API_KEY, DATABASE_ID = load_env()
if not API_KEY or not DATABASE_ID:
    print("❌ Erro: NOTION_API_KEY ou NOTION_PAGE_ID não configurados no arquivo .env.")
    sys.exit(1)

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Notion-Version": "2022-06-28",
    "Content-Type": "application/json"
}

def make_request(url, data=None, method="POST"):
    body = json.dumps(data).encode("utf-8") if data is not None else None
    req = urllib.request.Request(url, data=body, headers=HEADERS, method=method)
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        err_content = e.read().decode("utf-8")
        print(f"Erro na requisição {url} ({e.code}): {err_content}")
        raise

def norm_key(title):
    # Remove prefixos comuns, caracteres especiais e normaliza
    t = re.sub(r"^(uc\d+[:\s—\-]+|visita técnica\s*[:—\-]*|projeto\s*[:—\-]*|blog\s*[:—\-]*|linkedin\s*[:—\-]*)+", "", title.lower(), flags=re.IGNORECASE)
    t = re.sub(r"[^a-zA-Z0-9]", "", t)
    return t[:30]

def get_existing_pages():
    url = f"https://api.notion.com/v1/databases/{DATABASE_ID}/query"
    pages = {}
    cursor = None
    
    while True:
        payload = {}
        if cursor:
            payload["start_cursor"] = cursor
        data = make_request(url, data=payload)
        
        for item in data.get("results", []):
            if item.get("archived"):
                continue
            pid = item["id"]
            props = item["properties"]
            title_list = props.get("Name", {}).get("title", [])
            title = "".join([t.get("plain_text", "") for t in title_list]).strip()
            status = props.get("Status", {}).get("status", {}).get("name", "Rascunho")
            if title:
                pages[norm_key(title)] = {"id": pid, "title": title, "status": status}
                # Also store raw normalized key
                raw_k = re.sub(r"[^a-zA-Z0-9]", "", title.lower())[:30]
                pages[raw_k] = {"id": pid, "title": title, "status": status}
                
        if not data.get("has_more"):
            break
        cursor = data.get("next_cursor")
        
    return pages

def markdown_to_blocks(md_text):
    blocks = []
    lines = md_text.split("\n")
    
    chunks = []
    curr = ""
    for line in lines:
        if len(curr) + len(line) + 1 > 1900:
            chunks.append(curr)
            curr = line + "\n"
        else:
            curr += line + "\n"
    if curr.strip():
        chunks.append(curr)
        
    for chunk in chunks[:90]:  # stay well under Notion limit
        blocks.append({
            "type": "code",
            "code": {
                "language": "markdown",
                "rich_text": [{"type": "text", "text": {"content": chunk}}]
            }
        })
    return blocks

def update_page_children(page_id, new_blocks):
    try:
        children_url = f"https://api.notion.com/v1/blocks/{page_id}/children"
        data = make_request(children_url, method="GET")
        for b in data.get("results", []):
            bid = b["id"]
            make_request(f"https://api.notion.com/v1/blocks/{bid}", method="DELETE")
    except Exception as e:
        print(f"   ⚠️ Aviso ao limpar blocos antigos: {e}")
        
    if new_blocks:
        make_request(f"https://api.notion.com/v1/blocks/{page_id}/children", data={"children": new_blocks}, method="PATCH")

def determine_status(fname, post_title):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    posts_dir = os.path.join(base_dir, "blog/_posts")
    linkedin_dir = os.path.join(base_dir, "linkedin")
    
    is_in_posts = os.path.exists(os.path.join(posts_dir, fname))
    # Check linkedin match by date or name
    date_prefix = fname[:10] if re.match(r"^\d{4}-\d{2}-\d{2}", fname) else ""
    is_in_linkedin = False
    if date_prefix and os.path.exists(linkedin_dir):
        matches = glob.glob(os.path.join(linkedin_dir, f"{date_prefix}*.md"))
        if matches:
            is_in_linkedin = True
            
    if is_in_posts and is_in_linkedin:
        return "Postado no LinkedIn"
    elif is_in_posts:
        return "Postado no blog"
    else:
        return "Rascunho no blog"

def sync_drafts():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    rascunhos_dir = os.path.join(base_dir, "rascunhos")
    md_files = sorted(glob.glob(os.path.join(rascunhos_dir, "*.md")))
    
    print("==================================================")
    print(f"🚀 SINCRONIZADOR DE RASCUNHOS -> KANBAN DO NOTION")
    print(f"📦 Encontrados {len(md_files)} rascunhos em rascunhos/")
    print("==================================================\n")
    
    existing = get_existing_pages()
    print(f"📋 Total de chaves ativas no Notion: {len(existing)}\n")
    
    for fpath in md_files:
        fname = os.path.basename(fpath)
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()
            
        title_match = re.search(r"^title:\s*['\"]?(.*?)['\"]?$", content, re.MULTILINE)
        if title_match:
            post_title = title_match.group(1).strip()
        else:
            post_title = fname.replace(".md", "")
            
        card_title = post_title
        key = norm_key(card_title)
        raw_k = re.sub(r"[^a-zA-Z0-9]", "", card_title.lower())[:30]
        
        matched_info = existing.get(key) or existing.get(raw_k)
        blocks = markdown_to_blocks(content)
        target_status = determine_status(fname, card_title)
        
        if matched_info:
            matched_pid = matched_info["id"]
            current_status = matched_info.get("status")
            status_to_set = target_status
            
            print(f"🔄 [{status_to_set.upper()}] Atualizando: '{card_title[:55]}...'")
            url = f"https://api.notion.com/v1/pages/{matched_pid}"
            make_request(url, data={
                "properties": {
                    "Name": {"title": [{"text": {"content": card_title}}]},
                    "Status": {"status": {"name": status_to_set}}
                }
            }, method="PATCH")
            update_page_children(matched_pid, blocks)
            print(f"   └── ✅ Sincronizado com status '{status_to_set}'\n")
        else:
            print(f"✨ [{target_status.upper()}] Criando: '{card_title[:55]}...'")
            url = "https://api.notion.com/v1/pages"
            page_data = {
                "parent": {"database_id": DATABASE_ID},
                "properties": {
                    "Name": {"title": [{"text": {"content": card_title}}]},
                    "Status": {"status": {"name": target_status}}
                },
                "children": blocks
            }
            new_page = make_request(url, data=page_data)
            existing[key] = {"id": new_page.get("id"), "title": card_title, "status": target_status}
            print(f"   └── ✅ Criado com sucesso (ID: {new_page.get('id')})\n")

    print("==================================================")
    print("🎉 Sincronização com o Notion concluída com sucesso!")
    print("==================================================")

if __name__ == "__main__":
    sync_drafts()
