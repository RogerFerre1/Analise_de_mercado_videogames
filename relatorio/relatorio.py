from fpdf import FPDF

class PDF(FPDF):
    def titulo(self, label):
        self.set_font('helvetica', 'B', size=24)
        self.cell(0, 60, label, 0, 1, 'C')

    def sub_titulo(self, label):
        self.set_font('helvetica', 'I', size=16)
        self.cell(0, 10, label, 0, 1, 'C')
    
    def linha_centralizada(self, label):
        self.set_font('helvetica', '', size=12)
        self.cell(0, 10, label, 0, 1, 'C')

    def titulo_base(self, label):
        self.set_font('helvetica', 'B', size=16)
        self.cell(0, 8, label, 0, 1, 'L')
        self.ln()

    def subtitulo_base(self, label):
        self.set_font('helvetica', 'B', size=14)
        self.cell(0, 6, label, 0, 1, 'L')
        self.ln()

    def sub_subtitulo_base(self, label):
        self.set_font('helvetica', 'B', size=12)
        self.cell(0, 4, label, 0, 1, 'L')
        self.ln()
    
    def sub_sub_subtitulo_base(self, label):
        self.set_font('helvetica', 'B', size=10)
        self.cell(0, 2, label, 0, 1, 'L')
        self.ln()

    def paragrafo(self, text):
        self.set_font('helvetica', 'B', size=12)
        self.multi_cell(0, 7, text)
        self.ln()

    def imagem(self, img, x, y, w):
        self.image(img, x, y, w)

    def adicionar_sumario(self, titulo, nivel=1):
        tab = "     " * (nivel - 1)
        self.cell(0, 8, f"{tab}{titulo}", ln=True)

pdf = PDF()

# Pág 1
pdf.add_page()

pdf.titulo('Análise de dados')
pdf.sub_titulo('MERCADO DE GAMES:\n')
pdf.sub_titulo('ANÁLISE ESTATÍSTICA DOS JOGOS MAIS VENDIDOS (1980 - 2020)')

pdf.image('games.jpg', 40, 130, 130)
pdf.ln(160)
pdf.linha_centralizada('Autor: Roger Ferreira de Souza')

# Pág 2
pdf.add_page()

pdf.adicionar_sumario('1. Introdução', nivel=1)
pdf.adicionar_sumario('2. Análise dos dados', nivel=1)
pdf.adicionar_sumario('PARTE 1 - Panorama Geral', nivel=2)
pdf.adicionar_sumario('1.1 Plataformas Mais Vendidas Globalmente', nivel=3)
pdf.adicionar_sumario('1.2 Vendas por Plataforma: Análise Regional', nivel=3)
pdf.adicionar_sumario('1.3 Distribuição Global de Vendas por Região', nivel=3)
pdf.adicionar_sumario('PARTE 2 - Análise de Preferências do Público', nivel=2)
pdf.adicionar_sumario('2.1 - Gêneros mais vendidos', nivel=3)
pdf.adicionar_sumario('2.1.1 - Globalmente', nivel=4)
pdf.adicionar_sumario('2.1.1.1 - Gráfico de pizza', nivel=5)
pdf.adicionar_sumario('2.1.1.2 - Gráfico de barras', nivel=5)
pdf.adicionar_sumario('2.1.2 - América do Norte(NA)', nivel=4)
pdf.adicionar_sumario('2.1.3 - Europa(EU)', nivel=4)
pdf.adicionar_sumario('2.1.4 - Japão(JP)', nivel=4)
pdf.adicionar_sumario('2.1.5 - Outros', nivel=4)
pdf.adicionar_sumario('2.2 - Gêneros de Jogos: Evolução ao Longo dos Anos', nivel=3)
pdf.adicionar_sumario('2.3 - Análise das Vendas por Classificação Etária', nivel=3)
pdf.adicionar_sumario('PARTE 3 - Avaliação de Qualidade', nivel=2)
pdf.adicionar_sumario('3.1 - Gêneros mais bem avaliados', nivel=3)
pdf.adicionar_sumario('3.1.1 - Mais bem avaliados pela crítica', nivel=4)
pdf.adicionar_sumario('3.1.2 - Mais bem avaliados pelos usuários', nivel=4)
pdf.adicionar_sumario('3.2 -  Evolução das notas ao longo do tempo', nivel=3)
pdf.adicionar_sumario('PARTE 4 - Mercado e Desempenho das Empresas', nivel=2)
pdf.adicionar_sumario('4.1 - Publishers que alcançaram as maiores notas', nivel=3)
pdf.adicionar_sumario('4.2 - Editoras com mais lançamentos ao longo dos anos', nivel=3)
pdf.adicionar_sumario('4.3 - Desenvolvedoras com as melhores notas', nivel=3)
pdf.adicionar_sumario('4.4 - Correlação entre vendas e nota da crítica', nivel=3)
pdf.adicionar_sumario('3. Conclusão', nivel=1)

# Pág 3
pdf.add_page()

