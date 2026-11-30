# Matérias da edição. Cada uma vira artigos/<slug>.html.
# Campos: slug, pagina (âncora da página do jornal), secao, titulo, linha_fina,
# fonte (nome), url, data, corpo (lista de parágrafos), citacao (opcional: (texto, autor)).

EDICAO = "2026-11-30"  # data da edição (AAAA-MM-DD), usada nos votos 👍/👎

ARTIGOS = [{'slug': 'hse-mediacao',
  'pagina': 'irlanda',
  'secao': 'Irlanda e Europa',
  'titulo': 'Caso HSE: mediação começa e oposição acusa o governo de se esconder',
  'linha_fina': 'O governo mantém a confiança na ministra da Saúde. A semana no Dáil deve ser dominada pelo caso.',
  'fonte': 'RTÉ',
  'url': 'https://www.rte.ie/news/politics/2026/1129/1601024-taoiseach-carroll-macneill/',
  'data': '29 e 30 de novembro de 2026',
  'corpo': ["Continuação da matéria de ontem. O conselho do HSE encerrou o contrato de cinco anos de Anne O'Connor numa chamada de Teams às 7h30 de um sábado. Ela diz que não sabia que o cargo "
            'estava em risco.',
            'Segundo fontes do governo, a mediação formal entre o HSE e O\'Connor deve começar nesta segunda, 30 de novembro. A deputada Marie Sherlock, do Labour, diz que o governo está "se '
            'escondendo atrás da mediação" e que o presidente do conselho, Ciarán Devane, pode evitar respostas na comissão de Saúde na quarta-feira.',
            'Até dentro do governo há críticas. O ministro de Estado Thomas Byrne chamou a reunião das 7h30 de "grande sinal de alerta" e disse: "estamos num vácuo de informação". Helen McEntee '
            'disse que a forma de comunicar a demissão foi inadequada. O ex-Taoiseach Leo Varadkar disse que o conselho deveria ter explicado a decisão em 24 a 48 horas.',
            'O Taoiseach Micheál Martin e o Tánaiste Simon Harris reafirmaram confiança na ministra Jennifer Carroll MacNeill, que nega interferência política.',
            "Na oposição, Peadar Tóibín (Aontú) diz que a posição da ministra é insustentável. David Cullinane (Sinn Féin) pergunta por que não foi divulgada uma reunião entre a ministra e O'Connor "
            'no Leinster House, quase duas semanas antes, e pede: "parem de esconder os fatos". Michael Collins (Independent Ireland) teme que a mediação proteja quem está no topo em vez de mostrar '
            'a verdade.',
            'O caso deve dominar o Dáil, que volta a se reunir na terça.'],
  'citacao': ('Estamos num vácuo de informação.', 'Thomas Byrne, ministro de Estado')},
 {'slug': 'espanha-direita',
  'pagina': 'irlanda',
  'secao': 'Irlanda e Europa',
  'titulo': 'Espanha vira à direita: Feijóo vence e Vox deve entrar no governo',
  'linha_fina': 'PP e Vox juntos passam bem da maioria de 176 cadeiras. Sánchez reconhece a derrota.',
  'fonte': 'PBS NewsHour (AP)',
  'url': 'https://www.pbs.org/newshour/world/spain-votes-in-an-election-dominated-by-housing-issues-and-potential-far-right-gains',
  'data': '29 de novembro de 2026',
  'corpo': ['Com 98% dos votos apurados, o conservador PP, de Alberto Núñez Feijóo, e o Vox, de extrema direita, somam bem mais que as 176 cadeiras da maioria absoluta. Cerca de 39 milhões de '
            'pessoas podiam votar. A habitação foi o tema que dominou a campanha.',
            'Pedro Sánchez reconheceu a derrota: "Hoje é um dia triste para o nosso país". Ele ligou para Feijóo para dar os parabéns.',
            'Feijóo disse: "Com uma grande vitória vem uma grande responsabilidade", e prometeu governar "para todos os espanhóis". O líder do Vox, Santiago Abascal, comemorou: "Missão cumprida!"',
            'Feijóo só vira primeiro-ministro se PP e Vox fecharem uma coalizão, o que é amplamente esperado. O novo parlamento vota no mês que vem. Seria o primeiro governo desde a morte de Franco, '
            'em 1975, com um partido de extrema direita no poder.',
            'Ursula von der Leyen e Giorgia Meloni deram os parabéns. Donald Trump disse que o resultado é "uma coisa boa".'],
  'citacao': ('Hoje é um dia triste para o nosso país.', 'Pedro Sánchez')},
 {'slug': 'data-centers-irlanda',
  'pagina': 'ambiente',
  'secao': 'Tecnologia e clima',
  'titulo': 'Data centers comem quase 40% do corte de emissões que a Irlanda precisa',
  'linha_fina': 'Investigação da RTÉ: 1,7 milhão de toneladas de CO₂ em 2025, com a Amazon como maior usuária.',
  'fonte': 'RTÉ Investigates (Joe Galvin)',
  'url': 'https://www.rte.ie/news/2026/1129/1600799-data-centres-ireland/',
  'data': '29 de novembro de 2026',
  'corpo': ['Os data centers da Irlanda emitiram mais de 1,7 milhão de toneladas de CO₂ em 2025, segundo uma análise da RTÉ Investigates. Quase tudo vem da eletricidade da rede.',
            'Dois novos centros movidos a gás (Echelon e EdgeConnex) somam pelo menos mais 400.000 toneladas por ano. Juntos, isso equivale a quase 40% do corte médio anual que a Irlanda precisa '
            'fazer até 2030 para cumprir as metas do clima, que é de cerca de 4,4 milhões de toneladas por ano.',
            'A Amazon responde por pouco mais da metade das emissões estimadas. Os 23 grandes campi (hyperscale) usaram 7,88 TWh em 2025, 14% a mais que em 2024. Segundo a Eirgrid, os data centers '
            'existentes, a toda capacidade, usariam mais da metade da eletricidade que o país produz hoje.',
            'Há mais oito projetos planejados, quatro já em obras. Se todos forem adiante, o setor pode chegar a 4,5 a 6 milhões de toneladas por ano.',
            'A regra nova exige que os novos data centers cubram 80% da demanda com energia renovável adicional, mas dá seis anos para isso, e nesse tempo podem usar fósseis. O governo diz que as '
            'emissões do país estão no menor nível em 36 anos. O documentário completo passa na RTÉ nesta segunda, 30 de novembro.'],
  'citacao': ('O impacto dos data centers está anulando os ganhos que temos em outros setores.', 'Hannah Daly, University College Cork')},
 {'slug': 'vinho-solar',
  'pagina': 'ambiente',
  'secao': 'Meio ambiente',
  'titulo': 'Painéis solares sobre as uvas para salvar o Riesling',
  'linha_fina': 'Na Alemanha, a sombra dos painéis manteve a acidez do vinho. Mas a colheita caiu num ano nublado.',
  'fonte': 'Euronews (Craig Sauers)',
  'url': 'https://www.euronews.com/2026/11/29/europes-wines-are-losing-their-zing-could-solar-panels-help-preserve-their-flavour',
  'data': '29 de novembro de 2026',
  'corpo': ['Com o calor, as uvas amadurecem rápido demais e o vinho perde o frescor. Pesquisadores da Universidade de Geisenheim, na região do Rheingau, na Alemanha, testaram uma solução: 552 '
            'painéis solares semitransparentes sobre fileiras de Riesling, instalados em 2022. Eles giram para seguir o sol.',
            'Em três safras, as uvas na sombra amadureceram mais devagar e mantiveram a acidez. Os painéis também protegeram contra queimadura de sol e podridão cinzenta, e ainda geram eletricidade.',
            'O preço: em 2024, um ano nublado, as videiras na sombra deram 44% menos uvas. A instalação experimental custou €350.000, e um sistema mais barato está em teste.',
            'O contexto: a colheita da Borgonha este ano ficou 26% abaixo da média de cinco anos. Desde 1980, as máximas na época de cultivo subiram cerca de 3°C na França e 2°C na Espanha e na '
            'Itália.'],
  'citacao': ('Nós definitivamente não temos mais tempo para esperar.', 'Manfred Stoll, Universidade de Geisenheim')},
 {'slug': 'autismo-diversidade',
  'pagina': 'mente',
  'secao': 'Mente e neurodiversidade',
  'titulo': 'Cérebros autistas são muito mais diversos do que a média mostra',
  'linha_fina': 'Na média, parecem iguais aos outros. Olhando pessoa por pessoa, as diferenças aparecem.',
  'fonte': 'ScienceDaily (Society for Neuroscience)',
  'url': 'https://www.sciencedaily.com/releases/2026/11/261127203622.htm',
  'data': '28 de novembro de 2026',
  'corpo': ['Pesquisadores da Universidade de Iowa, liderados por Dorit Kliemann e James Traer, analisaram exames de cérebro de adultos com e sem autismo enquanto assistiam a filmes. O estudo saiu '
            'no Journal of Neuroscience.',
            'Na média do grupo, as respostas do cérebro foram parecidas nos dois grupos. Traer disse: "Ficamos surpresos com a semelhança das médias."',
            'Mas, olhando cada pessoa, as respostas variaram muito mais entre os autistas, em quase todos os sistemas do cérebro. A maior diferença foi na rede que processa informação social.',
            'A conclusão: comparar só médias de grupo pode esconder quem a pessoa autista realmente é. Os autores sugerem estudar indivíduos ou subgrupos menores. Kliemann: identificar subgrupos '
            'pode ajudar a entender a condição com mais precisão.',
            'Limites: a notícia não informa quantas pessoas participaram, e o próximo passo é ligar essas diferenças ao comportamento. Combina com "Learning from Neurodivergent Leaders": cada '
            'cérebro autista é diferente.'],
  'citacao': ('Ficamos surpresos com a semelhança das médias.', 'James Traer, Universidade de Iowa')},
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
