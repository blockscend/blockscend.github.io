import json, os, glob

SITE = '/home/claude/blockscend.github.io/_social/'
PLAY = 'https://play.google.com/store/apps/details?id=com.navesgames.blockyrun'

P = []


def add(dia, tipo, legenda, capa, tema, tiktok_ok=True):
    if tipo == 'video':
        arq = ['media/dia%02d.mp4' % dia]
    elif tipo == 'foto':
        arq = ['media/dia%02d.jpg' % dia]
    else:
        arq = sorted('media/' + os.path.basename(f) for f in glob.glob(SITE + 'media/dia%02d_*.jpg' % dia))
    P.append({'dia': dia, 'tipo': tipo, 'arquivos': arq, 'legenda': legenda.strip(), 'capa': capa,
              'tiktok_ok': tiktok_ok, 'tema': tema})


add(1, 'video', """
Você chega ao topo? 🧱⬆️
Blockscend chegou: escalada de torres de blocos com 50 fases, 7 mundos, modo online com amigos e um modo acorrentado que vai testar qualquer amizade.
Grátis na Play Store. Link na bio! 🎮

#blockscend #jogomobile #jogosandroid #indiegame #jogogratis #gamerbrasil #lancamento
""", 'VOCÊ CHEGA AO TOPO?', 'Lançamento: trailer oficial')

add(2, 'video', """
Aposto que você não sabia da número 2 👀
1️⃣ São 50 fases espalhadas em 7 mundos
2️⃣ No modo acorrentado, a corrente tem física de verdade
3️⃣ Dá pra correr online com até 4 amigos
Baixe grátis na Play Store, link na bio.

#blockscend #jogomobile #curiosidades #jogosandroid #indiegame #gamesbr #mobilegame
""", '3 COISAS QUE NINGUÉM TE CONTOU', 'Lista: 3 coisas que você não sabia')

add(3, 'carrossel', """
7 mundos, 1 objetivo: chegar ao topo 🌈❄️🌴🌅🚀💜🔥
Arrasta pro lado e conhece todos: Pastel, Cristal, Selva, Dourada, Orbital, Cyber e Forja.
Qual você quer ver primeiro? Comenta aí!
Blockscend é grátis na Play Store, link na bio.

#blockscend #jogomobile #voxel #jogosandroid #indiegame #gameart #levedesign #gamedev
""", '7 MUNDOS PARA ESCALAR', 'Carrossel: os 7 mundos')

add(4, 'video', """
"Só mais uma fase" e de repente são 3 da manhã 😅
Quem nunca? Marca aquele amigo que sempre fala isso.
Baixe grátis na Play Store, link na bio.

#blockscend #pov #jogomobile #gamerbrasil #jogosandroid #humorgamer #indiegame
""", 'POV: SÓ MAIS UMA FASE', 'POV: só mais uma fase')

add(5, 'video', """
Pais e mães, esse post é pra vocês 👨‍👩‍👧
O Blockscend agora é para todas as idades e tem modo criança:
✅ apelido sorteado automaticamente
✅ anúncios infantis
✅ aviso para chamar um adulto antes de qualquer compra
Grátis na Play Store, link na bio.

#blockscend #jogoinfantil #modocrianca #paisemaes #jogoseguro #jogosandroid #maternidade #paternidade
""", 'PAIS: MODO CRIANÇA', 'Pais: modo criança explicado')

add(6, 'video', """
Desafio: passa esse trecho sem cair? 🔥
3, 2, 1... cuidado com a lava!
Se conseguir, comenta "SUBI". Se cair, recomeça (a gente não julga).
Baixe grátis na Play Store, link na bio.

#blockscend #desafio #challenge #jogomobile #jogosandroid #gamerbrasil #parkour
""", 'DESAFIO: PASSE SEM CAIR', 'Desafio: passe sem cair')