pdf.titulo_base('1. Introdução')
pdf.paragrafo('A indústria de games ultrapassou há muito tempo a categoria de simples entretenimento, consolidando-se como um dos setores mais lucrativos e influentes do mercado global. Estima-se que o segmento movimente centenas de bilhões de dólares anualmente, superando indústrias tradicionais como o cinema e a música, e tornando-se peça fundamental da cultura contemporânea.')
pdf.paragrafo('Esse crescimento foi impulsionado por avanços tecnológicos, pela popularização das plataformas digitais e pela transformação dos hábitos de consumo. Jogos, antes restritos a consoles e arcades, expandiram-se para computadores, dispositivos móveis e serviços de streaming, atingindo públicos de todas as idades e perfis.')
pdf.paragrafo('Neste contexto, compreender as dinâmicas que moldam o sucesso dos jogos torna-se essencial para entender o comportamento do mercado. Este estudo propõe uma análise estatística dos games mais vendidos entre 1980 e 2020, utilizando dados disponibilizados no Kaggle para investigar padrões e tendências históricas.')
pdf.paragrafo('O objetivo é examinar as preferências do público por gênero de jogo, o desempenho das desenvolvedoras e publishers, o posicionamento dos consumidores em relação à qualidade dos títulos e possíveis correlações entre fatores como data de lançamento, gênero e sucesso comercial.')
pdf.paragrafo('A análise busca oferecer uma visão ampla e fundamentada sobre o mercado de games, fornecendo insights que possam apoiar decisões estratégicas no desenvolvimento de novos produtos, campanhas de marketing e investimentos no setor.')

# Pág 4
pdf.add_page()

pdf.titulo_base('2. Análise dos dados')
pdf.paragrafo('A análise dos dados será conduzida de forma estruturada, dividida em quatro partes, cada uma abordando um aspecto específico do mercado de games. Cada seção tem um objetivo claro, permitindo uma compreensão mais profunda de diferentes dimensões do setor.')
pdf.subtitulo_base('PARTE 1 - Panorama Geral')
pdf.paragrafo('Esta parte apresenta uma visão geral do mercado, destacando as plataformas, regiões e volumes de vendas. O objetivo é identificar tendências macro e padrões iniciais de onde o mercado está mais lucrativo e como as vendas se distribuem geograficamente.')
pdf.subtitulo_base('PARTE 2 - Análise de Preferências do Público')
pdf.paragrafo('Aqui, analisamos os comportamentos de consumo, identificando quais gêneros de jogos têm maior apelo comercial e como as preferências do público mudam ao longo do tempo. Também investigamos as faixas etárias com maior índice de vendas.')
pdf.subtitulo_base('PARTE 3 - Avaliação de Qualidade')
pdf.paragrafo('Focamos na qualidade dos jogos, comparando avaliações da crítica especializada e dos jogadores. O objetivo é entender como o mercado valoriza diferentes gêneros e analisar a evolução das notas ao longo dos anos.')
pdf.subtitulo_base('PARTE 4 - Mercado e Desempenho das Empresas')
pdf.paragrafo('Por fim, analisamos as empresas do setor, destacando as publishers e desenvolvedoras com maior sucesso em vendas e consistência de qualidade. Investigamos também a relação entre recepção crítica e sucesso comercial.')

# Pág 5
pdf.add_page()

pdf.titulo_base('PARTE 1 - Panorama Geral')
pdf.subtitulo_base('1.1 Plataformas Mais Vendidas Globalmente')
pdf.paragrafo('O gráfico de barras evidencia a ampla liderança do PlayStation 2 em vendas de jogos, superando de forma significativa seus concorrentes. Por se tratar do console mais vendido da história até então, o PS2 representava a principal vitrine para desenvolvedoras que buscavam visibilidade e alcance global. Logo atrás aparecem o Xbox 360 e o PlayStation 3, que protagonizaram uma das gerações mais longas e competitivas do mercado, marcada pela intensa rivalidade entre plataformas e pela consequente expansão da base de consumidores.')
pdf.paragrafo('Nota-se também a relevância de plataformas da Nintendo, como o Wii e o DS, que mantiveram altas vendas graças à proposta voltada a públicos casuais e experiências inovadoras. Esse panorama demostra que, apesar do domínio da Sony e da Microsoft, o mercado se diversificou, atendendo diferentes perfis de jogadores abrindo uma ampla gama de possibilidades.')
pdf.paragrafo('Esses dados reforçam como a primeira década dos anos 2000 consolidou o domínio das grandes fabricantes(Sony, Microsoft e Nintendo), definindo as bases da competição que se mantém até hoje.')
pdf.image('graficos/1.1-Grafico_plat_mais_vend.png', 10, 160, 200)

# Pág 6
pdf.add_page()

pdf.subtitulo_base('1.2 Vendas por Plataforma: Análise Regional')
pdf.paragrafo('O heatmap reforça que o PlayStation 2 lidera as vendas globais de jogos, seguido de perto por Xbox 360, PlayStation 3 e Wii. Observa-se que a América do Norte é o principal motor de vendas em praticamente todas as plataformas, especialmente no caso do Xbox 360, que apresenta forte concentração nesse mercado. Já a Europa acompanha o ritmo com números expressivos para as plataformas da Sony, enquanto o Japão mostra um padrão diferenciado, destacando-se nas vendas de títulos para Nintendo DS e PlayStation, reflexo da preferência local por desenvolvedoras e franquias japonesas.')
pdf.paragrafo('Esses dados revelam como as preferências regionais influenciam diretamente o sucesso comercial dos consoles, e reforçam o domínio histórico das três grandes fabricantes(Sony, Microsoft e Nintendo), que souberam adaptar seus catálogos e estratégias de mercado para diferentes públicos ao redor do mundo.')
pdf.image('graficos/1.2-Grafico_plats_reg.png', 10, 150, 200)

# Pág 7
pdf.add_page()

