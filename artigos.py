# Matérias da edição. Cada uma vira artigos/<slug>.html.
# Campos: slug, pagina (âncora da página do jornal), secao, titulo, linha_fina,
# fonte (nome), url, data, corpo (lista de parágrafos), citacao (opcional: (texto, autor)).

EDICAO = "2026-12-09"  # data da edição (AAAA-MM-DD), usada nos votos 👍/👎

ARTIGOS = [{'slug': 'ministra-confianca',
  'pagina': 'irlanda',
  'secao': 'Irlanda e Europa',
  'titulo': 'Ministra da Saúde vence a moção de confiança por 91 a 75',
  'linha_fina': 'Ela diz que os dados de uma amiga com câncer vazaram de um hospital. O Taoiseach chama o vazamento de "extremamente grave".',
  'fonte': 'RTÉ (Barry Lenihan e Mícheál Lehane)',
  'url': 'https://www.rte.ie/news/2026/1208/1602076-ireland-politics/',
  'data': '8 de dezembro de 2026',
  'corpo': ['Continuação do caso da ministra da Saúde. Na terça, o Dáil aprovou a moção de confiança em Jennifer Carroll MacNeill por 91 votos a 75.',
            'O debate girou em torno da acusação de tratamento preferencial para uma amiga de mais de 20 anos, que tem câncer em estágio quatro. A ministra disse que os dados privados da amiga foram '
            'vazados por uma unidade de saúde sem consentimento, e que não pediu nenhum tratamento especial.',
            'O Taoiseach Micheál Martin chamou o vazamento de dados de "extremamente grave" e pediu uma abordagem "justa e equilibrada". O Tánaiste Simon Harris disse ter "total confiança" nela. '
            'Mary Lou McDonald (Sinn Féin) e Ivana Bacik (Labour) votaram contra.',
            "A sessão foi suspensa por um momento durante a fala do deputado Ken O'Flynn, do Independent Ireland. Segundo a RTÉ, deputados da oposição receberam cartas de advogados sobre a "
            'divulgação das informações de saúde. Hoje o Taoiseach deve enfrentar mais perguntas, e a RTÉ diz que o vazamento teria saído do Cork University Hospital.'],
  'citacao': ('Não sou uma pessoa perfeita. Nenhum ministro, nenhum representante público e nenhum líder é.', 'Jennifer Carroll MacNeill, no Dáil')},
 {'slug': 'professores-salarios',
  'pagina': 'irlanda',
  'secao': 'Irlanda e Europa',
  'titulo': 'Professores do TUI aceitam o acordo salarial do setor público',
  'linha_fina': 'Aumento de 10,75% até março de 2029; quem ganha menos pode ter até 18,3%.',
  'fonte': "RTÉ (Brian O'Donovan)",
  'url': 'https://www.rte.ie/news/2026/1208/1602219-tui-public-sector-pay-deal/',
  'data': '8 de dezembro de 2026',
  'corpo': ["Os membros do Teachers' Union of Ireland (TUI) aprovaram o novo acordo salarial do setor público por 71% a 29%. Os professores universitários (IFUT) votaram 89,6% a favor, com "
            'participação de quase 70%. O Fórsa já tinha aceitado na semana anterior.',
            'O acordo dá 10,75% de aumento em 2 anos e 9 meses, até março de 2029: 9,75% em aumentos gerais e 1% de negociação local. Quem ganha menos pode receber até 18,3%.',
            'O limite para as regras de salário baixo sobe de €50 mil para €60 mil. O custo total é de €5,2 bilhões ao longo de cinco orçamentos. Uma segunda greve do setor público foi suspensa no '
            'mês passado.',
            'O resultado final de todos os sindicatos sai em 18 de dezembro. Anthony Quinn, presidente do TUI: "Isso é especialmente importante na profissão docente."'],
  'citacao': ('Isso é especialmente importante na profissão docente.', 'Anthony Quinn, presidente do TUI')},
 {'slug': 'amigdala-memoria',
  'pagina': 'mente',
  'secao': 'Mente e ciência',
  'titulo': 'O cérebro tem um filtro escondido que decide quais memórias guardar',
  'linha_fina': 'Estudo com 112 pacientes mostra que a amígdala marca algumas experiências para a memória de longo prazo.',
  'fonte': 'ScienceDaily (Cedars-Sinai Medical Center)',
  'url': 'https://www.sciencedaily.com/releases/2026/12/261202080920.htm',
  'data': '8 de dezembro de 2026',
  'corpo': ['Pesquisadores do Cedars-Sinai, em Los Angeles, descobriram que a amígdala, uma região do tamanho de uma noz conhecida pelas emoções, funciona como um filtro de memória. Ela marca uma '
            'pequena parte das experiências do dia a dia para guardar a longo prazo. O estudo saiu na Nature Neuroscience.',
            'É um estudo em humanos. A equipe registrou neurônios individuais em 112 pacientes que tinham eletrodos implantados para monitorar crises de epilepsia. Eles viram imagens novas e depois '
            'foram testados no mesmo dia.',
            'Quando os neurônios respondiam forte à categoria preferida de uma imagem (rostos, animais, paisagens), a pessoa lembrava melhor depois. O resultado se repetiu em dois conjuntos de dados '
            'dentro do estudo.',
            'Os autores sugerem que falhas nesse filtro podem contribuir para problemas de memória no Alzheimer e na epilepsia do lobo temporal. Mas tratamentos baseados nisso ainda não existem.',
            'Ueli Rutishauser, autor principal, diz que a atividade de certos neurônios da amígdala prevê, já na primeira vez que a pessoa vê uma imagem, se ela vai ser lembrada.'],
  'citacao': ('A atividade de tipos específicos de neurônios na amígdala prevê se a imagem será lembrada.', 'Ueli Rutishauser, Cedars-Sinai')},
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
 {'slug': 'ue-eleicoes',
  'pagina': 'irlanda',
  'secao': 'Irlanda e Europa',
  'titulo': 'A UE pode cancelar eleições nos países-membros, como dizem posts virais?',
  'linha_fina': 'Checagem da Euronews: não há prova de que von der Leyen disse isso, e a lei da UE não permite.',
  'fonte': 'Euronews Verify (James Thomas e Inês Trindade Pereira)',
  'url': 'https://www.euronews.com/2026/12/08/can-the-eu-cancel-elections-in-member-states-as-viral-posts-claim',
  'data': '8 de dezembro de 2026',
  'corpo': ['Posts virais no X dizem que Ursula von der Leyen, presidente da Comissão Europeia, afirmou que qualquer provocação russa justificaria cancelar eleições na Europa. A Euronews Verify não '
            'achou nenhuma prova: nenhum vídeo mostra isso e nenhum veículo sério noticiou.',
            'As fotos dos posts são verdadeiras, mas fora de contexto. Uma busca reversa levou a uma delas ao discurso do Estado da União, em setembro, que falou de desinformação e interferência '
            'estrangeira, mas não de cancelar eleições.',
            'Pela lei da UE, os países-membros controlam totalmente as suas eleições e declaram os resultados. A UE pode sancionar um país que mine gravemente a democracia, ou suspender o seu voto '
            'no Conselho, mas não pode cancelar uma eleição nacional.',
            'A eleição presidencial da Romênia em 2024 foi anulada pelo Tribunal Constitucional do próprio país, e não por Bruxelas.'],
  'citacao': ('Vimos repetidamente a desinformação e a interferência estrangeira tentando nos dividir.', 'Ursula von der Leyen, Estado da União, setembro')},
 {'slug': 'ozonio-antartida',
  'pagina': 'ambiente',
  'secao': 'Meio ambiente',
  'titulo': 'O buraco na camada de ozônio da Antártida, um dos maiores já vistos, se fechou',
  'linha_fina': 'O tamanho veio do tempo, não de poluentes; os cientistas veem um "sinal encorajador".',
  'fonte': 'Euronews (Craig Sauers)',
  'url': 'https://www.euronews.com/2026/12/08/encouraging-sign-antarcticas-near-record-ozone-hole-closes-as-the-polar-vortex-weakens',
  'data': '8 de dezembro de 2026',
  'corpo': ['O Copernicus, programa europeu de observação da Terra, confirmou que o buraco de ozônio da Antártida se fechou em 5 de dezembro. No pico, em setembro, ele cobria 27,44 milhões de km², '
            'quase o dobro da Antártida. Foi o terceiro maior desde 1979, atrás de 2015 e 2000.',
            'Segundo o Copernicus, o tamanho veio do tempo, não de produtos químicos: um vórtice polar forte manteve o frio até novembro, e o buraco fechou quando o vórtice enfraqueceu. A perda de '
            'ozônio deste ano ficou perto da média, o que os cientistas leem como sinal de recuperação.',
            'A NASA diz que o buraco se forma cada vez mais tarde, porque os químicos que destroem o ozônio estão diminuindo. Desde o Protocolo de Montreal, de 1987, 99% das substâncias controladas '
            'foram eliminadas.',
            'A Comissão Europeia espera a volta aos níveis de 1980 até 2040 na maior parte do mundo, 2045 no Ártico e 2066 na Antártida.'],
  'citacao': ('Um sinal encorajador de recuperação contínua, possível graças à ação global coordenada.', 'Laurence Rouil, Copernicus (CAMS)')},
 {'slug': 'ia-agua',
  'pagina': 'ambiente',
  'secao': 'Tecnologia',
  'titulo': 'A expansão da IA na Europa esbarra na falta de investimento em água',
  'linha_fina': 'Os centros de dados da UE usaram 76 bilhões de litros de água em 2025, e a UE quer triplicá-los.',
  'fonte': 'Euronews (Doloresz Katanich)',
  'url': 'https://www.euronews.com/2026/12/08/europes-ai-buildout-faces-growing-water-infrastructure-investment-gap',
  'data': '8 de dezembro de 2026',
  'corpo': ['A UE quer pelo menos triplicar a capacidade dos centros de dados em cinco a sete anos. Segundo a Comissão, eles usaram 76 bilhões de litros de água em 2025, e a UE precisa de mais €23 '
            'bilhões por ano só para cumprir as leis de água que já existem.',
            'Na Espanha, os centros de dados usaram em média 0,70 m³ de água por MWh em 2024, contra 0,58 na média da UE. A Amazon planeja investir €33,7 bilhões no país, e Aragão abriu consulta '
            'sobre três campi da AWS.',
            'Na UE, 23% da água potável tratada se perde na distribuição. Seca e calor causaram cerca de €40 bilhões em perdas em 2022. Itália, Países Baixos e Espanha ficaram por último num índice '
            'de resiliência hídrica.',
            'A Comissão redirecionou €3,1 bilhões para a resiliência hídrica, e o BEI prometeu €15 bilhões para 2025–27.'],
  'citacao': ('A água está começando a determinar onde a Europa pode construir e o que pode produzir.', 'Monika Epenstein, Kemira')}]
