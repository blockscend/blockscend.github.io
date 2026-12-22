"""Gera _social/posts2.json (14 posts novos n01..n14)."""
import json, os
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CTA = 'Blockscend é grátis na Play Store, link na bio.'
P = [
 ('n01', 'video', ['media2/n01.mp4'], 'SÓ 1% PASSA DESSA FASE', 'Só 1% passa dessa fase (Mundo 7, Forja)', 'gameplay_novo',
  'Só 1% passa dessa fase 🔥\nMundo 7, Forja: um pulo errado e é lava. Você passaria de primeira?\nManda pra aquele amigo que diz que zera tudo.\n' + CTA,
  '#blockscend #so1porcento #ragegame #jogomobile #desafiogamer #jogosandroid'),
 ('n02', 'foto', ['media2/n02.jpg'], 'SEU MÊS = SEU MUNDO', 'Mês do aniversário diz seu mundo (enquete visual)', 'arte',
  'O mês do seu aniversário diz qual é o seu mundo 🎂\nJulho caiu na Forja, o mundo mais raro (e mais difícil).\nSalva e manda pro amigo descobrir o dele.\n' + CTA,
  '#blockscend #mesdoaniversario #qualeoseu #jogosmobile #gamerbr #voxelart #signosgamer'),
 ('n03', 'video', ['media2/n03.mp4'], 'POV: PRIMEIRO PULO NO CYBER', 'POV primeiro pulo no Mundo Cyber + torre sem fim', 'gameplay_novo',
  'POV: seu primeiro pulo no Mundo Cyber 💜\nE aí você olha pra cima e percebe que a torre não acaba nunca.\nManda pra quem ainda está no Mundo 1.\n' + CTA,
  '#blockscend #pov #povgamer #cyberpunk #neon #jogoindie #gameplaymobile'),
 ('n04', 'carrossel', ['media2/n04_%d.jpg' % i for i in range(1, 5)], 'EXPECTATIVA VS REALIDADE', 'Meme expectativa vs realidade (3 situações)', 'arte',
  'Expectativa vs realidade jogando Blockscend 😅\nArrasta pro lado e vê se você já passou por isso.\nManda pra quem é exatamente assim.\n' + CTA,
  '#blockscend #expectativavsrealidade #memegamer #humorgamer #memesdejogos #jogomobile'),
 ('n05', 'video', ['media2/n05.mp4'], 'RANKING: MUNDOS MAIS DIFÍCEIS', 'Ranking dos 7 mundos do mais fácil ao mais difícil', 'gameplay_novo',
  'Ranking dos mundos mais difíceis do Blockscend 🏆\nDo Pastel (de boa) até a Forja (boa sorte).\nConcorda com o #1? Salva pra conferir quando chegar lá.\n' + CTA,
  '#blockscend #ranking #top7 #mundos #gamesbrasil #jogosdeplataforma #android'),
 ('n06', 'foto', ['media2/n06.jpg'], 'BASTIDORES', 'Bastidores: câmera dos vídeos feita em código (Godot)', 'arte',
  'Bastidores de um jogo indie brasileiro 🛠️🇧🇷\nOs vídeos que você vê aqui são gravados dentro do próprio jogo, com a câmera programada em código no Godot.\nApoia o indie BR: salva e manda pra um amigo dev.\n' + CTA,
  '#blockscend #gamedev #indiedev #godotengine #devbrasil #bastidores #indiegamebr'),
 ('n07', 'video', ['media2/n07.mp4'], 'ESPERA ELE ERRAR O PULO', 'Loop perfeito (câmera em volta, pulos em ciclo)', 'gameplay_novo',
  'Espera ele errar o pulo... 👀\n(spoiler: é um loop perfeito, ele nunca erra)\nQuantas voltas você assistiu?\n' + CTA,
  '#blockscend #loopperfeito #satisfying #videoloop #jogomobile #selva #gamingclips'),
 ('n08', 'foto', ['media2/n08.jpg'], 'SEU FILHO PODE JOGAR?', 'Card para pais: todas as idades e modo criança', 'arte',
  'Pais e mães: seu filho pode jogar Blockscend? Pode 👨‍👩‍👧\n✅ para todas as idades\n✅ modo criança com apelido sorteado\n✅ anúncios infantis\n✅ aviso para chamar um adulto antes de compras\nSalva e manda pra outra mãe ou pai.\n' + CTA,
  '#blockscend #paisemaes #jogoinfantil #jogoseguro #maternidade #paternidade #familia'),
 ('n09', 'video', ['media2/n09.mp4'], 'CONTE OS PULOS EM 5 SEGUNDOS', 'Desafio com contagem regressiva: conte os pulos', 'gameplay_novo',
  'Desafio: conte os pulos em 5 segundos ⏱️\nA resposta aparece no fim. Acertou de primeira ou precisou ver de novo?\nManda pro amigo e vê quem conta certo.\n' + CTA,
  '#blockscend #desafio #teste #contagemregressiva #mundocristal #jogoscasuais #brincadeira'),
 ('n10', 'carrossel', ['media2/n10_%d.jpg' % i for i in range(1, 4)], 'BINGO DO BLOCKSCEND', 'Bingo de 16 situações (desafio da semana)', 'arte',
  'Bingo do Blockscend 🎯\n16 coisas que todo jogador já fez (ou vai fazer). Quantas você marca?\nSalva, tira print, marca e manda pro amigo comparar.\n' + CTA,
  '#blockscend #bingo #desafiodasemana #bingogamer #jogosonline #gamerbrasil #mobilegaming'),
 ('n11', 'video', ['media2/n11.mp4'], 'ANTES E DEPOIS DE ZERAR', 'Antes/depois de zerar: dia 1 x coroa de Lenda', 'gameplay_novo',
  'Antes de zerar vs depois de zerar 👑\nDia 1 no Mundo Pastel... e depois a coroa de Lenda com capa dourada.\nEm qual fase você está? Salva pra lembrar do objetivo.\n' + CTA,
  '#blockscend #antesedepois #zerei #glowup #lenda #jogosandroid #conquista'),
 ('n12', 'carrossel', ['media2/n12_%d.jpg' % i for i in range(1, 6)], 'BATALHA DE ROUPAS', 'Batalha de roupas: 4 duelos de visuais', 'arte',
  'Batalha de roupas: escolhe 1 de cada duelo ⚔️\nNinja ou Astronauta? Rei ou Robô? Lava ou Gelo? Ouro ou Mecha?\nSalva suas escolhas e manda pro amigo ver se combina com as dele.\n' + CTA,
  '#blockscend #batalhaderoupas #skins #estilo #escolhaum #personagem #gameroutfit'),
 ('n13', 'video', ['media2/n13.mp4'], 'TOUR PELA TORRE EM 10s', 'Tour rápido pela torre: andar 1 ao 7', 'gameplay_novo',
  'Tour pela torre em 10 segundos 🏢⬆️\nAndar 1 Pastel, 2 Cristal, 3 Selva, 4 Dourada, 5 Orbital, 6 Cyber e 7 Forja.\nAté que andar você chega?\n' + CTA,
  '#blockscend #tour #torre #7mundos #exploracao #jogo3d #plataforma'),
 ('n14', 'foto', ['media2/n14.jpg'], 'ONDE VOCÊ PAROU?', 'Mapa da torre: onde você parou', 'arte',
  'Onde você parou na torre? 🗺️\nDo Pastel (começo) até a Forja (topo). Salva esse mapa e volta aqui quando subir de andar.\nManda pro amigo e vê quem está mais alto.\n' + CTA,
  '#blockscend #mapa #progresso #ondevoceparou #gamerlife #jogosmobile'),
]
out = []
for pid, tipo, arqs, capa, tema, origem, leg, tags in P:
    out.append({'id': pid, 'tipo': tipo, 'arquivos': arqs, 'legenda': leg + '\n\n' + tags, 'capa': capa,
                'tema': tema, 'origem': origem})
    assert '—' not in leg and 'coment' not in leg.lower()
    for a in arqs:
        assert os.path.exists(os.path.join(S, a)), a
json.dump(out, open(os.path.join(S, 'posts2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(len(out), 'posts')