pdf.subtitulo_base('1.3 Distribuição Global de Vendas por Região')
pdf.paragrafo('O gráfico de pizza evidencia a distribuição do mercado global de jogos por região. A América do Norte representa mais da metade das vendas globais(51,15%), consolidando-se como o maior e mais lucrativo mercado. Essa predominância reforça sua forte influência sobre o desenvolvimento e as tendências da indústria, já que as empresas tendem a adaptar seus lançamentos aos hábitos e preferências desse público.')
pdf.paragrafo('A Europa aparece em segundo lugar com 30,27%, também exercendo papel relevante na definição de estratégias globais de venda. Já o Japão, apesar de representar apenas 8,07% do volume total, se destaca por sua identidade cultural única, com títulos e gêneros que se diferenciam fortemente do padrão ocidental - fator que garante ao país grande relevância criativa e simbólica dentro do mercado.')
pdf.paragrafo('As demais regiões somam 10,52%, compondo um conjunto de mercados emergentes que, embora ainda pequenos, têm mostrado crescimento constante e representam oportunidades de expansão para o setor.')
pdf.image('graficos/1.3-Grafico_vend_reg.png', 10, 150, 200)


# Pág 8
pdf.add_page()

pdf.titulo_base('PARTE 2 - Análise de Preferências do Público')
pdf.subtitulo_base('2.1 - Gêneros mais vendidos')
pdf.sub_subtitulo_base('2.1.1 - Globalmente')
pdf.sub_sub_subtitulo_base('2.1.1.1 - Gráfico de pizza')
pdf.paragrafo('Nesta etapa, o objetivo é identificar quais gêneros de jogos apresentam maior apelo comercial no mercado global. Para isso, foram utilizados dois gráficos complementares: um gráfico de pizza e um gráfico de barras, ambos representando as vendas totais por gênero.')
pdf.paragrafo('o gráfico de pizza apresenta a proporção que cada gênero ocupa no total de vendas globais, permitindo visualizar de forma intuitiva a participação relativa de cada categoria no mercado. Observa-se que o gênero Ação lidera com cerca de 19,6% do total de vendas, seguido por Esportes(14,9%), Tiro(11,8%) e RPG(10,5%). Os demais gêneros, como Quebra-cabeças(1,80%), Estratégia(1,29%) e Simulação(3,89%) ocupam as menores porcentagens por se tratarem de jogos de nicho, os quais não chamam muito a atenção de consumidores comuns.')
pdf.image('graficos/2.1.1-Grafico_genmaisvend_global_1.png', 10, 140, 200)

# Pág 9
pdf.add_page()

pdf.sub_sub_subtitulo_base('2.1.1.2 - Gráfico de barras')
pdf.paragrafo('Já o gráfico de barras complementa a análise ao destacar as diferenças absolutas nos volumes de venda, facilitando a comparação direta entre os gêneros. Nota-se novamente o predomínio do gênero Ação, com vendas significativamente superiores às demais categorias, seguido de Esportes e Tiro, que também se destacam como gêneros de forte desempenho comercial.')
pdf.paragrafo('A combinação dos dois gráficos oferece uma visão mais completa: o gráfico de pizza evidencia o peso percentual de cada gênero no mercado, enquanto o gráfico de barras reforça a disparidade quantitativa entre eles, permitindo compreender tanto a estrutura de participação quanto a hierarquia de vendas no setor global de games.')
pdf.image('graficos/2.1.1-Grafico_genmaisvend_global_2.png', 10, 150, 200)

# Pág 10
pdf.add_page()

pdf.sub_subtitulo_base('2.1.2 - América do Norte(NA)')
pdf.paragrafo('O gráfico de barras apresenta a distribuição das vendas por gênero na região da América do Norte(NA), revelando um padrão de preferência bastante definido entre os consumidores. Observa-se o predomínio dos gêneros Ação, Esportes e Tiro, que juntos concentram a maior parte das vendas regionais. Essa predominância reflete o perfil de consumo característico do mercado norte-americano, historicamente voltado para jogos dinâmicos, competitivos e com forte apelo de desempenho individual.')
pdf.paragrafo('Por outro lado, gêneros como Simulação, Quebra-cabeças, e Estratégia apresentam participação significativamente menor, indicando um interesse mais restrito por experiências voltadas à gestão, raciocínio ou narrativa. Essa disparidade entre gêneros de ação e os de estratégia reforça a influência da América do Norte nas tendências globais de vendas, uma vez que a região representa uma das maiores parcelas do mercado mundial de games.')
pdf.paragrafo('De modo geral, o comportamento do consumidor norte-americano evidencia uma clara preferência por títulos de ritmo acelerado e mecânicas voltadas à competição, fatores que moldam diretamente o desenvolvimento e o direcionamento comercial da indústria de jogos.')
pdf.image('graficos/2.1.2-Grafico_genmaisvend_na.png', 10, 150, 200)

# Pág 11
pdf.add_page()

