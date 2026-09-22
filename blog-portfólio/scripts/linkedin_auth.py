#!/usr/bin/env python3
import os
import sys
import json
import urllib.request
import urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler

# Redirecionamento local para capturar o código do OAuth
REDIRECT_URI = "http://localhost:8000/callback"
PORT = 8000

def get_env_paths():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return [
        os.path.join(base_dir, "blog-portfólio/.env"),
        os.path.join(base_dir, "blog/.env"),
        os.path.join(base_dir, ".env")
    ]

def load_env():
    env = {}
    for path in get_env_paths():
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#') and '=' in line:
                        k, v = line.split('=', 1)
                        env[k.strip()] = v.strip()
    return env

def save_to_env(key_values):
    for path in get_env_paths():
        if os.path.exists(path):
            lines = []
            with open(path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            existing_keys = set()
            new_lines = []
            for line in lines:
                matched = False
                for k, v in key_values.items():
                    if line.startswith(f"{k}="):
                        new_lines.append(f"{k}={v}\n")
                        existing_keys.add(k)
                        matched = True
                        break
                if not matched:
                    new_lines.append(line)
            
            for k, v in key_values.items():
                if k not in existing_keys:
                    new_lines.append(f"{k}={v}\n")
            
            with open(path, 'w', encoding='utf-8') as f:
                f.writelines(new_lines)
            print(f"✅ Atualizado: {path}")

class OAuthCallbackHandler(BaseHTTPRequestHandler):
    auth_code = None

    def do_GET(self):
        query = urllib.parse.urlparse(self.path).query
        params = urllib.parse.parse_qs(query)
        
        if 'code' in params:
            OAuthCallbackHandler.auth_code = params['code'][0]
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write("""
                <html>
                <body style="font-family: sans-serif; text-align: center; padding-top: 50px;">
                    <h1 style="color: #0077b5;">✅ Autenticação com LinkedIn Concluída!</h1>
                    <p>O token de acesso está sendo gerado. Você já pode fechar esta aba e retornar ao terminal do Antigravity CLI.</p>
                </body>
                </html>
            """.encode('utf-8'))
        else:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b"Erro: Codigo de autorizacao nao encontrado.")

    def log_message(self, format, *args):
        return  # Silencia logs padrão do HTTP server

def exchange_code_for_token(client_id, client_secret, code):
    token_url = "https://www.linkedin.com/oauth/v2/accessToken"
    data = urllib.parse.urlencode({
        'grant_type': 'authorization_code',
        'code': code,
        'redirect_uri': REDIRECT_URI,
        'client_id': client_id,
        'client_secret': client_secret
    }).encode('utf-8')

    req = urllib.request.Request(token_url, data=data, headers={
        'Content-Type': 'application/x-www-form-urlencoded'
    })

    try:
        with urllib.request.urlopen(req) as resp:
            res_data = json.loads(resp.read().decode('utf-8'))
            return res_data.get('access_token')
    except Exception as e:
        print(f"❌ Erro ao trocar código pelo token: {e}")
        return None

def get_user_person_id(access_token):
    # Obtém o URN do usuário autenticado via OIDC /userinfo
    userinfo_url = "https://api.linkedin.com/v2/userinfo"
    req = urllib.request.Request(userinfo_url, headers={
        'Authorization': f'Bearer {access_token}'
    })
    try:
        with urllib.request.urlopen(req) as resp:
            user_data = json.loads(resp.read().decode('utf-8'))
            return user_data.get('sub') # Exemplo: ID único da pessoa
    except Exception as e:
        print(f"⚠️ Não foi possível obter o ID de usuário via /userinfo: {e}")
        return None

def main():
    print("=" * 60)
    print("🔑 AUTENTICAÇÃO LINKEDIN OAUTH2 - ANTIGRAVITY CLI")
    print("=" * 60)

    env = load_env()
    client_id = env.get('LINKEDIN_CLIENT_ID')
    client_secret = env.get('LINKEDIN_CLIENT_SECRET')

    if not client_id or not client_secret or client_id == 'seu_client_id' or client_secret == 'seu_client_secret':
        print("❌ LINKEDIN_CLIENT_ID ou LINKEDIN_CLIENT_SECRET não configurados no .env!")
        print("Adicione Client ID e Client Secret ao seu arquivo .env antes de executar este script.")
        sys.exit(1)

    scope = "w_member_social openid profile email"
    auth_url = f"https://www.linkedin.com/oauth/v2/authorization?response_type=code&client_id={client_id}&redirect_uri={urllib.parse.quote(REDIRECT_URI)}&scope={urllib.parse.quote(scope)}"

    print("\n👉 Passo 1: Abra o seguinte link no seu navegador para autorizar:")
    print("-" * 60)
    print(auth_url)
    print("-" * 60)
    print("\n⏳ Aguardando autorização no navegador (rodando servidor local na porta 8000)...")

    httpd = HTTPServer(('localhost', PORT), OAuthCallbackHandler)
    while OAuthCallbackHandler.auth_code is None:
        httpd.handle_request()

    code = OAuthCallbackHandler.auth_code
    print("\n✅ Código de autorização recebido!")
    print("🔄 Solicitando Access Token ao LinkedIn...")

    access_token = exchange_code_for_token(client_id, client_secret, code)

    if access_token:
        print("🎉 Access Token gerado com sucesso!")
        person_id = get_user_person_id(access_token)
        
        save_dict = {
            'LINKEDIN_ACCESS_TOKEN': access_token
        }
        if person_id:
            save_dict['LINKEDIN_PERSON_ID'] = person_id
            print(f"👤 ID do Perfil LinkedIn (sub): {person_id}")

        save_to_env(save_dict)
        print("\n✨ Tudo pronto! O token foi armazenado com segurança no arquivo .env.")
    else:
        print("❌ Falha na geração do Access Token.")

if __name__ == "__main__":
    main()
