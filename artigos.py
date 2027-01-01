# Matérias da edição. Cada uma vira artigos/<slug>.html.
# Campos: slug, pagina (âncora da página do jornal), secao, titulo, linha_fina,
# fonte (nome), url, data, corpo (lista de parágrafos), citacao (opcional: (texto, autor)).

EDICAO = "2027-01-01"  # data da edição (AAAA-MM-DD), usada nos votos 👍/👎

ARTIGOS = [{'slug': 'plano-clima-social',
  'pagina': 'irlanda',
  'secao': 'Irlanda e Europa',
  'titulo': 'Famílias ficam sem 663 milhões de euros em apoio de energia por atraso num plano climático',
  'linha_fina': 'A Irlanda ainda não entregou à UE o plano que libera o dinheiro do Fundo Social para o Clima.',
  'fonte': "The Irish Times (Caroline O'Doherty)",
  'url': 'https://www.irishtimes.com/ireland/2026/12/31/households-locked-out-of-663m-in-energy-supports-over-delay-in-social-climate-plan/',
  'data': '31 de dezembro de 2026',
  'corpo': ['O plano social para o clima da Irlanda liberaria 663 milhões de euros do Fundo Social para o Clima da UE. Com a parte do país, as medidas somam '
            '884 milhões.',
            'O plano deveria ter sido enviado a Bruxelas até junho de 2025. Agora o departamento diz que só haverá um evento público sobre o rascunho no fim '
            'do primeiro trimestre de 2027.',
            'Outros países andaram: o plano da Suécia foi aprovado há um ano, com quase 400 milhões de euros, e o da Holanda, há duas semanas, oferece '
            'empréstimos sem juros para reformas.',
            'Só 19% das 2,1 milhões de casas irlandesas têm classificação energética A ou B confirmada, e 41,5% não têm certificado válido.'],
  'citacao': ('A Irlanda não consegue acessar um dinheiro que poderia apoiar famílias e empresas vulneráveis quando elas mais precisam.',
              'Conselho Consultivo de Mudanças Climáticas')},
 {'slug': 'financas-2027',
  'pagina': 'irlanda',
  'secao': 'Irlanda e Europa',
  'titulo': 'Sete coisas que vão afetar o seu bolso em 2027',
  'linha_fina': 'Coluna de finanças: inflação perto de 4%, contas de luz mais caras e o risco de uma bolha da IA.',
  'fonte': 'The Irish Times (Cliff Taylor, coluna)',
  'url': 'https://www.irishtimes.com/your-money/2027/01/01/seven-things-that-will-affect-your-finances-in-2027/',
  'data': '1º de janeiro de 2027',
  'corpo': ['Este texto é uma coluna de finanças pessoais. O Banco Central prevê inflação de 3,8% na Irlanda em 2027, acima da previsão anterior de 3,1%, por '
            'causa da energia cara. Isso pode passar o aumento médio dos salários.',
            'As grandes empresas de energia já sinalizaram contas de luz e gás mais caras no começo do ano. Em novembro, o custo da eletricidade no atacado '
            'estava 120% acima de um ano antes.',
            'Sobre IA e empregos, a OCDE não viu queda geral no emprego por causa da IA em 2026, mas a contratação de recém-formados em escritório está mais '
            'lenta. O ESRI avisa que o estouro de uma bolha da IA seria "doloroso" para a Irlanda.',
            'Outros pontos: a eleição presidencial na França em abril pode mexer com os juros, e um novo plano de investimento do Estado começa em julho.']},
 {'slug': 'alzheimer-exame-sangue',
  'pagina': 'mente',
  'secao': 'Mente e ciência',
  'titulo': 'Um exame de sangue simples corrige 3 de cada 4 erros no diagnóstico de Alzheimer',
  'linha_fina': 'Quando o médico e o exame concordavam, o diagnóstico quase sempre estava certo.',
  'fonte': 'ScienceDaily / JAMA Neurology',
  'url': 'https://www.sciencedaily.com/releases/2026/12/261229020635.htm',
  'data': '30 de dezembro de 2026',
  'corpo': ['Pesquisadores da WashU Medicine, nos EUA, e da Universidade de Lund, na Suécia, testaram um exame de sangue em mais de 3.300 pessoas com '
            'problemas de memória, nos EUA, Suécia, Taiwan e Coreia do Sul.',
            'Num grupo de 1.194 pessoas, a avaliação médica sozinha errou em cerca de 26% dos casos sobre se o Alzheimer era a causa dos sintomas. Nesses '
            'casos, o exame apontou o diagnóstico certo cerca de 75% das vezes.',
            'Resultados positivos estavam certos em 94% das vezes, e negativos em 92%. Cerca de 19% tiveram um resultado "provavelmente positivo", que pede '
            'mais exames.',
            'O exame não é para quem não tem sintomas. Os autores lembram que os participantes eram pouco diversos, a maioria branca e de países de renda alta '
            'ou média.'],
  'citacao': ('Quando a impressão do médico e o exame de sangue concordavam, o diagnóstico quase sempre estava certo.', 'Suzanne Schindler, WashU Medicine')},
 {'slug': 'xtool-c1-adesivos',
  'pagina': 'mente',
  'secao': 'Crafts e máquinas',
  'titulo': 'Passo a passo: adesivos na xTool C1',
  'linha_fina': 'Tutorial para fazer adesivos recortados, pensando nas embalagens da Belle Creates.',
  'fonte': 'Semigloss Design (Emy Flint)',
  'url': 'https://www.semiglossdesign.com/stickers-c1-color-cutter',
  'data': '5 de novembro de 2026 (atualizado em 16 de novembro)',
  'corpo': ['Emy Flint mostra como fazer adesivos na xTool C1, a máquina que imprime e corta.',
            'Os passos: escolha o modo de adesivos; faça o desenho com 3 a 3,5 polegadas (cerca de 8 a 9 cm); use "imprimir e cortar" com corte do contorno '
            '(die-cut); deixe a máquina escanear sozinha; use pressão de pelo menos 220.',
            'Para corte só do adesivo (kiss-cut), ponha um retângulo de fundo com 0 mm de margem.',
            'Aviso: a máquina foi enviada para análise e o post tem links de afiliado.']},
 {'slug': 'portugal-garrafas',
  'pagina': 'irlanda',
  'secao': 'Irlanda e Europa',
  'titulo': 'Sistema de devolução de garrafas em Portugal aumenta a reciclagem em 56% e economiza 14 milhões de euros',
  'linha_fina': 'Cada garrafa ou lata custa 10 cêntimos a mais, devolvidos quando a pessoa entrega a embalagem.',
  'fonte': 'Euronews (Ana Filipa Palma)',
  'url': 'https://www.euronews.com/2026/12/31/portugals-bottle-return-scheme-has-boosted-recycling-by-56-and-saved-the-country-14m',
  'data': '31 de dezembro de 2026',
  'corpo': ['O sistema Volta começou em Portugal em abril de 2026. Cada garrafa ou lata tem 10 cêntimos a mais no preço, devolvidos quando a embalagem volta.',
            'Segundo a ONG ambiental Zero, a reciclagem de garrafas de plástico subiu 56%: foram cerca de 40 mil toneladas em 2026, contra 26 mil em 2025.',
            'O Estado deve economizar pelo menos 11,6 milhões de euros numa taxa da UE que cobra 800 euros por tonelada de embalagem de plástico não '
            'reciclada. As câmaras municipais devem poupar mais 2,4 milhões.',
            'Os números ainda não incluem as latas de alumínio, e a Zero espera economias maiores em 2027.']},
 {'slug': 'glitter-vegetal',
  'pagina': 'ambiente',
  'secao': 'Meio ambiente',
  'titulo': 'O glitter está chegando aos recifes de coral. Uma alternativa vegetal pode acabar com essa poluição?',
  'linha_fina': 'Uma empresa de Cambridge faz glitter de celulose que se desfaz no mar.',
  'fonte': 'Euronews (Angela Symons)',
  'url': 'https://www.euronews.com/2026/12/31/your-party-glitter-could-end-up-in-the-ocean-is-this-plant-based-alternative-the-solution',
  'data': '31 de dezembro de 2026',
  'corpo': ['A Sparxell, fundada por cientistas da Universidade de Cambridge, faz glitter de celulose e diz que ele é o primeiro biodegradável no mar. Em '
            'testes independentes, 84% se desfez na água do mar em dois meses.',
            'O material passou do limite de 70% no teste de biodegradação marinha da OCDE.',
            'Na UE, a venda de glitter de plástico solto para artesanato e brinquedos está proibida desde 2023. Para cosméticos, os prazos vão de outubro de '
            '2027 a 2035. Glitter colado ou fixo em produtos não entra na regra.',
            'O mercado mundial de glitter foi avaliado em 353 milhões de dólares em 2020 e deve chegar a 526 milhões em 2026.'],
  'citacao': ('As pessoas não deveriam ter que escolher entre aproveitar produtos festivos e um oceano limpo.', 'Benjamin Droguet, Sparxell')},
 {'slug': 'banco-holandes-ciber',
  'pagina': 'ambiente',
  'secao': 'Tecnologia',
  'titulo': 'Banco holandês suspende novas contas por ameaça de crime cibernético',
  'linha_fina': 'O ASN Bank diz que é precaução e que não há sinal de invasão.',
  'fonte': 'Euronews (Greta Ruffino)',
  'url': 'https://www.euronews.com/2026/12/31/dutch-bank-suspends-new-account-applications-amid-cybercrime-threat',
  'data': '31 de dezembro de 2026',
  'corpo': ['O ASN Bank, banco estatal da Holanda, parou temporariamente de aceitar pedidos de novas contas e seguros por causa de preocupações com segurança '
            'digital.',
            'O banco diz que é uma precaução contra "uma ameaça contínua de crime cibernético" e que não há provas de que hackers entraram nos sistemas. Os '
            'clientes atuais continuam usando tudo normalmente.',
            'Outros três bancos holandeses, Ayvens Bank, BNG e NIBC, limitaram alguns serviços online na mesma semana. Na Itália, a empresa de tecnologia '
            'bancária CSE suspendeu serviços no Ano-Novo depois de um ataque.',
            'O Banco Central Europeu avisou em dezembro que fornecedores externos de tecnologia respondem por cerca de 40% dos incidentes graves nos grandes '
            'bancos.'],
  'citacao': ('Essa medida infelizmente é necessária por causa da ameaça persistente de crime cibernético.', 'ASN Bank, em comunicado')}]