pdf.sub_subtitulo_base('2.1.3 - Europa(EU)')
pdf.paragrafo('O gráfico de barras apresenta a distribuição das vendas por gênero na Europa(EU), revelando um padrão de consumo semelhante ao observado na América do Norte. Os gêneros Ação, Esportes e Tiro lideram as vendas, indicando uma forte preferência do público europeu por jogos com dinâmica intensa, foco em desempenho e experiências competitivas, características alinhadas ao perfil de jogadores ocidentais.')
pdf.paragrafo('Embora a hierarquia dos gêneros seja parecida entre as duas regiões, observa-se que, na Europa, o gênero Corrida ocupa uma posição de destaque ligeiramente superior em relação ao mercado norte-americano. Essa particularidade pode estar relacionada à tradição europeia em esportes automobilísticos, refletida também no interesse por jogos desse tipo.')
pdf.paragrafo('Na parte inferior do gráfico, gêneros como Quebra-cabeça, Aventura, e Estratégia apresentam vendas modestas, reforçando a tendência de menor apelo desses estilos mais voltados à lógica, narrativa ou planejamento. Essa distribuição evidencia que, mesmo em mercados culturalmente distintos, as preferências por gêneros de ritmo acelerado e com foco em ação continuam dominantes.')
pdf.paragrafo('De forma geral, o comportamento do consumidor europeu segue os mesmos padrões globais, contribuindo para a consolidação de tendências que priorizam experiências interativas rápidas, desafiadoras e visualmente intensas, fatores que influenciam diretamente as estratégias de produção e marketing da indústria de games.')
pdf.image('graficos/2.1.3-Grafico_genmaisvend_eu.png', 10, 165, 200, 130)

# Pág 12
pdf.add_page()

pdf.sub_subtitulo_base('2.1.4 - Japão(JP)')
pdf.paragrafo('O gráfico de barras apresenta a distribuição das vendas por gênero no Japão(JP), revelando um perfil de consumo significativamente distinto em relação aos mercados ocidentais. O destaque absoluto do gênero RPG, com ampla vantagem sobre os demais, evidencia uma preferência cultural profundamente enraizada no estilo de jogo voltado à narrativa, progressão de personagens e exploração detalhada de mundos fictícios.')
pdf.paragrafo('Essa predominância dos RPGs no mercado japonês não é uma surpresa, considerando a rica tradição do país na produção de títulos icônicos como Final Fantasy, Dragon Quest e Pokémon. Desde cedo, os jogadores japoneses são expostos a experiências com histórias densas, desenvolvimento estratégico e o conhecido grind de níveis, elementos que se tornaram parte do DNA gamer da região.')
pdf.paragrafo('Logo após o RPG, os gêneros Ação e Plataforma aparecem com bons números de vendas, reforçando o gosto por jogos mecânicos, muitas vezes baseados em séries de longa data como Mario ou Mega-Man. Em contraste, gêneros como Tiro e Esportes, que dominam as vendas na América do Norte e Europa, ocupam posições secundárias no Japão, revelando um menor apelo por títulos competitivos ou voltados à simulação esportiva.')
pdf.paragrafo('De forma geral, o mercado japonês demonstra uma forte identidade própria, onde o envolvimento emocional, a construção de mundos ricos e a progressão de personagens têm mais peso do que a ação frenética ou a competição direta. Essa preferência molda não apenas as vendas locais, mas também influencia o desenvolvimento de jogos que ganham espaço globalmente, especialmente entre os fãs de RPGs ao redor do mundo.')
pdf.image('graficos/2.1.4-Grafico_genmaisvend_jp.png', 10, 180, 200, 115)

# Pág 13
pdf.add_page()

pdf.sub_subtitulo_base('2.1.5 - Outros')
pdf.paragrafo('O gráfico de barras apresenta os gêneros mais vendidos nos demais países, excluindo as principais regiões analisadas anteriormente (América do Norte, Europa e Japão). A liderança absoluta do gênero Ação, seguido de Esportes e Tiro, evidencia uma tendência semelhante à dos mercados ocidentais, com forte preferência por jogos dinâmicos, competitivos e com alto apelo visual.')
pdf.paragrafo('No entanto, ao observar os dados mais de perto, percebe-se uma maior diversidade na distribuição dos gêneros intermediários, como Corrida, Misc e RPG, o que pode indicar um mercado mais aberto a diferentes estilos de jogo. Essa variedade reflete, possivelmente, as diferentes culturas e níveis de acesso à tecnologia e plataformas de jogos nessas regiões, que englobam países da América Latina, África, Sudeste Asiático e Oceania.')
pdf.paragrafo('Diferentemente do Japão, onde o RPG lidera com folga, aqui o gênero aparece apenas na sexta posição, ainda assim com um volume considerável de vendas. Gêneros como Quebra-cabeça, Aventura e Estratégia mantêm participação modesta, o que pode estar relacionado a uma menor penetração de jogos com foco em narrativa ou mecânicas mais lentas, exigindo maior envolvimento do jogador.')
pdf.paragrafo('De forma geral, os dados revelam que, embora os gêneros mais populares nos grandes mercados ainda liderem, os demais países apresentam um panorama um pouco mais equilibrado, com espaço para uma gama mais ampla de preferências. Essa característica pode representar uma oportunidade estratégica para desenvolvedores independentes ou títulos de nicho, que buscam mercados alternativos fora dos grandes polos tradicionais.')
pdf.image('graficos/2.1.5-Grafico_genmaisvend_oth.png', 10, 180, 200, 115)

# Pág 14
pdf.add_page()

