#!/usr/bin/env python3
"""
Script para gerar 12 clipes de 5s da música "Nossos Corações de Professor"
Usando API PixVerse V5, 540p, 45 créditos cada
"""

import requests
import json
import time
import uuid
from pathlib import Path

# Configurações da API
API_KEY = "sk-2a38c92bb4eafcfdc65f75d65832123d"
BASE_URL = "https://app-api.pixverse.ai/openapi/v2"

# Definição dos 12 clipes
CLIPS = [
    {
        "id": 1,
        "verse": "Com giz e lousa, a gente ensina",
        "image": "/home/ubuntu/upload/1000183077.png",  # Sala de aula moderna
        "prompt": "Teacher writing on whiteboard with chalk, gentle hand movements, educational materials floating softly, warm classroom lighting with subtle sparkles"
    },
    {
        "id": 2,
        "verse": "Mas com o coração, a gente ilumina!",
        "image": "/home/ubuntu/upload/luiz_celestial_v2.png",  # Luiz
        "prompt": "Luiz with arms open wide, golden heart-shaped lights emanating from his chest, warm celestial glow expanding, loving expression with gentle smile"
    },
    {
        "id": 3,
        "verse": "Somos pais da Lulu, e também professores",
        "image": "/home/ubuntu/upload/juliana_celestial_v2.png",  # Juliana
        "prompt": "Juliana placing hand on heart with pride, gentle nod, warm golden light surrounding her, books and teaching materials floating softly in background"
    },
    {
        "id": 4,
        "verse": "Plantando sementes, colhendo amores!",
        "image": "/home/ubuntu/upload/1000183079.png",  # Jardim
        "prompt": "Garden scene with small plants growing taller, butterflies flying gently, watering can pouring sparkles, heart-shaped flowers blooming slowly"
    },
    {
        "id": 5,
        "verse": "Na sala de aula, ou em casa a brincar",
        "image": "/home/ubuntu/upload/1000183075.png",  # Casa
        "prompt": "Cozy home scene with toys moving gently, books opening softly, colorful blocks stacking themselves, warm family atmosphere with floating hearts"
    },
    {
        "id": 6,
        "verse": "Cada criança é um mundo, pra gente amar!",
        "image": "/home/ubuntu/upload/1000183073.png",  # Sala inclusiva
        "prompt": "Inclusive classroom with diverse children illustrations on blackboard coming to life, wheelchair gently rocking, rainbow colors flowing softly"
    },
    {
        "id": 7,
        "verse": "Com jeitos e ritmos, todos vão aprender",
        "image": "/home/ubuntu/upload/lulu_estilo_1.png",  # Lulu
        "prompt": "Lulu sitting peacefully with gentle swaying motion, soft smile, colorful learning materials floating around her, warm inclusive atmosphere"
    },
    {
        "id": 8,
        "verse": "Nosso maior presente é ver você crescer!",
        "image": "/home/ubuntu/upload/1000183079.png",  # Jardim
        "prompt": "Plants growing from seedlings to flowers in time-lapse, gift boxes opening with golden light, growth charts rising gently, celebration sparkles"
    },
    {
        "id": 9,
        "verse": "Pra cada desafio, um novo olhar",
        "image": "/home/ubuntu/upload/luiz_celestial_v2.png",  # Luiz
        "prompt": "Luiz looking thoughtfully upward, eyes sparkling with wisdom, puzzle pieces floating and connecting, lightbulb moments with gentle glow"
    },
    {
        "id": 10,
        "verse": "Se a mão não alcança, a gente estende a nossa",
        "image": "/home/ubuntu/upload/juliana_celestial_v2.png",  # Juliana
        "prompt": "Juliana extending her hand forward with caring gesture, helping hands appearing as golden silhouettes, bridge of light connecting hearts"
    },
    {
        "id": 11,
        "verse": "Não há barreiras pro amor e pro saber",
        "image": "/home/ubuntu/upload/1000183073.png",  # Sala inclusiva
        "prompt": "Barriers dissolving into golden particles, books opening with knowledge flowing out as light streams, accessibility symbols glowing warmly"
    },
    {
        "id": 12,
        "verse": "Com a Lulu, a gente ensina a inclusão!",
        "image": "/home/ubuntu/upload/lulu_estilo_1.png",  # Lulu
        "prompt": "Lulu surrounded by diverse children silhouettes holding hands in circle, rainbow bridge forming above, hearts floating with inclusion message"
    }
]

def get_headers():
    return {
        "API-KEY": API_KEY,
        "Ai-trace-id": str(uuid.uuid4()),
        "Content-Type": "application/json"
    }

def upload_image(image_path):
    """Upload image and return img_id"""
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
    
    raise Exception(f"Upload error: {response.text}")