add(7, 'video', """
Marca a pessoa que com certeza vai te puxar pro abismo 😂⛓️
No modo acorrentado são 2 jogadores e 1 corrente com física. Um depende do outro, pra subir e pra cair.
Grátis na Play Store, link na bio.

#blockscend #modoacorrentado #jogocomamigos #marqueseuamigo #jogomobile #coop #jogosandroid
""", 'MARQUE SUA DUPLA', 'Modo acorrentado: marque sua dupla')

add(8, 'foto', """
Zerar o Blockscend tem recompensa 👑
Quem vence as 50 fases e os 7 mundos ganha um final especial e vira Lenda do Blockscend.
Será que você chega lá? Baixe grátis na Play Store, link na bio.

#blockscend #zerei #finalespecial #jogomobile #jogosandroid #indiegame #conquista
""", 'ZERAR TEM RECOMPENSA', 'Foto: o final especial')

add(9, 'video', """
Qual desses 7 mundos é a sua cara? 🤔
1 Pastel, 2 Cristal, 3 Selva, 4 Dourada, 5 Orbital, 6 Cyber ou 7 Forja.
Comenta só o número! 👇
Blockscend é grátis na Play Store, link na bio.

#blockscend #qualvoce #jogomobile #voxelart #jogosandroid #indiegame #gamesbrasil
""", 'QUAL MUNDO É O SEU?', 'Comparação de mundos: qual é o seu?')

add(10, 'video', """
Bastidores de um jogo indie brasileiro 🛠️
Cada mundo começa com um bloco. Depois vêm moedas, perigos, atalhos e muito teste de pulo até ficar gostoso de jogar.
Blockscend é feito pela Naves Games, aqui do Brasil. Apoia o indie nacional: baixe grátis na Play Store, link na bio.

#blockscend #gamedev #indiedev #devindie #gamedevbrasil #bastidores #indiegame #madeinbrazil
""", 'BASTIDORES DE UM DEV INDIE', 'Bastidores do dev indie')

add(11, 'video', """
Chama a galera: até 4 amigos na mesma corrida 🏁
1. Abre o modo online
2. Manda o seu código de amigo
3. Correm juntos até o topo
Grátis na Play Store, link na bio.

#blockscend #jogoonline #jogocomamigos #multiplayer #jogomobile #jogosandroid #gamerbrasil
""", 'ONLINE COM ATÉ 4 AMIGOS', 'Online com amigos em 3 passos')

add(12, 'carrossel', """
Guia rápido para pais: como funciona o modo criança do Blockscend 📋
Arrasta pro lado:
1. Apelido sorteado
2. Anúncios infantis
3. Compras só com um adulto: o jogo avisa antes
Salva esse post e manda pra outro pai ou mãe! Grátis na Play Store, link na bio.

#blockscend #modocrianca #jogoinfantil #dicasparapais #jogoseguro #educacaodigital #paisemaes #jogosandroid
""", 'GUIA RÁPIDO PARA PAIS', 'Carrossel: guia do modo criança para pais')

add(13, 'video', """
Blockscend em 10 segundos ⏱️
Suba, pule, desvie da lava, se acorrente com um amigo e corra online. Só isso (e mais 50 fases).
Baixe grátis na Play Store, link na bio.

#blockscend #jogomobile #em10segundos #jogosandroid #indiegame #gameplay #mobilegame
""", 'BLOCKSCEND EM 10 SEGUNDOS', 'Resumo do jogo em 10 segundos')

add(14, 'video', """
Pacote Completo vale a pena? 💰
➕ 5.000 moedas
🚫 sem anúncios
👕 roupa exclusiva
Importante: é opcional. O jogo inteiro é grátis e dá pra zerar sem pagar nada.
Link na bio.

#blockscend #pacotecompleto #semanuncios #jogogratis #jogomobile #jogosandroid #indiegame
""", 'PACOTE COMPLETO VALE A PENA?', 'Pacote Completo (opcional) explicado')