pdf.subtitulo_base('2.2 - Gêneros de Jogos: Evolução ao Longo dos Anos')
pdf.paragrafo('O conjunto de gráficos de linha ilustra a evolução das vendas globais de jogos por gênero ao longo dos anos, permitindo observar não apenas os picos de popularidade de determinados estilos de jogo, mas também mudanças no comportamento de consumo e na dinâmica da própria indústria.')
pdf.paragrafo('Observa-se um claro predomínio dos gêneros Ação, Esportes e Tiro, especialmente entre os anos 2005 e 2012, período em que essas categorias atingem seus maiores volumes de vendas, ultrapassando a marca de 100 milhões de unidades em alguns casos. Essa concentração de sucesso coincide com o auge de consoles como PlayStation 2, Xbox 360 e Wii, além da consolidação de franquias de grande apelo comercial, como Call of Duty, FIFA e Grand Theft Auto. O sucesso desses gêneros está fortemente associado à preferência por jogos com mecânicas rápidas, alta competitividade e apelo visual, características que dominam o cenário global neste período.')
pdf.paragrafo('Em contraste, gêneros como Quebra-cabeça, Estratégia e Simulação apresentaram participação muito mais modesta ao longo das décadas, raramente ultrapassando os 20 milhões de unidades vendidas por ano. Essa diferença indica que experiências de jogo voltadas ao raciocínio lógico, planejamento e gestão permanecem como nichos dentro da indústria, mesmo nos períodos de maior diversidade de plataformas e públicos. Ainda que apresentem certa estabilidade, esses gêneros não acompanharam o ritmo de crescimento dos títulos de ação ou esportes, sugerindo um público mais específico e menos impactado por grandes movimentos de mercado.')
pdf.paragrafo('Outros gêneros, como RPG e Plataforma, demonstram trajetórias interessantes: enquanto os RPGs mantêm uma trajetória estável com picos regulares, indicando um público fiel, os jogos de plataforma mostram alta volatilidade, com oscilações bruscas ao longo dos anos. Essa instabilidade pode estar relacionada à dependência de títulos icônicos, como Super Mario, e à transição entre gerações de consoles.')
pdf.paragrafo('Já os gêneros Aventura e Misc ocupam uma posição intermediária, com momentos de crescimento, mas sem alcançar os patamares dos líderes. Seu desempenho sugere popularidade pontual, muitas vezes impulsionada por tendências temporárias ou lançamentos específicos de sucesso.')

# Pág 15
pdf.add_page()

pdf.paragrafo('De modo geral, o comportamento global do consumidor de jogos eletrônicos ao longo das últimas quatro décadas reflete uma forte preferência por experiências intensas, competitivas e visualmente impactantes, o que impulsiona os gêneros de maior dinamismo. No entanto, também evidencia uma segmentação clara de nichos que continuam sustentando vendas consistentes, mesmo sem alcançar o mainstream. Esse padrão reforça o papel central de certos gêneros na formação de tendências de mercado globais e revela como o histórico de lançamentos e o avanço tecnológico moldaram os hábitos de consumo da indústria de games.')
pdf.image('graficos/2.2-Grafico_tend_vendglob_gen.png', 10, 80, 200)

# Pág 16
pdf.add_page()

pdf.subtitulo_base('2.3 - Análise das Vendas por Classificação Etária')
pdf.paragrafo('O gráfico de barras evidencia a distribuição global das vendas de jogos eletrônicos segundo a sua classificação etária(rating), revelando um padrão claro de consumo. Os dados apontam que os títulos com classificação Everyone(E), ou seja, apropriados para todas as idades dominam amplamente o mercado, acumulando o maior volume de vendas. Esse destaque pode ser atribuído ao alcance ampliado desse tipo de conteúdo, que consegue atingir desde crianças até adultos, sendo uma escolha segura para famílias e presente em muitas franquias de apelo universal, como Mario, Pokémon, e Just Dance.')
pdf.paragrafo('Na sequência, as classificações Mature(M) e Teen(T) aparecem praticamente empatadas, ambas com volumes expressivos de vendas. Jogos classificados como Mature fazem sucesso entre o público jovem-adulto por apresentarem temáticas mais densas, como violência explícita, linguagem forte e narrativas complexas, elementos recorrentes em franquias como Call of Duty, Grand Theft Auto(GTA) e The Witcher. Já os jogos Teen oferecem experiências semelhantes, mas com uma abordagem mais moderada, adaptada ao público a partir de 13 anos, equilibrando ação, humor e temas sociais de forma mais acessível.')
pdf.paragrafo('Em contraste, títulos com a classificação Everyone 10+(E10+) registram um volume significativamente menor de vendas. Esse dado pode ser explicado pela posição intermediária pouco clara que essa classificação ocupa: ela é mais restritiva que o Everyone, mas não oferece o apelo de maturidade que os ratings Teen ou Mature carregam. Assim, pode acabar sendo menos atrativa tanto para os públicos mais jovens quanto para os mais velhos.')
pdf.paragrafo('Por fim, a categoria Adults Only(AO) praticamente não aparece no gráfico, refletindo sua baixa comercialização no mercado mainstream. Jogos com esse rating enfrentam severas restrições de distribuição, tanto em lojas físicas quanto em plataformas digitais, devido ao seu conteúdo altamente explícito. Essa limitação visa preservar a integridade das vitrines de venda, frequentadas por públicos variados, especialmente crianças e adolescentes. Na prática, poucos jogos recebem essa classificação, o que contribui diretamente para seus baixos números de venda.')

# Pág 17
pdf.add_page()

