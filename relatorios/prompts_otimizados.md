# Prompts Otimizados para API PixVerse

## Análise do Vídeo de Referência

Com base na análise dos frames do vídeo criado pelo usuário, identifiquei os seguintes elementos-chave:

### Características da Animação Original:
- **Movimento dos personagens:** Pedro fazendo gestos de Libras, Lara se aproximando para um abraço
- **Elementos dinâmicos:** Partículas brilhantes piscando, borboletas voando
- **Movimento sutil:** Nuvens se movendo lentamente no céu
- **Progressão narrativa:** Da comunicação individual para o abraço final
- **Duração:** 8 segundos (conforme dados técnicos)
- **Qualidade:** 4K (3840x2160) com 24fps

## Prompts Otimizados

### Prompt Principal (Baseado na Análise)
```
"Pedro gently moves his hands in sign language gestures while Lara approaches with open arms for a warm embrace. Sparkling particles twinkle in the air, colorful butterflies flutter around the flowers, and soft clouds drift slowly across the rainbow sky. The children's expressions show joy and friendship."
```

### Prompt Alternativo (Mais Focado no Movimento)
```
"Two children in a magical flower garden: the boy makes gentle hand gestures while the girl moves closer with welcoming arms. Glittering particles dance in the air, butterflies fly among vibrant flowers, and puffy clouds move peacefully in the colorful sky."
```

### Prompt Simplificado (Para Melhor Estabilidade)
```
"Children communicating and embracing in a flower garden with twinkling lights, flying butterflies, and slowly moving clouds in a rainbow sky."
```

## Parâmetros Recomendados

### Configuração Básica
```json
{
  "model": "v4.5",
  "duration": 8,
  "quality": "720p",
  "motion_mode": "normal",
  "negative_prompt": "static, frozen, no movement, blurry, low quality, distorted faces"
}
```

### Configuração Avançada (Com Movimento de Câmera)
```json
{
  "model": "v4.5",
  "duration": 8,
  "quality": "720p",
  "motion_mode": "normal",
  "camera_movement": "smooth_zoom_in",
  "negative_prompt": "static, frozen, no movement, blurry, low quality, distorted faces, scary, dark"
}
```

### Configuração para Teste Rápido
```json
{
  "model": "v4.5",
  "duration": 5,
  "quality": "540p",
  "motion_mode": "fast",
  "negative_prompt": "static, no movement, blurry"
}
```

## Estratégia de Implementação

1. **Primeiro Teste:** Usar o prompt principal com configuração básica
2. **Se bem-sucedido:** Experimentar com movimento de câmera
3. **Se houver problemas:** Usar o prompt simplificado
4. **Para variações:** Alterar o seed mantendo outros parâmetros

## Observações Técnicas

- **Duração:** O vídeo original tem 8 segundos, mas podemos começar com 5s para testes mais rápidos
- **Qualidade:** Começar com 720p para equilibrar qualidade e velocidade de processamento
- **Modelo:** v4.5 é recomendado para melhor qualidade de animação
- **Motion Mode:** "normal" é mais estável que "fast" para cenas complexas
