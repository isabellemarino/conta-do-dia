# Matérias da edição. Cada uma vira artigos/<slug>.html.
# Campos: slug, pagina (âncora da página do jornal), secao, titulo, linha_fina,
# fonte (nome), url, data, corpo (lista de parágrafos), citacao (opcional: (texto, autor)).

EDICAO = "2026-12-01"  # data da edição (AAAA-MM-DD), usada nos votos 👍/👎

ARTIGOS = [{'slug': 'hse-taoiseach',
  'pagina': 'irlanda',
  'secao': 'Irlanda e Europa',
  'titulo': 'Caso HSE chega ao Dáil: Taoiseach sob perguntas e mediação já começou',
  'linha_fina': 'A comissão de Saúde quer os 11 membros do conselho do HSE na quarta. A ministra fala ao Dáil no mesmo dia.',
  'fonte': 'RTÉ',
  'url': 'https://www.rte.ie/news/2026/1201/1601233-taoiseach-hse-questions/',
  'data': '30 de novembro e 1º de dezembro de 2026',
  'corpo': ["A mediação entre o HSE e a ex-diretora-geral Anne O'Connor começou na segunda, 30 de novembro, mais de uma semana depois da demissão. Os detalhes são confidenciais.",
            'Nesta terça, o Taoiseach Micheál Martin deve enfrentar mais perguntas no Dáil. Seis dias atrás ele pediu ao conselho do HSE uma explicação completa, e o conselho continua em silêncio.',
            'Pádraig Rice (Social Democratas), presidente da comissão de Saúde, quer os 11 membros do conselho na audiência de quarta, e não só os quatro que o HSE planejava mandar. Ele diz que as '
            '"digitais" da ministra estão "por toda parte" na demissão. O presidente do conselho, Ciarán Devane, e o diretor interino, Damian McCallion, estão confirmados. Na quinta, o HSE também '
            'vai à Comissão de Contas Públicas.',
            'A especialista em governança Niamh Brennan (UCD) criticou notícias sobre um acordo de confidencialidade: "Acordos de confidencialidade são o oposto da transparência."',
            'A ministra da Saúde, Jennifer Carroll MacNeill, nega qualquer papel na demissão e deve fazer uma declaração ao Dáil na quarta. Segundo a RTÉ, ela deve sobreviver, com vários ministros a '
            'apoiando em público. David Cullinane (Sinn Féin): "O público merece a verdade, não mais desculpas."'],
  'citacao': ('Acordos de confidencialidade são o oposto da transparência.', 'Niamh Brennan, UCD')},
 {'slug': 'triplo-bloqueio-pressa',
  'pagina': 'irlanda',
  'secao': 'Irlanda e Europa',
  'titulo': 'Triplo bloqueio: oposição acusa o governo de atropelar o debate',
  'linha_fina': 'O governo quer a lei aprovada até o fim do ano. Ainda há 224 emendas na mesa.',
  'fonte': 'RTÉ (Barry Lenihan)',
  'url': 'https://www.rte.ie/news/politics/2026/1130/1601227-triple-lock/',
  'data': '30 de novembro de 2026',
  'corpo': ['Continuação de uma matéria que você curtiu. Hoje, enviar 12 ou mais militares irlandeses a uma missão de paz no exterior exige aprovação do governo, do Dáil e uma resolução do Conselho '
            'de Segurança da ONU. A coalizão quer tirar a exigência da ONU.',
            'A comissão de Defesa está discutindo 224 emendas ao projeto de lei de Defesa de 2026, e o governo quer a lei aprovada até o fim do ano.',
            'A oposição diz que o governo está tentando encurtar o debate com uma nova agenda do Dáil. Donnchadh Ó Laoghaire (Sinn Féin) chamou isso de "um movimento vergonhoso, arrogante e '
            'antidemocrático".',
            'A ministra Helen McEntee responde que há mais de 16 horas de debate nesta fase, com duas sessões nesta semana. Desde maio foram quase 30 horas. Richard Boyd Barrett (People Before '
            'Profit) acha que a votação final deve ser na quarta, 9 de dezembro.']},
 {'slug': 'espanha-clima',
  'pagina': 'ambiente',
  'secao': 'Meio ambiente',
  'titulo': 'A virada à direita na Espanha abre nova briga sobre o clima na UE',
  'linha_fina': 'O PP quer manter as usinas nucleares e rever o plano de clima. PP e Vox somam 184 das 350 cadeiras.',
  'fonte': 'Euronews (Marta Pacheco)',
  'url': 'https://www.euronews.com/2026/11/30/spains-shift-to-the-right-opens-new-front-in-eu-climate-battle',
  'data': '30 de novembro de 2026',
  'corpo': ['O resultado final: o PP de Feijóo ganhou 132 das 350 cadeiras e o Vox, 52. Juntos têm maioria e encerram oito anos de governo socialista. Feijóo deve virar primeiro-ministro, mas o '
            'papel do Vox ainda está em negociação.',
            'No clima e na energia, o PP promete começar a desmontar, nos primeiros 100 dias, o plano de fechar as usinas nucleares até 2035. Também quer acabar com o imposto de 7% sobre a geração '
            'de eletricidade e rever o Plano Nacional de Energia e Clima, que tem as metas de 2030.',
            'Feijóo, em abril: "Isso não é ideologia, é tecnologia." Abascal, do Vox, disse que não dá para alimentar a sociedade "só com turbinas eólicas e painéis solares".',
            'A Espanha continua presa às metas de emissões e ao mercado de carbono da UE. E o efeito imediato pode ser pequeno: Sánchez deve ficar como interino pelo menos até janeiro, então as '
            'negociações europeias em curso ainda passam pelo governo antigo. Ambientalistas temem prazos mais longos e metas mais fracas.'],
  'citacao': ('Isso não é ideologia, é tecnologia.', 'Alberto Núñez Feijóo, sobre a energia nuclear')},
 {'slug': 'amazon-imposto',
  'pagina': 'ambiente',
  'secao': 'Tecnologia',
  'titulo': 'Amazon faturou €10,6 bilhões na Irlanda e pagou menos de €100 milhões de imposto',
  'linha_fina': 'RTÉ Investigates: a maior dona de data centers do país usa 13% da eletricidade irlandesa.',
  'fonte': 'RTÉ Investigates (Joe Galvin)',
  'url': 'https://www.rte.ie/news/investigations-unit/2026/1130/1601198-amazon-paid-less-than-100m-in-irish-tax-in-2025/',
  'data': '30 de novembro de 2026',
  'corpo': ['Continuação da matéria de ontem sobre data centers. A Amazon Web Services (AWS), maior operadora de data centers da Irlanda, pagou menos de €100 milhões em impostos no país em 2025. A '
            'receita das operações irlandesas foi de €10,6 bilhões.',
            'A base fiscal europeia da Amazon fica em Luxemburgo, onde ela não tem nenhum data center. Para comparar: a Microsoft, segunda maior operadora, pagou €4,9 bilhões de imposto na Irlanda '
            'em 2025.',
            'A AWS controla mais da metade da capacidade de data centers do país, e só os centros dela usaram 13% de toda a eletricidade irlandesa em 2025. A Eirgrid prevê que os data centers '
            'cheguem a 35% do consumo de eletricidade até 2035. A AWS está construindo mais centros perto de Leixlip e Drogheda.',
            'A Amazon disse à RTÉ que cumpre todas as obrigações fiscais na Irlanda e que imposto se paga sobre lucro, não sobre receita. O setor argumenta que ter data centers mantém aqui o imposto '
            'sobre propriedade intelectual. O advogado Simon McGarr discorda.'],
  'citacao': ('A Amazon cumpre todas as suas obrigações fiscais na Irlanda.', 'Amazon, em nota à RTÉ')},
 {'slug': 'cerebro-computador',
  'pagina': 'mente',
  'secao': 'Mente e ciência',
  'titulo': 'Um computador feito com neurônios vivos',
  'linha_fina': 'Em Princeton, dezenas de milhares de células do cérebro cresceram numa malha 3D e aprenderam a reconhecer padrões.',
  'fonte': 'ScienceDaily (Princeton University)',
  'url': 'https://www.sciencedaily.com/releases/2026/11/261128193125.htm',
  'data': '30 de novembro de 2026',
  'corpo': ['Pesquisadores de Princeton, liderados por Tian-Ming Fu e James Sturm, criaram uma malha 3D de fios e eletrodos microscópicos. Dezenas de milhares de neurônios vivos cresceram dentro '
            'dela e formaram uma rede, como um pedacinho de cérebro. O estudo saiu na Nature Electronics.',
            'Com essa malha, a equipe conseguiu observar e estimular a rede com mais precisão do que nas culturas planas usadas antes. A rede foi acompanhada por mais de seis meses.',
            'Eles treinaram um algoritmo para diferenciar padrões de pulsos elétricos que mudavam no espaço e no tempo, e o sistema acertou nos dois testes.',
            'Por que isso importa para a IA: Fu diz que o cérebro usa cerca de um milionésimo da energia da IA atual para tarefas parecidas. "O verdadeiro gargalo da IA no futuro próximo é a '
            'energia", disse ele.',
            'Cuidado: as tarefas ainda são simples, e a comparação de energia é uma estimativa dele, não uma medição. O aparelho foi feito primeiro para estudar o cérebro, e pode ter usos médicos no '
            'futuro.'],
  'citacao': ('O verdadeiro gargalo da IA no futuro próximo é a energia.', 'Tian-Ming Fu, Princeton')},
 {'slug': 'xtool-c1-adesivos',
  'pagina': 'mente',
  'secao': 'Crafts e máquinas',
  'titulo': 'Passo a passo: adesivos na xTool C1',
  'linha_fina': 'Tutorial para fazer adesivos recortados, pensando nas embalagens da Belle Creates.',
  'fonte': 'Semigloss Design (Emy Flint)',
  'url': 'https://www.semiglossdesign.com/stickers-c1-color-cutter',
  'data': '5 de novembro de 2026 (atualizado em 16 de novembro)',
  'corpo': ['Emy Flint mostra como fazer adesivos na xTool C1, a máquina que imprime e corta.',
            'Os passos: escolha o modo de adesivos; faça o desenho com 3 a 3,5 polegadas (cerca de 8 a 9 cm); use "imprimir e cortar" com corte do contorno (die-cut); deixe a máquina escanear '
            'sozinha; use pressão de pelo menos 220.',
            'Para corte só do adesivo (kiss-cut), ponha um retângulo de fundo com 0 mm de margem.',
            'Aviso: a máquina foi enviada para análise e o post tem links de afiliado.']}]