pdf.paragrafo('De maneira geral, o comportamento do consumidor reflete uma clara preferência por títulos amplamente acessíveis e experiências que equilibram entretenimento com conteúdo apropriado. Ao mesmo tempo, há um mercado robusto para jogos de temáticas maduras, ainda que seu alcance comercial seja mais restrito por questões regulatórias e de faixa etária.')
pdf.paragrafo('Observação: Registros com valor ausente ou "Não avaliado" na coluna Rating foram removidos do conjunto de dados. Essa decisão visa garantir que a análise reflita apenas classificações atribuídas oficialmente, mantendo a consistência dos resultados.')
pdf.image('graficos/2.3-Grafico_rating_mais_vend.png', 10, 120, 200)

# Pág 18
pdf.add_page()

pdf.titulo_base('PARTE 3 - Avaliação de Qualidade')
pdf.subtitulo_base('3.1 - Gêneros mais bem avaliados')
pdf.sub_subtitulo_base('3.1.1 - Mais bem avaliados pela crítica')
pdf.paragrafo('O gráfico de barras apresenta a média das notas críticas (Critic Score) por gênero, revelando um padrão claro sobre como diferentes estilos de jogo são avaliados pela crítica especializada. Observa-se que o gênero RPG aparece com a maior média de avaliações, indicando que títulos desse gênero costumam receber melhor recepção crítica, geralmente por oferecerem narrativas profundas, desenvolvimento de personagens e design de mundo que a crítica tende a valorizar.')
pdf.paragrafo('Em seguida, gêneros como Estratégia e Esportes também figuram entre os mais bem avaliados. No caso de Estratégia, a elevada média pode refletir a valorização de complexidade tática e design refinado. Já Esportes, apesar de ser um gênero com muitos lançamentos de natureza anual, aqui mostra média alta, o que pode indicar que os títulos mais representativos ou populares (franquias bem executadas) elevam a média do grupo.')
pdf.paragrafo('No outro extremo, gêneros com menor média aparecem como Aventura, Misc e Ação (observando o gráfico, Ação tem grande volume de títulos lançados, 1890 jogos mas não a média mais alta). Esse padrão sugere que um alto volume de lançamentos não implica automaticamente em média crítica superior: gêneros altamente comercializados e com produção massiva podem incluir muitos títulos de menor orçamento ou repetitivos, o que tende a "diluir" a média. Por exemplo, Ação concentra o maior número de jogos (1890), mas sua média é intermediária, sinal de grande oferta com variabilidade de qualidade.')
pdf.paragrafo('Também é importante observar as anotações de contagem por gênero (ex.: RPG 737 jogos, Estratégia 302, Esportes 1194, Tiro 944, Corrida 742, etc.). Essas contagens afetam a robustez das médias: médias de gêneros com poucos títulos são mais instáveis e sensíveis a outliers, enquanto gêneros com muitos lançamentos (como Ação ou Esportes) produzem médias mais representativas da amostra total. Portanto, qualquer interpretação deve considerar tanto a média quanto o tamanho da amostra.')

# Pág 19
pdf.add_page()

pdf.paragrafo('De modo geral, o gráfico sugere uma tendência: gêneros que priorizam profundidade narrativa e inovação de design (ex. RPG, Estratégia) tendem a receber melhores avaliações críticas, enquanto gêneros de grande produção comercial apresentam maior variabilidade e médias menos elevadas, refletindo o balanço entre produção em massa e excelência editorial.')
pdf.image('graficos/3.1.1-Grafico_media_score_gen.png', 10, 80, 200)

# Pág 20
pdf.add_page()

pdf.sub_subtitulo_base('3.1.2 - Mais bem avaliados pelos usuários')
pdf.paragrafo('O gráfico apresenta a média de avaliação dos usuários(User Score) para diferentes gêneros de jogos. Ainda que os valores variem dentro de uma faixa estreita (entre 6,9 e 7,6), é possível identificar padrões relevantes sobre a percepção do público.')
pdf.paragrafo('O destaque fica para o gênero RPG, que novamente lidera em termos de qualidade percebida. Isso reforça a forte aceitação de jogos focados em narrativa, exploração e progressão de personagem, características que favorecem a imersão e a valorização da experiência pelo jogador.')
pdf.paragrafo('Gêneros como Luta, Estratégia e Plataforma também se posicionam com boas médias, evidenciando uma base de jogadores fiel e satisfeita, mesmo com menor volume de títulos disponíveis no mercado.')
pdf.paragrafo('Por outro lado, gêneros com grande volume de lançamentos, como Ação, Corrida e Esportes, obtêm notas médias inferiores, sugerindo uma possível saturação do mercado ou falta de inovação percebida pelo público. A queda na média desses gêneros pode refletir a dificuldade de manter padrões de qualidade consistentes diante da alta demanda e produção em massa.')
pdf.paragrafo('Finalmente, gêneros como Simulação, Quebra-cabeça e Misc apresentam médias mais baixas, indicando uma receptividade mais variada por parte dos usuários. Esses gêneros frequentemente envolvem propostas alternativas ou experiências mais subjetivas, o que pode gerar avaliações menos consistentes.')
pdf.image('graficos/3.1.2-Grafico_med_score_usuarios.png', 10, 200, 200)

# Pág 21
pdf.add_page()

