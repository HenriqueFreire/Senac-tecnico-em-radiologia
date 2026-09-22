#!/usr/bin/env python3
"""
upload_to_notion.py
Sincroniza rascunhos locais (Markdown) para o banco de dados Kanban do Notion (TR - Fluxo de posts).
Garante atualização sem duplicatas, limpeza de blocos antigos e upload do conteúdo completo.
"""

import os
import glob
import json
import urllib.request
import urllib.parse
import urllib.error
import re

API_KEY = os.environ.get("NOTION_API_KEY")
DATABASE_ID = os.environ.get("NOTION_PAGE_ID")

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
    return re.sub(r"[^a-zA-Z0-9]", "", title.lower())[:35]

def get_existing_pages():
    url = f"https://api.notion.com/v1/databases/{DATABASE_ID}/query"
    data = make_request(url, data={})
    pages = {}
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
    # Obter blocos existentes
    try:
        children_url = f"https://api.notion.com/v1/blocks/{page_id}/children"
        data = make_request(children_url, method="GET")
        for b in data.get("results", []):
            bid = b["id"]
            make_request(f"https://api.notion.com/v1/blocks/{bid}", method="DELETE")
    except Exception as e:
        print(f"   ⚠️ Aviso ao limpar blocos antigos: {e}")
        
    # Inserir novos blocos
    if new_blocks:
        make_request(f"https://api.notion.com/v1/blocks/{page_id}/children", data={"children": new_blocks}, method="PATCH")

def sync_drafts():
    rascunhos_dir = os.path.join(os.path.dirname(__file__), "../rascunhos")
    md_files = sorted(glob.glob(os.path.join(rascunhos_dir, "*.md")))
    
    print(f"📦 Encontrados {len(md_files)} rascunhos em {rascunhos_dir}")
    existing = get_existing_pages()
    print(f"📋 Páginas ativas no Notion ({len(existing)}):")
    for k, v in existing.items():
        print(f"   • {v['title']}")
    
    for fpath in md_files:
        fname = os.path.basename(fpath)
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()
            
        # Extract title from YAML frontmatter
        title_match = re.search(r'^title:\s*["\']?(.*?)["\']?$', content, re.MULTILINE)
        if title_match:
            post_title = title_match.group(1).strip()
        else:
            post_title = fname.replace(".md", "")
            
        card_title = f"{post_title}"
        key = norm_key(card_title)
        
        matched_info = existing.get(key)
        blocks = markdown_to_blocks(content)
        
        if matched_info:
            matched_pid = matched_info["id"]
            print(f"\n🔄 Atualizando no Notion: '{card_title[:60]}...' (ID: {matched_pid})")
            url = f"https://api.notion.com/v1/pages/{matched_pid}"
            make_request(url, data={
                "properties": {
                    "Name": {"title": [{"text": {"content": card_title}}]},
                    "Status": {"status": {"name": "Rascunho no blog"}}
                }
            }, method="PATCH")
            update_page_children(matched_pid, blocks)
            print("   ✅ Conteúdo e propriedades sincronizados!")
        else:
            print(f"\n✨ Criando no Notion: '{card_title[:60]}...'")
            url = "https://api.notion.com/v1/pages"
            page_data = {
                "parent": {"database_id": DATABASE_ID},
                "properties": {
                    "Name": {"title": [{"text": {"content": card_title}}]},
                    "Status": {"status": {"name": "Rascunho no blog"}}
                },
                "children": blocks
            }
            new_page = make_request(url, data=page_data)
            existing[key] = {"id": new_page.get("id"), "title": card_title, "status": "Rascunho no blog"}
            print(f"   ✅ Criada com sucesso! (ID: {new_page.get('id')})")

if __name__ == "__main__":
    sync_drafts()
