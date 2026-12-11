# Matérias da edição. Cada uma vira artigos/<slug>.html.
# Campos: slug, pagina (âncora da página do jornal), secao, titulo, linha_fina,
# fonte (nome), url, data, corpo (lista de parágrafos), citacao (opcional: (texto, autor)).

EDICAO = "2026-12-11"  # data da edição (AAAA-MM-DD), usada nos votos 👍/👎

ARTIGOS = [{'slug': 'comissao-adiada',
  'pagina': 'irlanda',
  'secao': 'Irlanda e Europa',
  'titulo': 'Adiada a ida da ministra da Saúde à comissão do Oireachtas',
  'linha_fina': 'A sessão de quinta, em que Jennifer Carroll MacNeill seria questionada, ainda não tem nova data.',
  'fonte': 'TheJournal.ie (Andrew Walsh e Jane Matthews)',
  'url': 'https://www.thejournal.ie/jennifer-carroll-macneill-health-committee-postponed-7253234-Dec2026/',
  'data': '9 de dezembro de 2026',
  'corpo': ['Continuação do caso da ministra da Saúde. A reunião da Comissão de Saúde do Oireachtas em que Jennifer Carroll MacNeill seria questionada, marcada para quinta (10 de dezembro), foi '
            'adiada.',
            'O presidente da comissão, Pádraig Rice, ofereceu o adiamento por causa de um assunto familiar pessoal da ministra. Um porta-voz do governo disse que o assunto não tem relação com o '
            'debate da moção de confiança, que ela venceu por 91 a 75.',
            'Na próxima semana, a comissão deve ouvir o diretor interino do HSE, Damien McCallion, sobre a preparação para o inverno, na última reunião antes do recesso de Natal.',
            "O caso inclui a demissão da diretora do HSE Anne O'Connor e a conversa da ministra com Jennifer Kearney, diretora do Cork University Hospital, que disse à Comissão de Contas Públicas "
            'que se sentiu ameaçada. Rice: "A sessão será remarcada no devido tempo."'],
  'citacao': ('A sessão será remarcada no devido tempo.', 'Pádraig Rice, presidente da Comissão de Saúde')},
 {'slug': 'estimulacao-tempo',
  'pagina': 'mente',
  'secao': 'Mente e ciência',
  'titulo': 'O segredo de uma estimulação cerebral melhor pode estar na hora certa',
  'linha_fina': 'A mesma dose pode dar respostas muito diferentes, conforme o estado do cérebro no momento.',
  'fonte': 'ScienceDaily (EBRAINS)',
  'url': 'https://www.sciencedaily.com/releases/2026/12/261208005153.htm',
  'data': '10 de dezembro de 2026',
  'corpo': ['Pesquisadores queriam saber quanto da variação nas respostas à estimulação cerebral vem do estado do cérebro logo antes do estímulo. O estudo saiu na revista Brain Stimulation.',
            'É um estudo em humanos, uma nova análise de dados já existentes da plataforma EBRAINS. Foram usados registros feitos ao mesmo tempo dentro do cérebro e no couro cabeludo de 36 pessoas '
            'com epilepsia: cerca de 320 sessões e mais de 10 mil estímulos.',
            'A equipe avaliou 125 medidas da atividade cerebral antes do estímulo. Os padrões do cérebro inteiro previram as respostas melhor do que um único ponto, e a previsão funcionou nos dois '
            'tipos de registro.',
            'Quando o estímulo foi sincronizado com certos padrões de atividade, a variação nas respostas caiu até 24%. Os autores sugerem que acertar o momento pode tornar mais consistentes os '
            'tratamentos para depressão, Parkinson e epilepsia. Ainda é uma análise, não um tratamento testado.']},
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
            'Aviso: a máquina foi enviada para análise e o post tem links de afiliado.']},
 {'slug': 'von-der-leyen-saida',
  'pagina': 'irlanda',
  'secao': 'Irlanda e Europa',
  'titulo': 'Von der Leyen diz que não vai tentar um terceiro mandato na Comissão Europeia',
  'linha_fina': 'Ela fica até novembro de 2029 e quer mais tempo com os filhos e os netos.',
  'fonte': 'Euronews (Nela Heidner)',
  'url': 'https://www.euronews.com/2026/12/10/von-der-leyen-says-she-will-not-seek-re-election-as-european-commission-president',
  'data': '10 de dezembro de 2026',
  'corpo': ['A presidente da Comissão Europeia, Ursula von der Leyen, disse na quinta que não vai buscar a reeleição quando o seu mandato terminar, em novembro de 2029. O anúncio foi num evento do '
            'Politico em Bruxelas. Segundo a matéria, ela quer passar mais tempo com os filhos e os netos.',
            'Ela foi eleita em 2019, reeleita pelo Parlamento Europeu em julho de 2024 e é a primeira mulher a liderar a Comissão. Diferente do presidente do Conselho Europeu, o presidente da '
            'Comissão não tem limite de dois mandatos.',
            'Von der Leyen já enfrentou quatro moções de censura, e nenhuma chegou à maioria de dois terços necessária para derrubar a Comissão.',
            'Ainda faltam desafios grandes, como a negociação do próximo orçamento de sete anos da UE. O sucessor será indicado pelos líderes da UE e precisa ser aprovado pelo Parlamento Europeu.']},
 {'slug': 'el-nino-2027',
  'pagina': 'ambiente',
  'secao': 'Meio ambiente',
  'titulo': '2027 deve ser o ano mais quente já registrado, e não só por causa do El Niño',
  'linha_fina': 'O Met Office prevê cerca de 1,7°C acima do nível pré-industrial.',
  'fonte': 'Euronews (Liam Gilliver)',
  'url': 'https://www.euronews.com/2026/12/10/el-nino-is-peaking-so-why-is-2027-very-likely-to-become-the-hottest-year-on-record',
  'data': '10 de dezembro de 2026',
  'corpo': ['O Met Office, serviço meteorológico do Reino Unido, prevê que 2027 será o ano mais quente já registrado, com temperatura média global cerca de 1,7°C acima do nível pré-industrial '
            '(1850–1900). Isso fica 0,2°C acima do limite do Acordo de Paris.',
            'Segundo a matéria, a previsão vale mesmo sem o El Niño, que deve atingir o pico em dezembro ou janeiro. Cada grau de El Niño acrescenta até 0,1°C à média global do ano seguinte.',
            'Pelo Copernicus, novembro de 2026 ficou 2,05°C acima do nível pré-industrial, e 62 países tiveram o novembro mais quente da sua história, afetando mais de um bilhão de pessoas.',
            'Zeke Hausfather, da Berkeley Earth, diz que 2026 disputa com 2024 o título de ano mais quente.'],
  'citacao': ('Talvez ainda não tenhamos visto o pior.', 'Zeke Hausfather, Berkeley Earth')},
 {'slug': 'nuvem-empresas',
  'pagina': 'ambiente',
  'secao': 'Tecnologia',
  'titulo': 'Onde as empresas europeias mais pagam por serviços de nuvem',
  'linha_fina': 'A Irlanda está entre as líderes, com 73%; a Finlândia vem em primeiro, com 79%.',
  'fonte': 'Euronews (Servet Yanatma)',
  'url': 'https://www.euronews.com/2026/12/10/where-in-europe-do-businesses-rely-most-on-paid-cloud-services',
  'data': '10 de dezembro de 2026',
  'corpo': ['Segundo o Eurostat, 53% das empresas da UE com pelo menos 10 funcionários pagaram por serviços de nuvem em 2025. Eram 45% em 2023 e 18% em 2014.',
            'A Finlândia lidera com 79%, seguida da Itália (76%), Malta (75%), Irlanda (73%) e Suécia (72%). A Bulgária tem a menor taxa, 18%. A Lituânia subiu 20 pontos, para 58%, entre 2023 e '
            '2025.',
            'O e-mail é o serviço mais usado (85% de quem usa nuvem), seguido de programas de escritório e armazenamento de arquivos (72% cada) e segurança (65%).',
            'Amazon, Microsoft e Google tinham cerca de 70% do mercado europeu de infraestrutura de nuvem em 2024. A fatia das empresas europeias caiu de 29% em 2017 para 15% em 2022. Em junho, a '
            'Comissão propôs uma lei para desenvolver a nuvem e a IA na Europa.']}]