pdf.subtitulo_base('3.2 -  Evolução das notas ao longo do tempo')
pdf.paragrafo('O gráfico de linhas apresenta a evolução da média das notas da crítica ao longo dos anos, revelando variações marcantes no desempenho dos jogos conforme as diferentes gerações de consoles. Entre o início da década de 1990 e os anos 2000, observa-se um expressivo aumento nas avaliações, refletindo um período de grande inovação tecnológica e criativa na indústria dos games. Consoles como o PlayStation 2 e seus concorrentes revolucionaram o mercado, oferecendo recusos gráficos e de processamento muito superiores à geração anterior, o que permitiu experiências mais imersivas e complexas, impulsionando as notas médias da crítica.')
pdf.paragrafo('Após esse auge, nota-se uma tendência de queda gradual nas avaliações. Essa diminuição pode estar associada à maturação do mercado e à redução no impacto das inovações técnicas, já que as gerações seguintes de consoles apresentaram saltos tecnológicos menos expressivos. Além disso, o aumento na produção de títulos semelhantes e fórmulas repetitivas pode ter contribuído para uma recepção crítica mais moderada, com menos obras realmente inovadoras se destacando.')
pdf.paragrafo('De forma geral, o gráfico evidencia que a crítica valoriza fortemente períodos de transição e inovação, enquanto momentos de estabilidade tecnológica tendem a resultar em avaliações mais regulares, refletindo um mercado maduro, mas menos surpreendente.')
pdf.image('graficos/3.2-Graficos_evolucao_notas.png', 10, 180, 200)

# Pág 22
pdf.add_page()

pdf.titulo_base('PARTE 4 - Mercado e Desempenho das Empresas')
pdf.subtitulo_base('4.1 - Publishers que alcançaram as maiores notas')
pdf.paragrafo('O gráfico de barras apresenta as publishers que alcançaram as maiores médias de notas da crítica, evidenciando um grupo seleto de empresas reconhecidas por lançarem títulos de alta qualidade e forte impacto no mercado. No topo do ranking está a Valve, amplamente respeitada por sua consistência e inovação em jogos que marcaram gerações, como Half-Life, Portal e Counter-Strike. Sua capacidade de unir design criativo, mecânicas refinadas e avanços tecnológicos a consolidou como referência em excelência crítica.')
pdf.paragrafo('Logo em seguida aparece a Valve Software, subsidiária responsável pelo desenvolvimento direto de alguns dos maiores sucessos da empressa, reforçando o domínio da marca no topo da lista. Outras desenvolvedoras como Blue Byte e Number One também se destacam por entregarem experiências originais e de alto nível técnico, mesmo com catálogos menores, mostrando que qualidade não depende necessariamente de volume de lançamentos, mas sim de projetos bem executados.')
pdf.paragrafo('A presença de nomes como 2D Boy e Devolver Digital chama atenção por representarem o cenário independente, que ao longo dos anos ganhou prestígio ao priorizar criatividade e identidade artística. Já estúdios clássicos como Psygnosis e Square(atual Square Enix) aparecem como símbolos de tradição e consistência, responsáveis por títulos icônicos que ajudaram a moldar a história dos videogames.')
pdf.paragrafo('De forma geral, o gráfico revela que as maiores notas estão associadas a desenvolvedoras que priorizam inovação, polimento técnico e identidade criativa, sejam elas grandes empresas ou estúdios independentes. A constância na qualidade e o foco em experiências marcantes se mostram os principais fatores que diferenciam essas publishers das demais.')

# Pág 23
pdf.add_page()

pdf.image('graficos/4.1-Grafico_pub_notas.png', 10, 0, 200)


# Pág 24
pdf.add_page()

pdf.subtitulo_base('4.2 - Editoras com mais lançamentos ao longo dos anos')
pdf.paragrafo('O gráfico de barras apresenta as editoras com o maior número de lançamentos ao longo dos anos. Observa-se que a Electronic Arts(EA) domina amplamente em quantidade de títulos publicados, especialmente entre os anos 2000 e 2010, período em que atinge seu pico de atividade. Esse domínio se explica, em grande parte, pela sua estratégia de franquias anuais licenciadas, como FIFA, NBA Live e Madden NFL, que garantiam presença constante no mercado. Além disso, séries próprias como Battlefield e Need for Speed contribuíram para manter um ritmo elevado de lançamentos e reforçar sua posição de liderança.')
pdf.paragrafo("Em segundo lugar, destaca-se a Activision, que a partir de 2002 passa a se consolidar como a principal concorrente da EA, especialmente no gênero FPS, com a ascensão da franquia Call of Duty. Assim como sua rival, a Activision adotou o modelo de lançamentos anuais, impulsionando seus números. Outras propriedades importantes, como Spider-Man, X-Men, Tony Hawk's Pro Skater e Guitar Hero, também ajudaram a elevar sua produtividade e presença no mercado.")
pdf.paragrafo("Nota-se ainda a Ubisoft, que, embora tenha iniciado com menor volume, cresce de forma significativa ao longo dos anos 2000, impulsionada por franquias de sucesso como Assassin's Creed, Far Cry e Tom Clancy's. Já THQ e Sony Computer Entertainment mantêm presença relevante, mas com picos mais pontuais e um volume de lançamentos inferior em relação às líderes do gráfico.")
pdf.image('graficos/4.2-Grafico_edit_mais_lanc.png', 10, 170, 200)

# Pág 25
pdf.add_page()

