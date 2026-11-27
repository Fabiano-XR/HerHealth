"""
Dados fictícios do site HerHealth.

Por enquanto não usamos banco de dados: as informações ficam em listas
Python, mas com os mesmos nomes de entidades e campos do MER
(USUARIA, CATEGORIA, POSTAGEM, COMENTARIO).

Observações:
- "curtidas" é só a quantidade mostrada no site. Com banco de dados,
  esse número viria da contagem de linhas da tabela CURTIDA.
- CONVERSA e MENSAGEM não ficam aqui: a conversa do chatbot é guardada
  na sessão do navegador (o chatbot não exige login).
Todo o conteúdo abaixo é fictício e serve só para demonstração.
"""

USUARIAS = [
    {"id_usuaria": 1, "nome": "Equipe HerHealth", "tipo": "moderadora"},
    {"id_usuaria": 2, "nome": "Marina S.", "tipo": "usuaria"},
    {"id_usuaria": 3, "nome": "Camila R.", "tipo": "usuaria"},
    {"id_usuaria": 4, "nome": "Juliana P.", "tipo": "usuaria"},
    {"id_usuaria": 5, "nome": "Bea M.", "tipo": "usuaria"},
    {"id_usuaria": 6, "nome": "Luana T.", "tipo": "usuaria"},
]

CATEGORIAS = [
    {"id_categoria": 1, "nome": "Ciclo menstrual", "slug": "ciclo-menstrual"},
    {"id_categoria": 2, "nome": "Infecções", "slug": "infeccoes"},
    {"id_categoria": 3, "nome": "Hormônios", "slug": "hormonios"},
    {"id_categoria": 4, "nome": "Menopausa", "slug": "menopausa"},
    {"id_categoria": 5, "nome": "Consultas", "slug": "consultas"},
]

POSTAGENS = [
    {
        "id_postagem": 1,
        "titulo": "Cólica muito forte não é normal: vamos falar de endometriose",
        "resumo": "Sentir dor a ponto de faltar na aula ou no trabalho é um sinal para procurar ajuda.",
        "conteudo": (
            # parágrafos separados por linha em branco (no banco, um campo TEXT)
            "Muita gente cresce ouvindo que sentir cólica forte faz parte de ser mulher. Uma cólica leve pode ser comum, mas dor muito intensa, que atrapalha a rotina, merece atenção.\n\n"
            "A endometriose acontece quando um tecido parecido com o que reveste o útero cresce fora dele. Isso pode causar cólicas fortes, dor durante a relação sexual e, em alguns casos, dificuldade para engravidar.\n\n"
            "Como os sintomas costumam ser vistos como \"normais\", o diagnóstico pode demorar. Se você se identificou, anote quando a dor aparece e quanto ela dura, e leve essas informações para uma consulta com ginecologista."
        ),
        "fonte": "Ministério da Saúde – Biblioteca Virtual em Saúde",
        "data_publicacao": "18/11/2026",
        "id_usuaria": 1,
        "id_categoria": 1,
        "curtidas": 48,
    },
    {
        "id_postagem": 2,
        "titulo": "SOP: o que é a síndrome dos ovários policísticos?",
        "resumo": "Ciclo irregular, acne e excesso de pelos podem ter a mesma origem.",
        "conteudo": (
            # parágrafos separados por linha em branco (no banco, um campo TEXT)
            "A síndrome dos ovários policísticos (SOP) é uma alteração hormonal bastante comum em pessoas com útero em idade reprodutiva.\n\n"
            "Os sinais mais conhecidos são menstruação irregular ou ausente, acne, aumento de pelos no rosto e no corpo e, às vezes, dificuldade para engravidar. Apesar do nome, nem toda pessoa com SOP tem cistos nos ovários.\n\n"
            "Não existe um tratamento igual para todo mundo: ele depende dos sintomas e dos objetivos de cada pessoa. Por isso, o acompanhamento com ginecologista é o caminho."
        ),
        "fonte": "Ministério da Saúde – Biblioteca Virtual em Saúde",
        "data_publicacao": "12/11/2026",
        "id_usuaria": 3,
        "id_categoria": 3,
        "curtidas": 35,
    },
    {
        "id_postagem": 3,
        "titulo": "Candidíase: mitos e verdades",
        "resumo": "Coceira e corrimento branco? Antes de se automedicar, leia isto.",
        "conteudo": (
            # parágrafos separados por linha em branco (no banco, um campo TEXT)
            "A candidíase é uma infecção causada por um fungo chamado Candida, que já vive naturalmente no nosso corpo. Ela aparece quando esse fungo cresce mais do que deveria.\n\n"
            "Os sintomas mais comuns são coceira, ardência e um corrimento branco, parecido com leite talhado.\n\n"
            "Mito: \"candidíase é sempre transmitida pelo sexo\". Ela pode surgir por outros motivos, como uso de antibióticos e mudanças hormonais. Verdade: sintomas parecidos podem ter outras causas, por isso é importante passar em consulta em vez de usar remédio por conta própria."
        ),
        "fonte": "Ministério da Saúde – Biblioteca Virtual em Saúde",
        "data_publicacao": "05/11/2026",
        "id_usuaria": 1,
        "id_categoria": 2,
        "curtidas": 27,
    },
    {
        "id_postagem": 4,
        "titulo": "Menopausa: o que muda no corpo?",
        "resumo": "Calorões, sono e humor: entenda essa fase com mais tranquilidade.",
        "conteudo": (
            # parágrafos separados por linha em branco (no banco, um campo TEXT)
            "A menopausa é a última menstruação da vida. Ela só é confirmada depois de 12 meses seguidos sem menstruar e costuma acontecer entre os 45 e os 55 anos.\n\n"
            "Nos anos ao redor dela (o climatério), é comum sentir ondas de calor, alterações no sono e no humor e ressecamento vaginal.\n\n"
            "Essas mudanças são naturais, mas não precisam ser enfrentadas em silêncio. Existem formas de aliviar os sintomas, e o ginecologista pode ajudar a encontrar a melhor para cada caso."
        ),
        "fonte": "Ministério da Saúde – Biblioteca Virtual em Saúde",
        "data_publicacao": "29/10/2026",
        "id_usuaria": 4,
        "id_categoria": 4,
        "curtidas": 19,
    },
    {
        "id_postagem": 5,
        "titulo": "Primeira consulta com ginecologista: como funciona?",
        "resumo": "Um guia sem mistério para quem está com vergonha ou receio de ir.",
        "conteudo": (
            # parágrafos separados por linha em branco (no banco, um campo TEXT)
            "Não existe uma idade exata para a primeira consulta. Ela é indicada quando surgem dúvidas sobre menstruação, sexualidade, métodos contraceptivos ou algum incômodo.\n\n"
            "Na primeira conversa, o médico faz perguntas sobre seu ciclo, sua saúde e seus hábitos. Nem sempre é preciso fazer exame físico logo na primeira vez, e você pode tirar todas as dúvidas antes.\n\n"
            "Dica: leve anotadas a data da última menstruação e as perguntas que quer fazer. Isso ajuda a aproveitar melhor a consulta."
        ),
        "fonte": "Ministério da Saúde – Biblioteca Virtual em Saúde",
        "data_publicacao": "20/10/2026",
        "id_usuaria": 2,
        "id_categoria": 5,
        "curtidas": 52,
    },
]

