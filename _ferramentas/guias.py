"""
Conteúdo dos guias do site (pasta guias/). Cada guia indica um produto e explica para quem
ele serve, o que é bom e o que considerar antes de comprar. Gerado por gerar_guias.py.

Regras da Amazon seguidas aqui: sem preço (preço só pode vir da API oficial), sem foto da
Amazon, links com a tag de associado, aviso de associado em todas as páginas.
"""

TAG_AMAZON = "egopromocoe0e-20"  # troque aqui quando a Amazon liberar a tag nova

GUIAS = [
    {
        "slug": "fone-soundcore-p30i",
        "tema": "Eletrônicos",
        "titulo": "Soundcore P30i: fone com cancelamento de ruído que não pesa no bolso",
        "resumo": "Para quem quer silenciar ônibus, academia e escritório sem pagar preço de fone premium.",
        "asin": "B0CRTYZG5C",
        "produto": "Fone Soundcore P30i (Anker)",
        "corpo": """
<p>Cancelamento de ruído ativo já foi coisa de fone caro. O Soundcore P30i, da Anker, é um dos modelos que levaram esse recurso para uma faixa de preço bem mais acessível, e por isso aparece tanto nos nossos grupos.</p>
<h2>Para quem é</h2>
<p>Para quem pega transporte público, trabalha em ambiente barulhento ou quer um fone para o dia inteiro. Quem busca áudio de estúdio ou usa fone com fio para produzir música deve olhar outras opções.</p>
<h2>Pontos fortes</h2>
<ul>
<li><b>Cancelamento de ruído adaptativo:</b> a fabricante anuncia redução de até 42 dB, que ajusta a intensidade conforme o barulho em volta.</li>
<li><b>Bateria longa:</b> somando o estojo, são cerca de 45 horas de música.</li>
<li><b>Grave encorpado:</b> drivers de 10 mm com a tecnologia BassUp, que agrada quem ouve funk, rap e eletrônica.</li>
<li><b>Bluetooth 5.4 e resistência IP54:</b> aguenta suor e respingos, então dá para usar na academia.</li>
</ul>
<h2>O que considerar</h2>
<p>O cancelamento é muito bom para a faixa de preço, mas não espere o silêncio total dos modelos topo de linha. O som vem com grave reforçado de fábrica; se você prefere um som mais neutro, vale ajustar o equalizador no aplicativo Soundcore.</p>
<h2>Nossa dica</h2>
<p>Teste as pontas de borracha de tamanhos diferentes que vêm na caixa. Uma ponta bem encaixada melhora o cancelamento de ruído e o grave mais do que qualquer ajuste no aplicativo.</p>
""",
    },
    {
        "slug": "lego-horizon-adventures",
        "tema": "Jogos",
        "titulo": "LEGO Horizon Adventures: um jogo para jogar junto, no mesmo sofá",
        "resumo": "Aventura cooperativa para dois jogadores, boa para jogar com filho, irmão ou parceiro.",
        "asin": "B0DJ3GHVVD",
        "produto": "LEGO Horizon Adventures – Edição Standard",
        "corpo": """
<p>Está cada vez mais raro encontrar jogo grande com cooperativo local, aquele em que duas pessoas jogam na mesma TV. LEGO Horizon Adventures é uma das boas exceções.</p>
<h2>Para quem é</h2>
<p>Para famílias, casais e amigos que querem jogar juntos sem precisar de dois consoles. Também funciona sozinho, para quem gosta do universo de Horizon e quer algo mais leve e bem-humorado que os jogos principais da série.</p>
<h2>Pontos fortes</h2>
<ul>
<li><b>Cooperativo para 2 jogadores</b>, no mesmo sofá ou online.</li>
<li><b>Feito por quem entende de Horizon:</b> desenvolvido pela Guerrilla, o estúdio da série, junto com a Studio Gobo e o time da LEGO.</li>
<li><b>Personalização:</b> dá para decorar a vila e trocar o visual dos personagens, o que segura a criançada por horas.</li>
<li><b>Acessível para todas as idades</b>, com desafios extras para quem quer mais dificuldade.</li>
</ul>
<h2>O que considerar</h2>
<p>O cooperativo online no PS5 exige assinatura do PlayStation Plus; o cooperativo local, no mesmo console, não. Quem já jogou Horizon Zero Dawn e Forbidden West não deve esperar a mesma profundidade: aqui o foco é diversão leve.</p>
<h2>Nossa dica</h2>
<p>Se a ideia é jogar em dupla, confira se você tem um segundo controle. Veja também nosso guia do <a href="controle-dualsense.html">controle DualSense</a>.</p>
""",
    },
    {
        "slug": "controle-dualsense",
        "tema": "Jogos",
        "titulo": "Controle DualSense: vale comprar um segundo controle para o PS5?",
        "resumo": "O que o DualSense tem de diferente e quando faz sentido ter dois em casa.",
        "asin": "B0GL96NJL5",
        "produto": "Controle sem fio DualSense para PlayStation 5",
        "corpo": """
<p>O PS5 vem com um controle só. Para muita gente isso basta, até o dia em que aparece um jogo cooperativo, uma visita ou a bateria acaba no meio da partida.</p>
<h2>Para quem é</h2>
<p>Para quem joga em dupla no mesmo console, quem quer sempre ter um controle carregado de reserva, ou quem precisa substituir um controle com analógico gasto (o famoso "drift").</p>
<h2>O que o DualSense tem de especial</h2>
<ul>
<li><b>Resposta tátil:</b> a vibração é bem mais detalhada que a do controle do PS4. Dá para sentir textura de terreno, chuva e impacto.</li>
<li><b>Gatilhos adaptáveis:</b> L2 e R2 mudam a resistência conforme o jogo, como puxar a corda de um arco.</li>
<li><b>Microfone embutido e entrada para fone</b>, práticos para jogar online sem headset.</li>
<li><b>Carregamento por USB-C</b>, o mesmo cabo de muitos celulares atuais.</li>
</ul>
<h2>O que considerar</h2>
<p>Compre o modelo oficial: controles paralelos costumam não ter os gatilhos adaptáveis e a resposta tátil, que são justamente o diferencial. A bateria dura menos que a do controle do PS4, então ter um segundo controle para revezar ajuda.</p>
<h2>Nossa dica</h2>
<p>Um bom jogo para estrear o segundo controle é o <a href="lego-horizon-adventures.html">LEGO Horizon Adventures</a>, que tem cooperativo local.</p>
""",
    },
    {
        "slug": "protetor-solar-actine",
        "tema": "Cuidados pessoais",
        "titulo": "Protetor solar Actine: por que é tão indicado para pele oleosa",
        "resumo": "O que a linha Actine faz diferente e como usar o protetor com cor universal no dia a dia.",
        "asin": "B084GYBTWY",
        "produto": "Protetor solar Darrow Actine, cor universal",
        "corpo": """
<p>Quem tem pele oleosa conhece o problema: o protetor solar deixa o rosto brilhando, e a pessoa acaba não usando. A linha Actine, da Darrow, foi criada justamente para esse tipo de pele, e é uma das mais lembradas por dermatologistas para pele oleosa e com acne.</p>
<h2>Para quem é</h2>
<p>Para pele oleosa, mista ou com tendência a acne. Quem tem pele seca pode achar o toque seco demais e se dar melhor com protetores mais hidratantes.</p>
<h2>Pontos fortes</h2>
<ul>
<li><b>Controle de oleosidade:</b> toque seco e textura fluida, que absorve rápido.</li>
<li><b>Cor universal:</b> a versão com cor se adapta a vários tons de pele e disfarça pequenas imperfeições, dispensando a base em muitos dias.</li>
<li><b>Proteção UVA e UVB</b> para uso diário.</li>
</ul>
<h2>O que considerar</h2>
<p>A cor universal funciona bem na maioria dos tons, mas em peles muito claras ou muito escuras pode não ficar perfeita. Se possível, teste antes. Confira também o FPS da versão escolhida: a linha tem opções diferentes.</p>
<h2>Nossa dica</h2>
<p>Protetor solar só protege na quantidade certa. Para o rosto, a referência mais usada é a "regra dos dois dedos": uma linha de produto no comprimento do dedo indicador e outra no médio. E reaplique ao longo do dia, principalmente depois de suar ou lavar o rosto.</p>
""",
    },
    {
        "slug": "mixer-elgin-power-inox",
        "tema": "Casa e cozinha",
        "titulo": "Mixer 3 em 1 Elgin Power Inox: um aparelho que substitui três",
        "resumo": "Mixer, processador e batedor num só aparelho, bom para cozinha pequena.",
        "asin": "B0DCKBMVH9",
        "produto": "Mixer Power Inox 3 em 1 Elgin (Lunar)",
        "corpo": """
<p>Em cozinha pequena, cada aparelho precisa justificar o espaço que ocupa. Um mixer 3 em 1 resolve o trabalho de liquidificador pequeno, processador e batedeira de mão.</p>
<h2>Para quem é</h2>
<p>Para quem mora sozinho ou em casal, faz receitas do dia a dia (sopa, molho, vitamina, papinha) e não quer encher o armário de eletrodomésticos.</p>
<h2>O que vem no kit</h2>
<ul>
<li><b>Haste de mixer em aço inox:</b> bate direto na panela, ótimo para sopa e creme.</li>
<li><b>Processador de 400 ml:</b> pica cebola, alho, castanhas e ervas.</li>
<li><b>Fouet (batedor):</b> para claras, chantili e massas leves.</li>
<li><b>Copo de 700 ml</b> para vitaminas e shakes.</li>
</ul>
<p>O modelo Lunar tem 600 W e duas velocidades, potência suficiente para o uso doméstico comum.</p>
<h2>O que considerar</h2>
<p>Ele não substitui um liquidificador grande para quantidades maiores ou para triturar gelo com frequência. E confira a voltagem antes de comprar (127 V ou 220 V).</p>
<h2>Nossa dica</h2>
<p>Para sopas cremosas, desligue o fogo e bata com a haste direto na panela: menos louça e nada de transferir líquido quente para o copo do liquidificador.</p>
""",
    },
    {
        "slug": "vinho-las-perdices-pinot-grigio",
        "tema": "Mercado",
        "titulo": "Las Perdices Pinot Grigio: um branco argentino fácil de gostar",
        "resumo": "Vinho branco leve e refrescante, bom para o calor e para quem está começando.",
        "asin": "B085XH8BLR",
        "produto": "Vinho branco Las Perdices Pinot Grigio",
        "corpo": """
<p>Quando se fala em vinho argentino, quase todo mundo pensa em Malbec. Mas Mendoza também produz brancos muito agradáveis, e o Pinot Grigio da vinícola Las Perdices é um bom exemplo.</p>
<h2>Para quem é</h2>
<p>Para quem prefere vinhos leves, está começando no mundo do vinho ou quer algo para servir gelado num dia quente. Quem gosta de brancos encorpados e amadeirados talvez ache simples demais.</p>
<h2>Como costuma ser</h2>
<ul>
<li><b>Uva Pinot Grigio</b> (também chamada Pinot Gris), de Mendoza, Argentina.</li>
<li><b>Estilo leve e fresco</b>, com acidez agradável.</li>
<li>Os Pinot Gris argentinos costumam lembrar <b>frutas como pera, pêssego e maçã verde, e notas cítricas</b>.</li>
</ul>
<h2>Com o que combina</h2>
<p>Peixes, frutos do mar, saladas, risoto de limão, queijos frescos e comida japonesa. Também funciona bem como aperitivo.</p>
<h2>Nossa dica</h2>
<p>Sirva bem gelado, entre 8 °C e 10 °C. Se não tiver termômetro, uns 30 minutos no congelador antes de abrir resolvem.</p>
<p class="aviso">Venda proibida para menores de 18 anos. Se beber, não dirija. Aprecie com moderação.</p>
""",
    },
    {
        "slug": "smartwatch-o-que-olhar",
        "tema": "Eletrônicos",
        "titulo": "Smartwatch barato: o que olhar antes de comprar",
        "resumo": "Bateria, compatibilidade, tela e sensores: um checklist para não se arrepender.",
        "asin": "B0GRL26TQ6",
        "produto": "Smartwatch com assistente de voz, modos esportivos e notificações",
        "corpo": """
<p>Smartwatch de entrada virou um dos presentes mais comprados, e também um dos que mais decepcionam quando a escolha é feita só pela foto. Antes de comprar, vale conferir alguns pontos.</p>
<h2>Checklist rápido</h2>
<ul>
<li><b>Compatibilidade:</b> veja se o relógio funciona com o seu celular (Android, iPhone ou os dois) e qual aplicativo ele usa.</li>
<li><b>Bateria:</b> a duração anunciada costuma ser com uso leve. Com notificações e monitoramento ligados, conte com menos.</li>
<li><b>Notificações:</b> alguns só avisam que chegou mensagem; outros mostram o texto. Se isso importa para você, confira na descrição.</li>
<li><b>Sensores:</b> passos e frequência cardíaca são o básico. Oxigenação no sangue e sono são extras úteis, mas são estimativas, não exames médicos.</li>
<li><b>Resistência à água:</b> "à prova de respingos" é diferente de "dá para nadar".</li>
</ul>
<h2>Sobre o modelo indicado</h2>
<p>O modelo do link reúne o que a maioria procura num relógio de entrada: assistente de voz, vários modos esportivos e notificações do celular. É uma opção para quem quer acompanhar a atividade física e ver mensagens sem tirar o celular do bolso.</p>
<h2>O que considerar</h2>
<p>Relógios de entrada não substituem um relógio esportivo com GPS próprio para corrida séria, e as medições de saúde servem como acompanhamento, não como diagnóstico.</p>
<h2>Nossa dica</h2>
<p>Desligue as notificações de aplicativos que você não precisa ver no pulso. A bateria agradece, e você também.</p>
""",
    },
    {
        "slug": "step-exercicios-em-casa",
        "tema": "Fit",
        "titulo": "Step para treinar em casa: como aproveitar uma plataforma empilhável",
        "resumo": "Um acessório barato que rende treino de perna, cardio e alongamento em pouco espaço.",
        "asin": "B0H7W5RWJB",
        "produto": "Plataforma step empilhável antiderrapante para exercícios",
        "corpo": """
<p>Para treinar em casa não é preciso encher a sala de aparelhos. Um step, aquela plataforma de subir e descer, é um dos acessórios mais versáteis e ocupa pouco espaço.</p>
<h2>Para quem é</h2>
<p>Para quem quer começar a se exercitar em casa, fazer cardio sem sair de casa nos dias de chuva ou complementar o treino da academia.</p>
<h2>O que dá para fazer</h2>
<ul>
<li><b>Cardio:</b> subidas alternadas no ritmo de uma música já elevam bem a frequência cardíaca.</li>
<li><b>Pernas e glúteos:</b> agachamento búlgaro com o pé de trás apoiado, subida com elevação de joelho.</li>
<li><b>Braços e peito:</b> flexão com as mãos apoiadas no step (mais fácil) ou com os pés apoiados (mais difícil).</li>
<li><b>Abdômen:</b> abdominal com os pés apoiados e prancha com antebraços no step.</li>
</ul>
<h2>Por que empilhável e antiderrapante importa</h2>
<p>Poder empilhar significa ajustar a altura: comece baixo e suba conforme ganha condicionamento. A base antiderrapante evita que a plataforma escorregue no piso liso, que é o principal risco desse tipo de treino.</p>
<h2>Nossa dica</h2>
<p>Use tênis, apoie o pé inteiro na plataforma e não deixe o calcanhar para fora. Se tiver problema no joelho, converse com um profissional antes de começar.</p>
""",
    },
    {
        "slug": "fogareiro-portatil-camping-pesca",
        "tema": "Pescaria e camping",
        "titulo": "Fogareiro portátil para camping e pesca: o que saber antes de levar",
        "resumo": "Café quente na beira do rio e cuidados de segurança com fogareiro a gás.",
        "asin": "B0CJT3VMCD",
        "produto": "Fogão portátil para camping e pesca",
        "corpo": """
<p>Um café passado na hora, um miojo depois de horas de pesca ou o peixe fresco na chapa: o fogareiro portátil é daqueles itens que mudam o passeio.</p>
<h2>Para quem é</h2>
<p>Para pescadores, campistas e quem faz trilha ou viagem de carro e quer preparar refeições simples longe da cozinha.</p>
<h2>O que observar</h2>
<ul>
<li><b>Tipo de combustível:</b> a maioria usa cartucho de gás; confira qual cartucho o modelo aceita e se é fácil de achar na sua região.</li>
<li><b>Acendimento automático:</b> dispensa isqueiro e facilita muito com vento.</li>
<li><b>Estojo de transporte:</b> protege as peças e evita que o fogareiro amasse na mochila ou no barco.</li>
<li><b>Estabilidade:</b> base larga e apoios firmes para a panela fazem diferença em terreno irregular.</li>
</ul>
<h2>Segurança em primeiro lugar</h2>
<p>Nunca use fogareiro dentro de barraca, carro ou ambiente fechado: o risco de intoxicação por monóxido de carbono é real. Monte longe de folhas secas, não deixe o cartucho exposto ao sol forte e guarde-o desconectado.</p>
<h2>Nossa dica</h2>
<p>Leve um protetor de vento (corta-vento). Ele economiza gás e faz a água ferver bem mais rápido em beira de rio ou represa.</p>
""",
    },
    {
        "slug": "nexgard-antipulgas-caes",
        "tema": "Pets",
        "titulo": "NexGard: como funciona o antipulgas em tablete para cães",
        "resumo": "Proteção mensal contra pulgas e carrapatos em forma de petisco. Veja como escolher a dose.",
        "asin": "B07M6KHQKT",
        "produto": "NexGard antipulgas e carrapatos para cães",
        "corpo": """
<p>Coleira que sai, pipeta que escorre, banho que lava o remédio: quem tem cachorro conhece a luta contra pulgas e carrapatos. O NexGard é um dos antipulgas orais mais conhecidos, em forma de tablete mastigável.</p>
<h2>Como funciona</h2>
<ul>
<li><b>Princípio ativo afoxolaner</b>, que age contra pulgas e carrapatos depois que o cão ingere o tablete.</li>
<li><b>Proteção por cerca de 30 dias</b>, com uma dose por mês.</li>
<li><b>Tablete mastigável sabor carne</b>: a maioria dos cães come como petisco.</li>
<li><b>Banho não atrapalha</b>, porque o remédio age por dentro e não fica no pelo.</li>
</ul>
<h2>Como escolher</h2>
<p>A dose depende do peso do cão, e cada caixa é para uma faixa de peso (por exemplo, 10,1 a 25 kg). Pese o cachorro antes de comprar e escolha a faixa certa. Não divida tabletes para cães de pesos diferentes.</p>
<h2>O que considerar</h2>
<p>O NexGard não é repelente: a pulga ou o carrapato precisa picar para ser eliminado. Não é indicado para filhotes muito novos, e cães com histórico de convulsão precisam de avaliação. Na dúvida, fale com o veterinário, principalmente na primeira vez.</p>
<h2>Nossa dica</h2>
<p>Marque no calendário do celular a data da próxima dose. A proteção funciona bem quando é contínua; atrasar algumas semanas já abre espaço para nova infestação.</p>
<p class="aviso">Medicamento de uso veterinário. Consulte o médico-veterinário antes de usar.</p>
""",
    },
    {
        "slug": "whey-growth-basic",
        "tema": "Fit",
        "titulo": "Basic Whey da Growth: para quem é e como comparar com o whey concentrado",
        "resumo": "Um blend de proteínas barato. Entenda o que você leva e quando vale mais a pena o concentrado.",
        "asin": "B0HDFLQY34",
        "produto": "Basic Whey Growth Supplements, sabor baunilha",
        "corpo": """
<p>A Growth Supplements é uma das marcas de suplemento mais vendidas no Brasil, e o Basic Whey é a linha de entrada dela. Antes de comprar, vale entender a diferença entre ele e um whey concentrado, porque os dois não entregam a mesma coisa.</p>
<h2>O que é o Basic Whey</h2>
<p>É um <b>blend de proteínas</b>: mistura whey protein concentrado e isolado com outras fontes, como albumina, caseína e proteína isolada de soja. Isso deixa o produto mais barato por quilo.</p>
<h2>A conta que importa: proteína por dose</h2>
<p>O ponto principal é a concentração. Tabelas nutricionais publicadas do Basic indicam algo em torno de <b>10 g de proteína a cada 30 g de pó</b>, com uma parte boa de carboidratos. Um whey concentrado típico entrega mais que o dobro disso na mesma porção. Por isso, compare sempre o <b>preço por grama de proteína</b>, e não o preço do pacote.</p>
<p>Como fazer a conta: divida o preço pela quantidade total de proteína do pacote (proteína por dose × número de doses). O rótulo traz os dois números.</p>
<h2>Para quem é</h2>
<p>Para quem quer complementar a alimentação com orçamento apertado, gosta de usar o pó em receitas (vitamina, panqueca, mingau) ou não se importa com algumas calorias extras de carboidrato. Para quem está em dieta com controle rígido de calorias, o concentrado ou o isolado costumam fazer mais sentido.</p>
<h2>O que considerar</h2>
<p>Contém lactose e proteína do leite; quem tem intolerância deve olhar com cuidado. Confira sempre a tabela nutricional do lote que você está comprando, porque as fórmulas podem mudar.</p>
<h2>Nossa dica</h2>
<p>O sabor baunilha é o mais versátil: combina com frutas, café e aveia. Bater com banana e leite gelado resolve um café da manhã reforçado em dois minutos.</p>
<p class="aviso">Suplemento alimentar. Consulte um nutricionista ou médico para saber a quantidade adequada para você.</p>
""",
    },
    {
        "slug": "kit-pesca-completo-iniciante",
        "tema": "Pescaria e camping",
        "titulo": "Kit de pesca completo para iniciante: o que precisa ter e como começar",
        "resumo": "Vara, molinete e acessórios num estojo só. O que conferir para não comprar errado.",
        "asin": "B0FLZ9WN3F",
        "produto": "Kit de pesca completo com vara, molinete, estojo e acessórios",
        "corpo": """
<p>Quem está começando na pesca costuma travar na mesma dúvida: que vara, que molinete, que linha, que anzol? Um kit completo resolve isso de uma vez e é uma forma barata de descobrir se o hobby vai pegar.</p>
<h2>Para quem é</h2>
<p>Para iniciantes, para quem quer levar os filhos para pescar em pesqueiro ou represa, ou para ter um equipamento reserva no carro. Pescadores experientes, que já sabem qual peixe querem e em que tipo de água, vão preferir montar o equipamento peça por peça.</p>
<h2>O que conferir num kit</h2>
<ul>
<li><b>Vara e molinete compatíveis:</b> no kit isso já vem resolvido, uma das grandes vantagens.</li>
<li><b>Linha já enrolada ou não:</b> se vier separada, enrole com a linha bem esticada, para não embolar no primeiro arremesso.</li>
<li><b>Acessórios:</b> anzóis de tamanhos variados, chumbadas, boias e giradores cobrem a maior parte das pescarias de água doce.</li>
<li><b>Estojo:</b> protege a vara (que é a peça mais frágil) e mantém tudo organizado no transporte.</li>
</ul>
<h2>O que considerar</h2>
<p>Kits completos são pensados para peixes pequenos e médios, como tilápia, lambari e pacu de pesqueiro. Para peixes grandes ou pesca no mar, o ideal é um equipamento mais robusto.</p>
<h2>Nossa dica</h2>
<p>Antes da primeira pescaria, treine arremessos no quintal ou num campo aberto, só com a chumbada, sem anzol. Dez minutos de treino evitam muita linha embolada na beira d'água. E confira as regras de pesca da sua região: alguns lugares exigem licença e têm período de defeso.</p>
""",
    },
    {
        "slug": "top-feminino-preto-basico",
        "tema": "Roupas",
        "titulo": "Top feminino preto: a peça curinga para treino e dia a dia",
        "resumo": "Como escolher o top certo pelo tipo de atividade, tamanho e tecido.",
        "asin": "B0DZ34WXST",
        "produto": "The Perfect Top feminino, preto",
        "corpo": """
<p>O top preto básico é das peças mais versáteis do guarda-roupa: vai da academia ao look casual com uma camisa aberta por cima. Mas nem todo top serve para tudo.</p>
<h2>Escolha pelo tipo de atividade</h2>
<ul>
<li><b>Baixo impacto</b> (yoga, pilates, musculação leve, dia a dia): tops mais leves e confortáveis, como o modelo indicado, funcionam bem.</li>
<li><b>Alto impacto</b> (corrida, funcional, dança): procure tops de sustentação alta, com faixa inferior mais larga e alças firmes.</li>
</ul>
<h2>O que observar</h2>
<ul>
<li><b>Tecido:</b> poliamida com elastano seca rápido e não fica transparente quando estica.</li>
<li><b>Tamanho:</b> o top deve ficar firme sem apertar. Se marca a pele ou dificulta a respiração, está pequeno; se sobe durante o movimento, está grande.</li>
<li><b>Bojo:</b> removível é mais prático para lavar e ajustar.</li>
</ul>
<h2>Por que preto</h2>
<p>Combina com qualquer legging ou short, disfarça marcas de suor e não fica transparente. Se for ter um top só, que seja preto.</p>
<h2>Nossa dica</h2>
<p>Lave do avesso, em água fria e sem amaciante. O amaciante reduz a elasticidade do tecido e o top perde a sustentação mais rápido.</p>
""",
    },
    {
        "slug": "camiseta-termica-lupo",
        "tema": "Roupas",
        "titulo": "Camiseta térmica Lupo: como usar a segunda pele no frio e no treino",
        "resumo": "O que a camiseta térmica faz, quando ela ajuda e quando atrapalha.",
        "asin": "B0BC9RMXXN",
        "produto": "Camiseta térmica masculina Lupo (75040-002)",
        "corpo": """
<p>A camiseta térmica, também chamada de segunda pele, é aquela peça justa que fica por baixo da roupa. Ela parece simples, mas faz diferença em dia frio, em viagem para a serra e até no treino ao ar livre de manhã cedo.</p>
<h2>Como ela funciona</h2>
<p>A ideia é manter uma camada de ar aquecido junto ao corpo e afastar o suor da pele. Por isso ela é justa: folgada, perde boa parte da função. A Lupo, marca brasileira conhecida por meias e roupas esportivas, tem uma linha grande dessas peças.</p>
<h2>Para quem é</h2>
<ul>
<li>Quem mora em cidade fria ou viaja para lugares com inverno forte.</li>
<li>Quem corre, pedala ou trabalha ao ar livre cedo, quando o frio aperta.</li>
<li>Quem pesca ou acampa e passa a noite fora.</li>
<li>Quem quer usar por baixo da camisa social sem ficar com volume.</li>
</ul>
<h2>O que considerar</h2>
<p>Ela não foi feita para o calor: em dia quente, aumenta a sensação de abafamento. O tamanho também conta: na dúvida entre dois, prefira o que fica justo sem apertar.</p>
<h2>Nossa dica</h2>
<p>Use em camadas: térmica por baixo, uma blusa por cima e, se ventar, um corta-vento. Três camadas finas esquentam mais e são mais práticas que um casaco pesado, porque dá para tirar uma conforme a temperatura muda.</p>
""",
    },
]