pdf.subtitulo_base('4.3 - Desenvolvedoras com as melhores notas')
pdf.paragrafo('O gráfico de barras apresenta as desenvolvedoras de jogos com as maiores médias de avaliação da crítica especializada. Esse dado evidencia estúdios que, independentemente da quantidade de lançamentos, atingiram padrões altíssimos de qualidade e inovação em seus projetos.')
pdf.paragrafo('Em primeiro lugar, destaca-se a Irrational Games, em colaboração com a 2K Marin, que obteve o maior índice de avaliação entre todas as desenvolvedoras listadas. Isso se deve, principalmente, ao impacto da franquia BioShock, especialmente os títulos BioShock(2007) e BioShock Infinite(2013) aclamados por sua narrativa densa, ambientação única e profundidade temática.')
pdf.paragrafo('Na sequência, aparece uma entrada peculiar: Kojima Productions, Moby Dick Studio. Essa combinação de nomes reflete uma fusão de entidades vinculadas ao criador Hideo Kojima. A Moby Dick Studio, na verdade, foi uma identidade fictícia criada como parte de uma campanha de marketing viral para o anúncio de Metal Gear Solid V: The Phantom Pain, lançado posteriormente pela Konami. Já a Kojima Productions, como estúdio independente, só foi formalmente estabelecida após a saída de Kojima da Konami, tendo como seu primeiro projeto o título Death Stranding(2019), que obteve grande aclamação crítica pela proposta autoral, narrativa experimental e design inovador. Portanto, a alta nota atribuída a essa entrada é consequência direta da soma entre o sucesso de MGSV (sob a Konami) e Death Stranding (já sob Kojima Productions).')
pdf.paragrafo('A terceira colocação fica com Digital Extremes e 2K Marin, creditadas por sua colaboração no desenvolvimento de BioShock 2. Apesar de menos aclamado do que os demais jogos da franquia, o título ainda manteve um alto nível técnico e narrativo, sustentando a média elevada do estúdio.')
pdf.paragrafo('Outros destaques notáveis incluem Bungie Software, criadora de Halo: Combat Evolved, jogo que redefiniu o gênero FPS nos consoles, ThatGameCompany, responsável por experiências autorais como Journey, que surpreendeu a indústria ao receber avaliações altíssimas mesmo sendo um jogo curto e minimalista e Valve Software, famosa por títulos como Half-Life 2, Portal e Left 4 Dead, todos sinônimos de excelência técnica e criatividade em design.')

# Pág 26
pdf.add_page()

pdf.paragrafo('Por fim, estúdios como Rockstar North e suas encarnações anteriores (DMA Design), responsáveis pela franquia Grand Theft Auto, também figuram entre os mais bem avaliados, consolidando o peso de produções de mundo aberto com narrativa expansiva e alto valor de produção.')
pdf.image('graficos/4.3-Grafico_devs_maior_nt.png', 10, 50, 200)

# Pág 27
pdf.add_page()

pdf.subtitulo_base('4.4 - Correlação entre vendas e nota da crítica')
pdf.paragrafo('O gráfico de dispersão ilustra a relação entre as notas da crítica recebidas por jogos e suas respectivas vendas globais em milhões de unidades. A análise visual revela que, apesar de uma leve tendência positiva, a correlação entre qualidade crítica e sucesso comercial é fraca.')
pdf.paragrafo('Observa-se que a maioria dos jogos bem avaliados (acima de 80 pontos) não ultrapassa a marca de 10 milhões de unidades vendidas. Por outro lado, alguns jogos com notas medianas ou até baixas conseguiram vendas expressivas, o que sugere que fatores além da avaliação crítica influenciam fortemente o desempenho comercial.')
pdf.paragrafo('Casos extremos podem ser notados, como jogos que venderam mais de 60 milhões de unidades mesmo sem estarem entre os mais bem avaliados, indicando a presença de fatores como:\n * Marketing massivo\n * Reconhecimento de marca/franquia\n * Apelo popular (fãs, multiplayer, streamers, etc.)\n * Lançamentos multiplataforma\n * Jogos casuais ou licenciados com grande público (ex: jogos infantis, esportes)')
pdf.paragrafo('Já títulos altamente elogiados, como produções autorais ou de nicho, podem alcançar destaque crítico sem necessariamente refletir isso em vendas, principalmente se forem lançamentos independentes ou exclusivos de plataformas com base instalada menor.')
pdf.image('graficos/4.4-Grafico_vendas_crit.png', 10, 180, 200, 110)

# Pág 28
pdf.add_page()

pdf.titulo_base('3. Conclusão')
pdf.paragrafo('A análise do mercado de games entre 1980 e 2020 revelou um setor em constante evolução, fortemente influenciado por avanços tecnológicos, transformações nos hábitos de consumo e pela diversificação das plataformas. Observou-se que gêneros como Ação, Esportes e Tiro (Shooter) dominaram as vendas globais, especialmente nas regiões da América do Norte e Europa, evidenciando a preferência do público por experiências dinâmicas e competitivas.')
pdf.paragrafo('As desenvolvedoras e publishers mais bem-sucedidas demonstraram consistência na entrega de títulos de alto desempenho comercial, reforçando a importância de estratégias sólidas de marketing, inovação e fidelização de marca. Além disso, a análise indicou correlações relevantes entre data de lançamento, gênero e sucesso de vendas, mostrando que determinados estilos de jogo tendem a atingir picos de popularidade em períodos específicos.')
pdf.paragrafo('Por fim, este estudo destaca como a compreensão dos padrões e tendências do mercado pode oferecer insights estratégicos tanto para empresas do setor quanto para investidores e desenvolvedores independentes. Em um cenário cada vez mais competitivo, a capacidade de interpretar dados e antecipar movimentos do público torna-se um diferencial essencial para a sustentabilidade e o crescimento na indústria dos games.')

pdf.output('relatorio/relatorio.pdf')