add(15, 'video', """
Tente não assistir duas vezes 🔁
(spoiler: não dá)
Blockscend, grátis na Play Store. Link na bio.

#blockscend #loop #satisfatorio #jogomobile #jogosandroid #indiegame #gamingvideos
""", 'TENTE NÃO ASSISTIR DE NOVO', 'Loop hipnótico')

add(16, 'foto', """
Mundo 5: Orbital 🚀
Aqui o chão é opcional e o vazio é o espaço inteiro. Quem já chegou até aqui?
Baixe grátis na Play Store, link na bio.

#blockscend #mundoorbital #espaco #voxel #jogomobile #jogosandroid #gameart
""", 'MUNDO 5: ORBITAL', 'Foto: destaque do Mundo Orbital')

add(17, 'video', """
Quiz rápido: que mundo é esse? 🧠
São 3 rodadas. Responde antes da resposta aparecer e conta nos comentários quantas acertou!
Blockscend é grátis na Play Store, link na bio.

#blockscend #quiz #quizgamer #jogomobile #jogosandroid #indiegame #desafio
""", 'QUIZ: QUE MUNDO É ESSE?', 'Quiz: adivinhe o mundo')

add(18, 'video', """
Toda dupla do modo acorrentado tem um desses 😂
1. o que corre na frente
2. o que puxa pro buraco
3. o que diz "foi lag"
Qual é você? Marca sua dupla!
Grátis na Play Store, link na bio.

#blockscend #modoacorrentado #marqueseuamigo #jogocomamigos #humorgamer #jogomobile #coop
""", 'TIPOS DE DUPLA', 'Tipos de dupla no modo acorrentado')

add(19, 'video', """
Nível de raiva por mundo, versão sincera 😤
Pastel 1/10... Forja 10/10.
Você concorda ou acha que algum mundo merecia nota maior?
Baixe grátis na Play Store, link na bio.

#blockscend #nivelderaiva #ragegame #jogomobile #jogosandroid #gamerbrasil #indiegame
""", 'NÍVEL DE RAIVA POR MUNDO', 'Comparação: nível de raiva por mundo')

add(20, 'carrossel', """
O que acontece quando você zera o Blockscend? 🏆
Arrasta pro lado: tem final especial, resumo da sua jornada em números e a coroa da Lenda.
Já zerou? Manda o print! Ainda não? Bora: grátis na Play Store, link na bio.

#blockscend #zerei #finalespecial #conquista #jogomobile #jogosandroid #indiegame #gamerbrasil
""", 'QUANDO VOCÊ ZERA...', 'Carrossel: final especial e conquistas')

add(21, 'video', """
Seu filho pediu pra comprar alguma coisa no jogo? 🛒
No modo criança do Blockscend, o jogo pede para chamar um adulto antes de qualquer compra. E os anúncios são infantis.
Tranquilidade pra família toda. Grátis na Play Store, link na bio.

#blockscend #modocrianca #paisemaes #jogoinfantil #comprasnojogo #seguranca #jogosandroid
""", 'SEU FILHO QUER COMPRAR?', 'Pais: compras protegidas no modo criança')

add(22, 'video', """
POV: seu amigo jurou que era bom nesse jogo 🙃
Spoiler: ele não era.
Chama ele pra uma revanche online (até 4 jogadores). Link na bio, grátis na Play Store.

#blockscend #pov #jogoonline #jogocomamigos #humorgamer #jogomobile #revanche
""", 'POV: ELE DISSE QUE ERA BOM', 'POV: corrida online com amigos')

add(23, 'video', """
Entrando no Mundo Cyber 💜⚡
Neon, grade infinita e pulo de precisão. É o penúltimo mundo do Blockscend.
Você chega até aqui? Baixe grátis na Play Store, link na bio.

#blockscend #cyberpunk #neon #mundocyber #jogomobile #jogosandroid #voxelart
""", 'ENTRANDO NO MUNDO CYBER', 'Destaque: Mundo Cyber')

