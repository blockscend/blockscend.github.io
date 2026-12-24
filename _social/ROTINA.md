# Rotina diária de postagem (Blockscend)

- Navegador: SEMPRE Claude in Chrome (PC de casa, "Browser 2", deviceId 588920ff-04bc-41aa-aa32-e9f08b9295ab), já logado no TikTok @blockscend.game e no Instagram @blockscend.game. Nunca usar o navegador do app (contas pessoais do Alexandre).
- Próximo post = menor "dia" em posts.json que ainda não está em publicados.json.
- Copiar as mídias para /home/claude/ antes do upload (file_upload do Chrome só aceita arquivos de /home/claude, até 3,8 MB por chamada; carrossel: um arquivo por vez se passar do limite).
- COMENTÁRIOS DESATIVADOS EM TODAS AS REDES (pedido do Alexandre): em todo post novo, desligar os comentários. TikTok: em 'Permitir aos usuários' DESMARCAR 'Comentário' antes de publicar (a conta também está com comentários só para 'Amigos'). Instagram: em 'Configurações avançadas' ligar 'Desativar comentários' antes de Compartilhar; depois de publicar, conferir no menu '...' do post que aparece 'Ativar comentários' (sinal de que estão desativados). YouTube: 'Comentários desativados' nos detalhes do Short.
- TikTok: https://www.tiktok.com/tiktokstudio/upload ; input file oculto; legenda no contenteditable (clicar no texto, ctrl+a, Delete, digitar; se perder letras iniciais, corrigir com ctrl+Home). Em "Exibir mais": ligar "Divulgue o conteúdo da publicação" e marcar "Sua marca". Publicar e confirmar "Publicar agora". Fotos/carrossel: aba "Fotos".
- Instagram: instagram.com > Postar > file input do diálogo > recorte 9:16 (vídeo) ou 4:5 (foto) > Avançar > Avançar > legenda (clicar, digitar, conferir início) > Compartilhar no topo do diálogo > esperar "Reel compartilhado"/"Post compartilhado".
- Depois: atualizar publicados.json, commit e push. (Não há comentários a responder: estão desativados.)
- Influenciadores: lista e status em _social/influenciadores.json. Mandar no máximo 5 DMs por dia pelo Instagram @blockscend.game (Chrome) para criadores brasileiros de jogos mobile com 5 mil a 100 mil seguidores, com o texto aprovado em _social/mensagem_influenciador.txt (trocar [nome]). Não repetir contato. Quando alguém aceitar, avisar o Alexandre (SendUserMessage + PushNotification) para enviar um código do Pacote Completo (promoção 'Influenciadores - Pacote Completo', 30 códigos, Play Console > Códigos promocionais).
- Banco acaba no dia 30: a partir do dia 25, produzir novos posts (scripts em _social/tools) priorizando os formatos com mais visualizações.

## Variedade e qualidade (pedido do Alexandre, 21/12)
- Alternar formatos: nunca dois dias seguidos com o mesmo tipo. Ordem base: vídeo curto, imagem (foto única ou carrossel), vídeo curto, imagem...
- A cada 2 dias, no máximo, publicar um VÍDEO NOVO E INÉDITO (não do banco antigo): 7 a 15 s, vertical 1080x1920, gancho forte no 1º segundo, texto grande e legível, corte rápido, final com "Grátis na Play Store". Usar trechos que ainda não apareceram (registrar em _social/usados.json os arquivos/trechos e segundos já usados) e, quando possível, gravar gameplay novo do jogo (projeto Godot do Blockscend com --write-movie em xvfb, ou capturas diferentes dos trailers).
- Imagens: criar artes novas (1080x1350) com cara de campanha profissional: capturas do jogo, tipografia forte (Lilita One), paleta do jogo, chamadas curtas ("Qual mundo é o seu?", "Marque quem não passa do mundo 3"), memes de jogo, comparações e bastidores. Não repetir imagem nem legenda já publicada.
- Viralização: gancho nos 2 primeiros segundos; legenda que provoque reação; 5 a 8 hashtags variadas (misturar grandes, médias e de nicho, como #jogosmobile #gamerbrasil #indiegame #parkour #minecraftlike); formatos que funcionam (POV, desafio, "só 1% passa", antes e depois, loop perfeito, ranking); repetir o formato do post com mais visualizações da semana com variação nova.

## Fila prioritária (22/12)
- Publicar PRIMEIRO os posts de _social/posts2.json (n01 a n14, gameplay novo gravado do jogo), em ordem, pulando os já publicados (registrar em publicados.json com "id"). Eles já alternam vídeo e imagem. Só depois voltar ao banco antigo (posts.json), evitando o que repete trechos.
- Gameplay novo pode ser gravado de novo com _social/tools/capture_social.gd + render_all.sh (Godot Movie Maker em xvfb, projeto em /home/claude/agents/integrado; trocar a janela para 720x1280 numa cópia).

## Curtidas (22/12)
- Por dia, de 20 a 30 curtidas espalhadas (com pausas de alguns segundos entre elas) em posts e comentários recentes de jogos mobile/indie brasileiros, nas duas redes. Nunca mais que 30 por dia. Nada de comentar "baixe meu jogo", nada de link em comentário.

## TikTok (24/12)
- Curtir por javascript (el.click()) NÃO grava no TikTok; usar clique real do mouse no coração. Mesmo assim, em 23 e 24/12 as curtidas foram desfeitas pela plataforma segundos depois (aba "Curtido" vazia) e todos os vídeos têm 0 visualizações: provável restrição da conta. Enquanto isso não for resolvido pelo Alexandre, não insistir em curtidas/comentários no TikTok (só publicar) e concentrar o engajamento no Instagram.
- No Instagram, foto única rende muito menos que Reels (n02: 5 views x ~180 dos Reels).
