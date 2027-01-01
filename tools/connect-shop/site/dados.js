/* Dados de exemplo e catálogo da prévia. Pessoas inventadas. Trechos da Bíblia Livre, conferidos com books/ por confere.py */
const MESES=['Junho','Julho','Agosto','Setembro'],HOJE=18,DIAS=30;
/* pontos por mês, de junho a setembro de 2027; o ano é a soma dos meses */
const GENTE=[
 {k:'pedro',u:'pedro.exemplo',n:9,p:[10940,9120,5210,4480],fx:''},
 {k:'maria',u:'mariaeduarda.exemplo',n:14,p:[9760,11630,13240,10720],fx:'ceu'},
 {k:'eu',u:'rogeroliveira',n:12,p:[8120,12480,7350,9860],eu:1},
 {k:'lucas',u:'lucas.exemplo',n:11,p:[6900,8450,11180,8140],fx:'ondas'},
 {k:'bia',u:'bia_exemplo',n:11,p:[5480,7900,9920,7960],fx:'purpura'},
 {k:'ana',u:'ana.exemplo',n:10,p:[7210,6300,8640,6120],fx:'vinha'},
 {k:'joao',u:'joaovitor.exemplo',n:9,p:[6050,5870,6480,5340],fx:''},
 {k:'rute',u:'rute_exemplo',n:8,p:[4300,6980,7020,4760],fx:'trigo'},
 {k:'davi',u:'davi.exemplo',n:8,p:[3980,4150,4900,5020],fx:'ouro'},
 {k:'sarah',u:'sarah.exemplo',n:7,p:[5120,3600,3480,2940],fx:'tenda'}];
/* prêmios do ranking: [lugar, moedas, gemas] */
const PRM=[['ouro','1º lugar',300,3],['prata','2º lugar',200,2],['bronze','3º lugar',150,1],['','4º ao 10º',80,0]],PRA=[['trofeu','1º do ano',1000,10],['','2º do ano',600,6],['','3º do ano',400,4],['','4º ao 10º',200,2]];
/* conquistas: chave do desenho, nome, o que conta, valor de agora, três marcas, grupo */
const CONQ=[
 ['dez','Entre os dez','meses entre os dez primeiros',3,[1,3,6],'Ranking'],
 ['sobe','Superação','meses melhores que o anterior',1,[1,3,6],'Ranking'],
 ['mes','Mês completo','meses com partida nas quatro partes',2,[1,4,12],'Ranking'],
 ['estrelas','Três estrelas','partidas com três estrelas',34,[10,50,150],'Jogos'],
 ['alvo','Partida perfeita','partidas de 500 pontos',6,[1,5,20],'Jogos'],
 ['lupa','De primeira','personagens descobertos na primeira pista',12,[5,30,100],'Jogos'],
 ['linha','Sem errar','linhas do tempo montadas sem erro',2,[3,15,50],'Jogos'],
 ['pergunta','Descobridor','personagens descobertos',41,[25,100,201],'Jogos'],
 ['ampulheta','Guardião da história','fatos no lugar certo',268,[100,250,451],'Jogos'],
 ['bussola','Explorador','jogos diferentes',6,[2,5,8],'Trajetória e loja'],
 ['bandeira','Caminhante','arenas alcançadas',3,[2,4,8],'Trajetória e loja'],
 ['pata','Amigo dos bichos','companheiros',0,[1,4,7],'Trajetória e loja'],
 ['tenda','Casa arrumada','objetos na coleção',0,[3,8,12],'Trajetória e loja'],
 ['livro','Primeiro a Palavra','dias em que a leitura veio antes do jogo',47,[7,40,120],'A Palavra primeiro']];
