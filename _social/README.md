# Banco de postagens orgânicas do Blockscend (30 dias)

Conteúdo pronto para Instagram (@blockscend.game) e TikTok: 1 postagem por dia, do dia 1 ao dia 30.

## Estrutura

```
_social/
  posts.json      lista das 30 postagens (ordem dos dias)
  media/          arquivos de mídia de cada dia
  README.md       este arquivo
```

## Mídias (pasta media/)

- Vídeos: `diaNN.mp4`, vertical 1080x1920, 30 fps, H.264 + AAC 64 kbps (trilha do trailer oficial), de 8 a 17 segundos, no máximo 3,5 MB cada. Servem para Reels e TikTok.
- Foto única: `diaNN.jpg`, 1080x1350 (4:5), no máximo 1,5 MB.
- Carrossel: `diaNN_1.jpg`, `diaNN_2.jpg`... na ordem em que devem aparecer, 1080x1350.
- Os textos dos vídeos ficam longe da faixa de baixo (legenda e botões do TikTok/Reels).

## posts.json

Lista com 30 objetos, um por dia:

```json
{
  "dia": 1,
  "tipo": "video | foto | carrossel",
  "arquivos": ["media/dia01.mp4"],
  "legenda": "texto completo da legenda, já com chamada para ação e hashtags",
  "capa": "texto curto de capa (para a capa do Reels/TikTok ou título do post)",
  "tiktok_ok": true,
  "tema": "descrição curta do tema do dia (uso interno)"
}
```

- `arquivos`: caminhos relativos à pasta `_social/`. No carrossel, a ordem da lista é a ordem dos slides.
- `legenda`: a primeira linha é o gancho; depois vem o texto, a chamada para ação ("link na bio", "baixe grátis na Play Store") e de 5 a 10 hashtags. Pode ser usada igual nas duas redes.
- `tiktok_ok`: true em todos. Fotos e carrosséis entram no TikTok como "modo foto".
- `tema`: campo extra só para organização; pode ser ignorado na publicação.

## Resumo

- 24 vídeos, 3 fotos únicas (dias 8, 16 e 25) e 3 carrosséis (dias 3, 12 e 20).
- Posts para pais (modo criança e família): dias 5, 12, 21 e 28.
- Links: Play Store https://play.google.com/store/apps/details?id=com.navesgames.blockyrun e site https://blockscend.github.io (link na bio).

## Dicas de publicação

- No TikTok, vale trocar a trilha por um som em alta no próprio app (o vídeo já tem a trilha do trailer como base).
- Horários sugeridos: entre 12h e 13h ou entre 19h e 21h (horário de Brasília).
- Responder os comentários nas primeiras horas ajuda o alcance, principalmente nos posts que pedem comentário (dias 6, 9, 17, 19, 24, 29).