add(24, 'video', """
Coisas que todo jogador de Blockscend já fez 🤭
✔ pegou a moeda e caiu logo depois
✔ jurou que o pulo tinha entrado
✔ culpou a dupla
Qual foi a sua? Comenta!
Grátis na Play Store, link na bio.

#blockscend #todojogador #humorgamer #jogomobile #jogosandroid #gamerbrasil #indiegame
""", 'TODO JOGADOR JÁ FEZ', 'Lista: coisas que todo jogador já fez')

add(25, 'foto', """
O último mundo é feito de lava 🔥
Mundo 7: Forja. Só os mais persistentes chegam aqui.
Salva esse post pra lembrar do seu objetivo! Baixe grátis na Play Store, link na bio.

#blockscend #mundoforja #lava #voxel #jogomobile #jogosandroid #gameart
""", 'O ÚLTIMO MUNDO É LAVA', 'Foto: destaque do Mundo Forja')

add(26, 'video', """
Desafio da semana: chegue ao Mundo 4, a Dourada 🌅
Conseguiu? Posta o print nos stories e marca @blockscend.game que a gente reposta!
Baixe grátis na Play Store, link na bio.

#blockscend #desafiodasemana #challenge #jogomobile #jogosandroid #comunidade #gamerbrasil
""", 'DESAFIO DA SEMANA', 'Desafio da semana com a comunidade')

add(27, 'video', """
Em câmera lenta fica ainda mais bonito ✨
Repara nos detalhes: os blocos, a lava, até a corrente tem física.
Blockscend, grátis na Play Store. Link na bio.

#blockscend #cameralenta #slowmotion #gameart #jogomobile #jogosandroid #indiegame
""", 'EM CÂMERA LENTA', 'Câmera lenta: detalhes do jogo')

add(28, 'video', """
Procurando um jogo pra jogar junto com seu filho? 👨‍👧
No modo acorrentado, um depende do outro: só sobem se trabalharem juntos. E o Blockscend é livre para todas as idades.
Grátis na Play Store, link na bio.

#blockscend #jogoemfamilia #paisefilhos #jogoinfantil #modoacorrentado #jogosandroid #tempodequalidade
""", 'JOGO PRA JOGAR COM SEU FILHO', 'Família: modo acorrentado com os filhos')

add(29, 'video', """
50 fases. 7 mundos. 1 estúdio indie brasileiro 🇧🇷
Obrigado a cada pessoa que baixou, jogou e mandou feedback. Tem sugestão de mundo, fase ou roupa? Escreve aqui nos comentários que a gente lê tudo!
Grátis na Play Store, link na bio.

#blockscend #gamedev #indiedev #gamedevbrasil #obrigado #indiegame #comunidade
""", 'OBRIGADO POR JOGAR', 'Bastidores: agradecimento e pedido de sugestões')

add(30, 'video', """
30 dias de Blockscend e uma pergunta: você já chegou ao topo? 🏔️
Se ainda não, hoje é um ótimo dia pra começar. Se já, conta pra gente em qual mundo parou!
Baixe grátis na Play Store, link na bio.

#blockscend #jogomobile #jogosandroid #indiegame #gamedev #jogogratis #gamerbrasil
""", 'JÁ CHEGOU AO TOPO?', 'Recap: 30 dias, já chegou ao topo?')

# checks
for p in P:
    assert '—' not in p['legenda'] and '—' not in p['capa'], p['dia']
    for a in p['arquivos']:
        assert os.path.exists(SITE + a), a
    n = p['legenda'].count('#')
    assert 5 <= n <= 10, (p['dia'], n)
    assert p['arquivos'], p['dia']
first = [p['legenda'].split('\n')[0] for p in P]
assert len(set(first)) == 30
assert len(P) == 30 and sum(p['tipo'] == 'video' for p in P) >= 22
json.dump(P, open(SITE + 'posts.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('ok', sum(p['tipo'] == 'video' for p in P), 'videos')