const PRC=[[40,0],[80,1],[150,2]],METAIS=['bronze','prata','ouro'];
/* perfil do jogador: começo, partidas e moldura em uso (exemplo) */
const EU={desde:'5 de junho de 2027',part:96,arena:3,mold:'rei'};
const TEMAS_OK=['com','pat','egi','rei'];
/* loja: id, grupo, nome, moedas, gemas, frase, trecho, referência, largura na tenda (%) */
const CATS=[['comp','Companheiros','Um bicho que anda com o avatar na trajetória e fica na tenda dele.'],['obj','Para a tenda','Até três objetos e um tapete de cada vez. O resto fica guardado.'],['cena','Vistas','O que se vê pela porta da tenda.'],['fes','Comemorações','O que o avatar faz quando você vence.'],['ras','Rastros','O que fica no ar quando ele pula de uma pedra para outra.'],['fx','Faixas','O fundo do seu nome no ranking. Todos veem.'],['ctl','Controles','A capa do Connect Play.'],['som','Sons','Tocam no fim da partida que você ganha.'],['roupa','Roupas','As peças que já estão prontas no criador do avatar.']];
const LOJA=[
 ['ovelha','comp','Ovelha',250,0,'A primeira companheira de todo pastor.','Minhas ovelhas ouvem minha voz','João 10:27',20],
 ['pomba','comp','Pomba com o ramo',300,0,'Voltou à arca com a folha no bico.','e eis que trazia uma folha de oliveira tomada em seu bico','Gênesis 8:11',14],
 ['corvo','comp','Corvo de Elias',350,0,'Traz o pão no bico.','E os corvos lhe traziam pão e carne pela manhã','1 Reis 17:6',16],
 ['jumento','comp','Jumentinho',400,0,'Com manta vermelha e sininho. Abigail foi num deles ao encontro de Davi.','E sentando-se sobre um asno desceu por uma parte secreta do monte','1 Samuel 25:20',23],
 ['camelo','comp','Camelo',450,0,'Descansa ajoelhado, como junto ao poço.','E fez ajoelhar os camelos fora da cidade, junto a um poço de água','Gênesis 24:11',25],
 ['pavao','comp','Pavão de Salomão',0,8,'Veio de longe, na frota do rei.','e trazia ouro, prata, marfim, macacos e pavões','1 Reis 10:22',15],
 ['leao','comp','Leão manso',0,10,'De olhos fechados e boca fechada, como na cova de Daniel.','Meu Deus enviou seu anjo, que fechou a boca dos leões','Daniel 6:22',22],
 ['paes','obj','Cesto de pães',80,0,'Saídos agora do forno de Sara.','amassa e faz pães cozidos','Gênesis 18:6',16],
 ['espigas','obj','Cesto de espigas',80,0,'O dia de trabalho de Rute.','E tirou espigas no campo até à tarde','Rute 2:17',17],
 ['cantaro','obj','Cântaro',90,0,'Como o que Rebeca levava ao poço.','a qual saía com seu cântaro sobre seu ombro','Gênesis 24:15',12],
 ['tocha','obj','Tocha',100,0,'Uma das trezentas de Gideão.','cântaros vazios com tochas ardendo dentro dos cântaros','Juízes 7:16',6],
 ['tapete','obj','Tapete',120,0,'Vai no chão, embaixo do avatar. Não ocupa o lugar de um objeto.','','',58],
 ['pandeiro','obj','Pandeiro',120,0,'Para comemorar depois do mar.','E Miriã a profetisa, irmã de Arão, tomou um pandeiro em sua mão','Êxodo 15:20',14],
 ['purpura','obj','Tecidos de púrpura',130,0,'Da banca de Lídia, em Filipos.','Lídia, vendedora de púrpura, da cidade de Tiatira','Atos 16:14',16],
 ['chifre','obj','Trombeta de chifre',140,0,'A que os homens de Gideão tocaram.','deu a cada um deles trombetas em suas mãos','Juízes 7:16',17],
 ['balanca','obj','Balança',160,0,'De peso justo.','mas o peso justo é seu prazer','Provérbios 11:1',17],
 ['lira','obj','Harpa de Davi',200,0,'De sete cordas. O número de cordas é escolha nossa.','Davi tomava a harpa, e tocava com sua mão','1 Samuel 16:23',16],
 ['barco','obj','Barco em miniatura',260,0,'Com a rede pendurada, como o de Zebedeu e os filhos.','em um barco, com seu pai Zebedeu, que estavam consertando suas redes','Mateus 4:21',20],
 ['estante','obj','Estante de rolos',300,0,'Para os livros que Paulo pediu.','e os livros, principalmente os pergaminhos','2 Timóteo 4:13',14],
 ['trono','obj','Trono de marfim',0,9,'Coberto de ouro, com a almofada vermelha.','Fez também o rei um grande trono de marfim, o qual cobriu de ouro puríssimo','1 Reis 10:18',18],
 ['noite','cena','Noite no deserto',0,0,'O céu que Abraão viu.','Olha agora aos céus, e conta as estrelas, se as podes contar','Gênesis 15:5'],
 ['oliveiras','cena','Monte das Oliveiras',250,0,'O caminho entre as árvores.','foi, como de costume, para o monte das Oliveiras','Lucas 22:39'],
 ['trigo','cena','Campo de Boaz',300,0,'Dourado, na hora da colheita.','tirou espigas no campo atrás dos ceifeiros','Rute 2:3'],
 ['lago','cena','Mar da Galileia',350,0,'De manhã, com os barcos na água.','para a outro lado do mar da Galileia','João 6:1'],
 ['cedros','cena','Cedros do Líbano',0,6,'Com neve caindo.','crescerá como o cedro do Líbano','Salmos 92:12'],
 ['cidade','cena','Jerusalém ao entardecer',0,8,'O muro, as casas e o templo ao fundo.','Jerusalém está edificada como uma cidade bem unida','Salmos 122:3'],
 ['alegria','fes','Pulo de alegria',0,0,'A comemoração de hoje, que todos já têm.','',''],
 ['aceno','fes','Aceno',100,0,'Um oi para quem está no ranking.','',''],
 ['palmas','fes','Palmas',150,0,'No ritmo, de um lado para o outro.','Vós todos os povos, batei palmas','Salmos 47:1'],
 ['reverencia','fes','Reverência',200,0,'Agradece com elegância.','',''],
 ['louvor','fes','Mãos erguidas',300,0,'De rosto levantado.','Levantai vossas mãos ao Santuário, e bendizei ao SENHOR','Salmos 134:2'],
 ['danca','fes','Dança de Davi',0,5,'Gira e pula com toda a força.','E Davi saltava com toda sua força diante do SENHOR','2 Samuel 6:14'],
 ['poeira','ras','Poeira do caminho',0,0,'O rastro que todos já têm.','',''],
 ['folhas','ras','Folhas de oliveira',120,0,'Um punhado de folhas verdes.','',''],
 ['gotas','ras','Água do mar',150,0,'Gotas que sobem e caem.','',''],
 ['petalas','ras','Lírios do campo',180,0,'Pétalas brancas e rosa.','',''],
 ['estrelas','ras','Estrelas',220,0,'Como as que Abraão tentou contar.','',''],
 ['faiscas','ras','Faíscas da fogueira',0,4,'Brilham mais nas arenas de noite.','',''],
 ['lisa','fx','Lisa',0,0,'A faixa que todos já têm.','',''],
 ['tenda','fx','Listras da tenda',120,0,'Vermelho e creme, como o toldo da loja.','',''],
 ['ondas','fx','Ondas do mar',150,0,'Azul, com cristas claras.','',''],
 ['trigo_','fx','Campo de trigo',150,0,'Dourada, na diagonal.','',''],
 ['vinha','fx','Vinha',180,0,'Verde, com cachos roxos.','',''],
 ['ceu','fx','Céu estrelado',220,0,'Do azul ao rosa.','',''],
 ['purpura_','fx','Púrpura real',0,4,'Roxo com trama dourada.','',''],
 ['ouro','fx','Ouro que brilha',0,6,'O brilho passa de um lado para o outro.','',''],
 ['original','ctl','Original',0,0,'O controle de hoje.','',''],
 ['mar','ctl','Mar',250,0,'Azul-claro e azul-escuro.','',''],
 ['oliveira','ctl','Oliveira',250,0,'Dois tons de verde.','',''],
 ['por-do-sol','ctl','Pôr do sol',300,0,'Coral e vinho.','',''],
 ['noite_','ctl','Meia-noite',350,0,'Azul-noite inteiro.','',''],
 ['real','ctl','Real',0,7,'Dourado e roxo.','',''],
 ['sino','som','Sino',0,0,'O som que todos já têm.','',''],
 ['spandeiro','som','Pandeiro',120,0,'Quatro batidas rápidas.','',''],
 ['sharpa','som','Harpa',150,0,'Uma subida de sete cordas.','',''],
 ['schifre','som','Trombeta de chifre',180,0,'Um toque longo.','','']
].map(([id,g,n,m,ge,t,v,r,w])=>({id,g,n,m,ge,t,v,r,w}));
const CORC={original:['#ef4a2c','#a31f24'],mar:['#1b8fd0','#0d3f78'],oliveira:['#6f9a2c','#2c5a24'],'por-do-sol':['#ee6a52','#8a1f4e'],noite_:['#4a4fa0','#191c4a'],real:['#8a35b8','#4a157a']};