# id_comentario_pai = None quando é um comentário "normal";
# quando tem número, é uma resposta a outro comentário (autorrelacionamento do MER).
COMENTARIOS = [
    {"id_comentario": 1, "id_postagem": 1, "id_usuaria": 2, "id_comentario_pai": None, "data": "18/11/2026",
     "texto": "Passei anos achando que minha dor era frescura. Esse post me deu coragem de marcar consulta."},
    {"id_comentario": 2, "id_postagem": 1, "id_usuaria": 5, "id_comentario_pai": 1, "data": "19/11/2026",
     "texto": "Marina, fiz o mesmo ano passado e foi a melhor decisão! Boa sorte na consulta."},
    {"id_comentario": 3, "id_postagem": 1, "id_usuaria": 6, "id_comentario_pai": None, "data": "20/11/2026",
     "texto": "Gostei da dica de anotar quando a dor aparece. Vou começar hoje."},
    {"id_comentario": 4, "id_postagem": 2, "id_usuaria": 4, "id_comentario_pai": None, "data": "13/11/2026",
     "texto": "Não sabia que dava para ter SOP sem cisto. Achei muito bem explicado."},
    {"id_comentario": 5, "id_postagem": 2, "id_usuaria": 2, "id_comentario_pai": 4, "data": "14/11/2026",
     "texto": "Também não sabia! Meu ciclo é bem irregular, vou conversar com minha médica."},
    {"id_comentario": 6, "id_postagem": 3, "id_usuaria": 3, "id_comentario_pai": None, "data": "06/11/2026",
     "texto": "O mito do sexo eu sempre ouvi. Bom ver isso esclarecido."},
    {"id_comentario": 7, "id_postagem": 3, "id_usuaria": 6, "id_comentario_pai": None, "data": "07/11/2026",
     "texto": "Já usei pomada por conta própria e não resolveu. Da próxima vez vou direto ao médico."},
    {"id_comentario": 8, "id_postagem": 4, "id_usuaria": 5, "id_comentario_pai": None, "data": "30/10/2026",
     "texto": "Vou mandar para minha mãe, ela está passando por isso e fala pouco sobre o assunto."},
    {"id_comentario": 9, "id_postagem": 5, "id_usuaria": 4, "id_comentario_pai": None, "data": "21/10/2026",
     "texto": "Queria ter lido isso antes da minha primeira consulta, eu estava muito nervosa."},
    {"id_comentario": 10, "id_postagem": 5, "id_usuaria": 3, "id_comentario_pai": 9, "data": "22/10/2026",
     "texto": "Juliana, acho que todo mundo fica! Ler sobre ajuda bastante."},
]
