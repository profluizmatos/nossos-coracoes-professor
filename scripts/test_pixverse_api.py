#!/usr/bin/env python3
"""
Script para testar a API do PixVerse com prompts otimizados
Baseado na análise do vídeo de referência do usuário
"""

import requests
import json
import time
import uuid
from pathlib import Path

# Configurações da API
API_KEY = "sk-2a38c92bb4eafcfdc65f75d65832123d"
BASE_URL = "https://app-api.pixverse.ai/openapi/v2"

# Headers padrão
def get_headers():
    return {
        "API-KEY": API_KEY,
        "Ai-trace-id": str(uuid.uuid4()),
        "Content-Type": "application/json"
    }

def upload_image(image_path):
    """
    Faz upload da imagem e retorna o img_id
    """
    url = f"{BASE_URL}/image/upload"
    
    headers = {
        "API-KEY": API_KEY,
        "Ai-trace-id": str(uuid.uuid4())
    }
    
    with open(image_path, 'rb') as f:
        files = {'image': f}
        response = requests.post(url, headers=headers, files=files)
    
    if response.status_code == 200:
        data = response.json()
        if data.get("ErrCode") == 0:
            return data["Resp"]["img_id"]
        else:
            print(f"Erro no upload: {data.get('ErrMsg')}")
            return None
    else:
        print(f"Erro HTTP no upload: {response.status_code}")
        return None

def generate_video(img_id, prompt, negative_prompt="", style="", duration=5, quality="540p", model="v4.5"):
    """
    Gera vídeo a partir da imagem
    """
    url = f"{BASE_URL}/video/img/generate"
    
    payload = {
        "duration": duration,
        "img_id": img_id,
        "model": model,
        "motion_mode": "normal",
        "prompt": prompt,
        "quality": quality,
        "seed": 42  # Usando seed fixo para reprodutibilidade
    }
    
    # Adicionar parâmetros opcionais se fornecidos
    if negative_prompt:
        payload["negative_prompt"] = negative_prompt
    if style:
        payload["style"] = style
    
    response = requests.post(url, headers=get_headers(), json=payload)
    
    if response.status_code == 200:
        data = response.json()
        if data.get("ErrCode") == 0:
            return data["Resp"]["video_id"]
        else:
            print(f"Erro na geração: {data.get('ErrMsg')}")
            return None
    else:
        print(f"Erro HTTP na geração: {response.status_code}")
        print(f"Resposta: {response.text}")
        return None

def check_video_status(video_id):
    """
    Verifica o status do vídeo
    """
    url = f"{BASE_URL}/video/result/{video_id}"
    
    response = requests.get(url, headers=get_headers())
    
    if response.status_code == 200:
        data = response.json()
        if data.get("ErrCode") == 0:
            return data["Resp"]
        else:
            print(f"Erro ao verificar status: {data.get('ErrMsg')}")
            return None
    else:
        print(f"Erro HTTP ao verificar status: {response.status_code}")
        return None

def wait_for_completion(video_id, max_wait_time=300):
    """
    Aguarda a conclusão do vídeo
    """
    start_time = time.time()
    
    while time.time() - start_time < max_wait_time:
        status_data = check_video_status(video_id)
        
        if status_data:
            status = status_data.get("status")
            
            if status == 1:  # Geração bem-sucedida
                return status_data
            elif status == 7:  # Falha na moderação
                print("Vídeo rejeitado pela moderação de conteúdo")
                return None
            elif status == 8:  # Falha na geração
                print("Falha na geração do vídeo")
                return None
            elif status == 5:  # Em progresso
                print(f"Vídeo em processamento... (tempo decorrido: {int(time.time() - start_time)}s)")
                time.sleep(10)
            else:
                print(f"Status desconhecido: {status}")
                time.sleep(10)
        else:
            print("Erro ao verificar status, tentando novamente...")
            time.sleep(10)
    
    print("Tempo limite excedido")
    return None

def download_video(url, filename):
    """
    Baixa o vídeo gerado
    """
    response = requests.get(url)
    
    if response.status_code == 200:
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"Vídeo salvo como: {filename}")
        return True
    else:
        print(f"Erro ao baixar vídeo: {response.status_code}")
        return False

def main():
    """
    Função principal para testar a API
    """
    # Caminho da imagem
    image_path = "/home/ubuntu/upload/3.png"
    
    # Prompts otimizados baseados na análise
    prompts = [
        {
            "name": "movimento_sutil_cenario",
            "prompt": "Gentle clouds drifting slowly across the rainbow sky, sparkling particles twinkling like stars, colorful flowers swaying softly in a warm breeze, butterflies gracefully flying around the magical garden",
            "negative_prompt": "fast motion, abrupt changes, distorted faces, low quality, blurry",
            "style": ""
        },
        {
            "name": "interacao_personagens",
            "prompt": "Pedro gently moving his hands in sign language while Lara opens her arms for a warm hug, both children smiling joyfully in the enchanted flower garden",
            "negative_prompt": "aggressive movements, sad expressions, dark atmosphere, low quality",
            "style": ""
        },
        {
            "name": "atmosfera_magica",
            "prompt": "Magical sparkles floating gently through the air, heart-shaped clouds slowly moving, rainbow colors softly shifting, creating a dreamy and inclusive atmosphere",
            "negative_prompt": "harsh lighting, rapid movements, scary elements, low quality",
            "style": ""
        }
    ]
    
    print("=== TESTE DA API PIXVERSE ===")
    print(f"Fazendo upload da imagem: {image_path}")
    
    # Upload da imagem
    img_id = upload_image(image_path)
    
    if not img_id:
        print("Falha no upload da imagem. Encerrando.")
        return
    
    print(f"Upload bem-sucedido! img_id: {img_id}")
    
    # Testar cada prompt
    for i, prompt_config in enumerate(prompts, 1):
        print(f"\n--- TESTE {i}: {prompt_config['name']} ---")
        print(f"Prompt: {prompt_config['prompt']}")
        
        # Gerar vídeo
        video_id = generate_video(
            img_id=img_id,
            prompt=prompt_config['prompt'],
            negative_prompt=prompt_config['negative_prompt'],
            style=prompt_config['style']
        )
        
        if not video_id:
            print(f"Falha na geração do vídeo {i}")
            continue
        
        print(f"Vídeo {i} iniciado! video_id: {video_id}")
        
        # Aguardar conclusão
        result = wait_for_completion(video_id)
        
        if result and result.get("url"):
            # Baixar vídeo
            filename = f"/home/ubuntu/video_{prompt_config['name']}.mp4"
            if download_video(result["url"], filename):
                print(f"✅ Vídeo {i} concluído com sucesso!")
            else:
                print(f"❌ Erro ao baixar vídeo {i}")
        else:
            print(f"❌ Falha na geração do vídeo {i}")
        
        # Pausa entre gerações para evitar rate limiting
        if i < len(prompts):
            print("Aguardando antes do próximo teste...")
            time.sleep(5)
    
    print("\n=== TESTES CONCLUÍDOS ===")

if __name__ == "__main__":
    main()