def generate_video(img_id, prompt, clip_id):
    """Generate video using PixVerse API"""
    url = f"{BASE_URL}/video/img/generate"
    
    payload = {
        "duration": 5,  # 5 segundos
        "img_id": img_id,
        "model": "v5",  # Modelo V5
        "motion_mode": "normal",
        "quality": "540p",  # 540p para upscaling
        "prompt": prompt,
        "negative_prompt": "blurry, low quality, distorted, static, frozen, fast motion, abrupt changes, scary, dark"
    }
    
    response = requests.post(url, headers=get_headers(), json=payload)
    
    if response.status_code == 200:
        data = response.json()
        if data.get("ErrCode") == 0:
            return data["Resp"]["video_id"]
    
    raise Exception(f"Generation error for clip {clip_id}: {response.text}")

def check_video_status(video_id):
    """Check video generation status"""
    url = f"{BASE_URL}/video/result/{video_id}"
    response = requests.get(url, headers=get_headers())
    
    if response.status_code == 200:
        data = response.json()
        if data.get("ErrCode") == 0:
            return data["Resp"]
    
    return None

def wait_for_completion(video_id, clip_id, max_wait=300):
    """Wait for video completion"""
    start_time = time.time()
    
    while time.time() - start_time < max_wait:
        status_data = check_video_status(video_id)
        
        if status_data:
            status = status_data.get("status")
            elapsed = int(time.time() - start_time)
            
            if status == 1:  # Success
                return status_data
            elif status == 7:  # Moderation failed
                print(f"❌ Clip {clip_id}: Rejected by moderation")
                return None
            elif status == 8:  # Generation failed
                print(f"❌ Clip {clip_id}: Generation failed")
                return None
            elif status == 5:  # In progress
                print(f"⏳ Clip {clip_id}: Processing... ({elapsed}s)")
                time.sleep(10)
        else:
            time.sleep(10)
    
    print(f"⏰ Clip {clip_id}: Timeout")
    return None

def download_video(url, filename):
    """Download generated video"""
    response = requests.get(url)
    if response.status_code == 200:
        with open(filename, 'wb') as f:
            f.write(response.content)
        return True
    return False

def main():
    print("🎬 INICIANDO PRODUÇÃO DOS 12 CLIPES")
    print("📊 Configuração: V5, 540p, 5s, 45 créditos cada")
    print("💰 Total: 540 créditos (12 × 45)")
    print("=" * 50)
    
    results = []
    
    for clip in CLIPS:
        print(f"\n🎵 CLIPE {clip['id']}/12: {clip['verse']}")
        print(f"🖼️  Imagem: {Path(clip['image']).name}")
        print(f"📝 Prompt: {clip['prompt'][:60]}...")
        
        try:
            # Upload da imagem
            print("📤 Fazendo upload da imagem...")
            img_id = upload_image(clip['image'])
            print(f"✅ Upload OK! img_id: {img_id}")
            
            # Gerar vídeo
            print("🎬 Iniciando geração do vídeo...")
            video_id = generate_video(img_id, clip['prompt'], clip['id'])
            print(f"🚀 Vídeo iniciado! video_id: {video_id}")
            
            # Aguardar conclusão
            result = wait_for_completion(video_id, clip['id'])
            
            if result and result.get("url"):
                # Download
                filename = f"/home/ubuntu/clip_{clip['id']:02d}_{clip['verse'][:20].replace(' ', '_').replace(',', '').replace('!', '')}.mp4"
                if download_video(result["url"], filename):
                    print(f"✅ Clip {clip['id']} concluído: {filename}")
                    results.append({
                        "clip_id": clip['id'],
                        "verse": clip['verse'],
                        "filename": filename,
                        "status": "success"
                    })
                else:
                    print(f"❌ Erro no download do clip {clip['id']}")
                    results.append({"clip_id": clip['id'], "status": "download_failed"})
            else:
                print(f"❌ Falha na geração do clip {clip['id']}")
                results.append({"clip_id": clip['id'], "status": "generation_failed"})
                
        except Exception as e:
            print(f"❌ Erro no clip {clip['id']}: {str(e)}")
            results.append({"clip_id": clip['id'], "status": "error", "error": str(e)})
        
        # Pausa entre clipes
        if clip['id'] < 12:
            print("⏸️  Pausa de 3s antes do próximo clipe...")
            time.sleep(3)
    
    # Relatório final
    print("\n" + "=" * 50)
    print("📊 RELATÓRIO FINAL")
    print("=" * 50)
    
    successful = [r for r in results if r.get("status") == "success"]
    failed = [r for r in results if r.get("status") != "success"]
    
    print(f"✅ Clipes bem-sucedidos: {len(successful)}/12")
    print(f"❌ Clipes com falha: {len(failed)}/12")
    
    if successful:
        print("\n🎬 CLIPES GERADOS:")
        for result in successful:
            print(f"   {result['clip_id']:2d}. {result['verse']}")
    
    if failed:
        print("\n❌ CLIPES COM FALHA:")
        for result in failed:
            print(f"   {result['clip_id']:2d}. Status: {result['status']}")
    
    print(f"\n💰 Créditos utilizados: {len(successful) * 45}")
    print("🎉 PRODUÇÃO FINALIZADA!")

if __name__ == "__main__":
    main()
