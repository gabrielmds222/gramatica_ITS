# Uso (na raiz do repo): python scripts/gerar_dominio.py
# Gera data/dominio.json: conceitos, pré-requisitos, diagnóstico (10) e questões de chat (2 por conceito, 3 dicas cada)
import json
from pathlib import Path
DATA=Path(__file__).resolve().parent.parent/"data"
conceitos = {
 1:("Flexão do verbo (número e pessoa)",0),2:("Sujeito e predicado",0),3:("Núcleo do sujeito",1),
 4:("Concordância básica",2),5:("Termos entre sujeito e verbo",3),6:("Sujeito posposto",3),
 7:("Sujeito composto",3),8:("Sujeito coletivo",3),9:("Partitivas e porcentagens",4),
 10:('Relativos "que" e "quem"',3),11:("Sujeito composto com pessoas diferentes",4),
 12:("Orações sem sujeito (haver/fazer)",3),13:("Locução verbal impessoal",4),
 14:("Voz passiva sintética",4),15:("Índice de indeterminação do sujeito",5)}
prereq=[(3,2),(4,1),(4,3),(5,4),(6,4),(7,4),(8,4),(10,4),(12,4),(9,8),(11,7),(13,12),(14,6),(15,12),(15,14)]

# Diagnóstico: múltipla escolha (conceito, enunciado, opções, índice da correta)
diag={
 1:("Complete: \"Nós ___ cedo ao trabalho.\"",["chego","chegamos","chegam","chega"],1),
 2:("Em \"Os alunos do 3º ano entregaram o trabalho\", qual é o sujeito?",["entregaram o trabalho","Os alunos do 3º ano","o trabalho","do 3º ano"],1),
 3:("Em \"Os livros da biblioteca estavam empoeirados\", qual é o núcleo do sujeito?",["biblioteca","empoeirados","livros","estavam"],2),
 4:("Complete: \"As crianças ___ no parque.\"",["brincou","brincaram","brincava","brincarei"],1),
 5:("Complete: \"O preço dos livros ___ ontem.\"",["aumentaram","aumentou","aumentamos","aumentarão"],1),
 6:("Complete: \"Ontem ___ os convidados.\"",["chegou","chegaram","chegava","chegara"],1),
 7:("Complete: \"Pedro e Maria ___ ao cinema.\"",["foi","fui","foram","fomos"],2),
 8:("Complete: \"A multidão ___ a rua.\"",["invadiram","invadiu","invadimos","invadi"],1),
 12:("Complete: \"___ muitas pessoas na fila.\"",["Haviam","Havia","Houveram","Existia"],1),
 14:("Complete: \"___ sapatos nesta oficina.\"",["Conserta-se","Consertam-se","Consertamos-se","Consertar-se"],1),
}
# Chat: (conceito, enunciado, gabarito, aceitas, critério_parcial, [dica1, dica2, dica3])
chat=[
 (1,"Complete: \"Eles ___ (ver) o resultado ontem.\"","viram",[],"escreveu uma forma de ver, mas no tempo ou na pessoa errados",["Identifique quem pratica a ação: é uma ou mais pessoas?","O sujeito \"Eles\" é 3ª pessoa do plural e a ação é do passado.","Pretérito perfeito de \"ver\", 3ª pessoa do plural: v_ _am."]),
 (1,"Complete: \"Nós ___ (fazer) o trabalho ontem.\"","fizemos",[],"usou \"fazer\" no tempo errado ou na pessoa errada",["Quem fez? Qual é a pessoa do verbo?","\"Nós\" pede 1ª pessoa do plural, no passado.","Pretérito perfeito de \"fazer\": fiz, fizeste, fez, ___, fizestes, fizeram."]),
 (2,"Em \"Os jogadores cansados saíram de campo\", qual é o predicado?","saíram de campo",["saíram de campo."],"disse apenas \"saíram\"",["O predicado é o que se declara sobre o sujeito.","Primeiro ache o sujeito (quem saiu?). O predicado é o resto.","O sujeito é \"Os jogadores cansados\". Tudo o que vem depois é o predicado."]),
 (2,"Em \"Chegaram atrasados os convidados\", qual é o sujeito?","os convidados",["Os convidados"],"disse \"convidados\" sem o artigo, ou \"atrasados os convidados\"",["Pergunte ao verbo: quem chegou?","O sujeito nem sempre vem antes do verbo.","Quem chegou atrasado? Os convidados."]),
 (3,"Em \"A professora de matemática das turmas B chegou\", qual é o núcleo do sujeito?","professora",["A professora"],"citou \"matemática\" ou \"turmas\"",["O núcleo é a palavra principal do sujeito, a que o verbo acompanha.","Quem chegou: a professora, a matemática ou as turmas?","O núcleo é \"professora\"; \"de matemática das turmas B\" apenas a especifica."]),
 (3,"Em \"As caixas de papelão chegaram\", qual é o núcleo do sujeito?","caixas",["As caixas"],"citou \"papelão\"",["Procure a palavra que o verbo \"chegaram\" acompanha.","O que chegou: caixas ou papelão?","Núcleo: caixas. \"de papelão\" apenas diz de que material são."]),
 (4,"Corrija: \"As meninas chegou cedo.\"","As meninas chegaram cedo.",[],"mudou o verbo mas errou outra parte da frase",["O verbo deve concordar com o sujeito em número.","O sujeito é \"As meninas\": singular ou plural?","Sujeito plural pede verbo plural: chegaram."]),
 (4,"Corrija: \"O aluno estudaram bastante.\"","O aluno estudou bastante.",[],"corrigiu o verbo mas alterou o sujeito sem necessidade (aceitável se ficou coerente)",["Compare o número do sujeito com o do verbo.","\"O aluno\" está no singular.","Verbo no singular: estudou."]),
 (5,"Corrija: \"O preço das passagens aumentaram.\"","O preço das passagens aumentou.",[],"identificou o erro mas não corrigiu o verbo",["Quem aumentou: o preço ou as passagens?","O verbo concorda com o núcleo do sujeito, não com o termo mais próximo.","Núcleo \"preço\" (singular): aumentou."]),
 (5,"Corrija: \"A qualidade dos produtos, apesar dos preços baixos, pioraram.\"","A qualidade dos produtos, apesar dos preços baixos, piorou.",[],"corrigiu o verbo para outra forma incorreta",["Ignore o que está entre vírgulas e ache o núcleo.","O núcleo é \"qualidade\".","Singular: piorou."]),
 (6,"Corrija: \"Chegou ontem os documentos.\"","Chegaram ontem os documentos.",[],"percebeu o erro mas manteve o verbo no singular",["Mesmo antes do sujeito, o verbo concorda com ele.","Quem chegou? Os documentos.","Sujeito plural: chegaram."]),
 (6,"Corrija: \"Faltou aos alunos as apostilas.\"","Faltaram aos alunos as apostilas.",[],"alterou a frase, mas manteve o verbo no singular",["Procure o sujeito: o que faltou?","O sujeito é \"as apostilas\", que vem depois do verbo.","Plural: faltaram."]),
 (7,"Corrija: \"O diretor e a coordenadora chegou.\"","O diretor e a coordenadora chegaram.",[],"percebeu o erro mas manteve o verbo no singular",["Quantas pessoas formam o sujeito?","Dois núcleos ligados por \"e\".","Sujeito composto pede plural: chegaram."]),
 (7,"Corrija: \"A fome e a sede o dominava.\"","A fome e a sede o dominavam.",["A fome e a sede dominavam-no."],"alterou outra parte da frase sem corrigir o verbo",["Quantos núcleos há no sujeito?","\"A fome\" e \"a sede\" formam um sujeito composto.","Plural: dominavam."]),
 (8,"Corrija: \"A turma resolveram o exercício.\"","A turma resolveu o exercício.",[],"manteve o verbo no plural",["Olhe a forma da palavra \"turma\": singular ou plural?","Coletivo no singular concorda com o verbo no singular.","Singular: resolveu."]),
 (8,"Corrija: \"O bando de aves voaram.\"","O bando de aves voou.",[],"corrigiu o verbo para outra forma incorreta",["Qual é o núcleo do sujeito: bando ou aves?","O núcleo é \"bando\" (coletivo, singular).","Singular: voou."]),
 (9,"Corrija: \"Dez por cento dos candidatos desistiu.\"","Dez por cento dos candidatos desistiram.",[],"manteve o verbo no singular",["Quando a porcentagem vem seguida de substantivo, o verbo pode concordar com ele.","Qual é o substantivo plural que acompanha a porcentagem?","\"dos candidatos\" está no plural: desistiram."]),
 (9,"Complete: \"A maioria dos alunos ___ (chegar) atrasada.\"","chegou",["chegaram"],"escreveu o verbo em outro tempo",["Com a expressão partitiva, a norma admite duas concordâncias.","Concorde com \"maioria\" (singular) ou com \"alunos\" (plural).","Aceitas: chegou ou chegaram."]),
 (10,"Complete: \"Fui eu que ___ (resolver) o problema.\"","resolvi",[],"usou a 3ª pessoa (resolveu)",["O verbo concorda com o pronome que o \"que\" substitui.","O \"que\" retoma \"eu\".","1ª pessoa do singular: resolvi."]),
 (10,"Complete: \"São os professores que ___ (corrigir) as provas.\"","corrigem",[],"usou o singular (corrige)",["A que o \"que\" se refere?","O \"que\" retoma \"os professores\" (plural).","Plural: corrigem."]),
 (11,"Complete: \"Eu e você ___ (ir) ao show.\"","vamos",[],"usou 3ª pessoa (vão)",["Quando há 1ª pessoa no sujeito composto, ela prevalece.","\"Eu\" é 1ª pessoa; \"você\", 3ª.","1ª pessoa do plural: vamos."]),
 (11,"Complete: \"Ela e eu ___ (viajar) juntos.\"","viajamos",[],"usou 3ª pessoa (viajam)",["Identifique as pessoas do discurso no sujeito composto.","\"Ela\" é 3ª pessoa; \"eu\", 1ª.","A 1ª pessoa prevalece: viajamos."]),
 (12,"Corrija: \"Fazem dois anos que moro aqui.\"","Faz dois anos que moro aqui.",[],"percebeu o erro mas não corrigiu o verbo",["Esse \"fazer\" indica tempo decorrido.","Verbo sem sujeito fica na 3ª pessoa do singular.","Singular: faz."]),
 (12,"Corrija: \"Haviam muitos alunos na sala.\"","Havia muitos alunos na sala.",[],"corrigiu para outra forma incorreta",["\"Haver\" com sentido de existir não tem sujeito.","\"Muitos alunos\" é objeto, não sujeito.","Singular: havia."]),
 (13,"Corrija: \"Devem haver muitas soluções.\"","Deve haver muitas soluções.",[],"corrigiu só \"haver\", mantendo o auxiliar no plural",["Em locução com \"haver\" impessoal, o auxiliar também fica invariável.","\"Muitas soluções\" não é sujeito.","Auxiliar no singular: deve haver."]),
 (13,"Corrija: \"Vão fazer dois anos que não nos vemos.\"","Vai fazer dois anos que não nos vemos.",[],"corrigiu só um dos verbos",["O verbo \"fazer\" indica tempo e não tem sujeito.","O auxiliar acompanha o verbo impessoal.","Singular: vai fazer."]),
 (14,"Corrija: \"Vende-se casas nesta rua.\"","Vendem-se casas nesta rua.",[],"percebeu o erro mas manteve o singular",["Nessa construção, \"casas\" é o sujeito (passiva sintética).","O verbo concorda com \"casas\".","Plural: vendem-se."]),
 (14,"Corrija: \"Aluga-se apartamentos.\"","Alugam-se apartamentos.",[],"percebeu o erro mas manteve o singular",["Quem é alugado? Os apartamentos.","\"Apartamentos\" é o sujeito paciente.","Plural: alugam-se."]),
 (15,"Corrija: \"Precisam-se de funcionários.\"","Precisa-se de funcionários.",[],"corrigiu para outra forma incorreta",["\"de funcionários\" é preposicionado, logo não é sujeito.","Com verbo que pede preposição, o sujeito é indeterminado.","Singular com \"se\": precisa-se."]),
 (15,"Corrija: \"Tratam-se de questões importantes.\"","Trata-se de questões importantes.",[],"corrigiu para outra forma incorreta",["\"Tratar-se de\" pede preposição.","\"de questões importantes\" não é sujeito.","Singular: trata-se."]),
]

chat += [
 (1,"Complete: \"Eu ___ (ter) uma ideia agora.\"","tenho",[],"escreveu uma forma de ter, mas na pessoa ou no tempo errados",["Quem tem a ideia? Em que tempo está a frase?","\"Eu\" é 1ª pessoa do singular e \"agora\" indica presente.","Presente de \"ter\", 1ª pessoa do singular: t_nho."]),
 (1,"Complete: \"Elas ___ (pôr) os livros na mesa ontem.\"","puseram",[],"usou \"pôr\" no tempo ou na pessoa errados",["Identifique quem pôs e quando.","\"Elas\" é 3ª pessoa do plural; \"ontem\" pede pretérito perfeito.","Pretérito perfeito de \"pôr\", 3ª pessoa do plural: p_seram."]),
 (2,"Em \"O professor corrigiu as provas\", qual é o predicado?","corrigiu as provas",["corrigiu as provas."],"disse apenas \"corrigiu\"",["O predicado é o que se declara sobre o sujeito.","Ache primeiro o sujeito: quem corrigiu?","O sujeito é \"O professor\". O resto é o predicado."]),
 (2,"Em \"Nós estudamos juntos\", qual é o sujeito?","Nós",["nós"],"disse \"Nós estudamos\"",["Pergunte ao verbo: quem estudou?","O sujeito é quem pratica a ação.","Quem estudou juntos? \"Nós\"."]),
 (3,"Em \"Os resultados da pesquisa surpreenderam\", qual é o núcleo do sujeito?","resultados",["Os resultados"],"citou \"pesquisa\"",["O núcleo é a palavra com a qual o verbo concorda.","O que surpreendeu: os resultados ou a pesquisa?","Núcleo: resultados. \"da pesquisa\" especifica de que resultados se fala."]),
 (3,"Em \"A casa dos meus avós fica longe\", qual é o núcleo do sujeito?","casa",["A casa"],"citou \"avós\"",["Procure a palavra que o verbo \"fica\" acompanha.","O que fica longe: a casa ou os avós?","Núcleo: casa."]),
 (4,"Corrija: \"Os professores explicou a matéria.\"","Os professores explicaram a matéria.",[],"corrigiu o verbo mas alterou outra parte da frase",["Compare o número do sujeito com o do verbo.","\"Os professores\" está no plural.","Plural: explicaram."]),
 (4,"Corrija: \"A aluna entregaram o trabalho.\"","A aluna entregou o trabalho.",[],"corrigiu o verbo para outra forma incorreta",["O verbo deve concordar com o sujeito.","\"A aluna\" está no singular.","Singular: entregou."]),
 (5,"Corrija: \"A lista de convidados chegaram ontem.\"","A lista de convidados chegou ontem.",[],"identificou o erro mas não corrigiu o verbo",["Quem chegou: a lista ou os convidados?","O verbo concorda com o núcleo do sujeito.","Núcleo \"lista\" (singular): chegou."]),
 (5,"Corrija: \"O resultado das provas, divulgado hoje, surpreenderam.\"","O resultado das provas, divulgado hoje, surpreendeu.",[],"corrigiu o verbo para outra forma incorreta",["Ignore o trecho entre vírgulas e ache o núcleo.","O núcleo é \"resultado\".","Singular: surpreendeu."]),
 (6,"Corrija: \"Apareceu várias dúvidas durante a aula.\"","Apareceram várias dúvidas durante a aula.",[],"percebeu o erro mas manteve o singular",["Procure o sujeito: o que apareceu?","O sujeito (\"várias dúvidas\") vem depois do verbo.","Plural: apareceram."]),
 (6,"Corrija: \"Acabou ontem as aulas.\"","Acabaram ontem as aulas.",[],"percebeu o erro mas manteve o singular",["Quem acabou? Procure o sujeito.","O sujeito é \"as aulas\", depois do verbo.","Plural: acabaram."]),
 (7,"Corrija: \"O livro e a caneta estava na mesa.\"","O livro e a caneta estavam na mesa.",[],"manteve o verbo no singular",["Quantos núcleos tem o sujeito?","\"O livro\" e \"a caneta\" formam um sujeito composto.","Plural: estavam."]),
 (7,"Corrija: \"Maria e João foi ao mercado.\"","Maria e João foram ao mercado.",[],"manteve o verbo no singular",["Quantas pessoas formam o sujeito?","Dois núcleos ligados por \"e\".","Plural: foram."]),
 (8,"Corrija: \"A equipe venceram o campeonato.\"","A equipe venceu o campeonato.",[],"manteve o verbo no plural",["\"Equipe\" está no singular ou no plural?","Coletivo no singular pede verbo no singular.","Singular: venceu."]),
 (8,"Corrija: \"A multidão gritaram o nome do cantor.\"","A multidão gritou o nome do cantor.",[],"manteve o verbo no plural",["Olhe a forma da palavra \"multidão\".","Núcleo coletivo, singular.","Singular: gritou."]),
 (9,"Corrija: \"Vinte por cento da turma faltaram.\"","Vinte por cento da turma faltou.",[],"manteve o verbo no plural",["A porcentagem vem seguida de qual substantivo?","\"da turma\" está no singular.","Singular: faltou."]),
 (9,"Complete: \"Cinquenta por cento dos votos ___ (ser) anulados.\"","foram",[],"usou o singular (foi)",["Com porcentagem, o verbo pode concordar com o substantivo que a segue.","\"dos votos\" está no plural.","Plural: foram."]),
 (10,"Complete: \"Fomos nós que ___ (organizar) a festa.\"","organizamos",[],"usou a 3ª pessoa (organizaram)",["O \"que\" retoma qual palavra?","O \"que\" retoma \"nós\".","1ª pessoa do plural: organizamos."]),
 (10,"Complete: \"Foram eles que ___ (fazer) o convite.\"","fizeram",[],"usou o singular (fez)",["O \"que\" retoma qual palavra?","Retoma \"eles\" (3ª pessoa do plural).","Plural: fizeram."]),
 (11,"Complete: \"Tu e eu ___ (ser) amigos.\"","somos",[],"usou outra pessoa",["A 1ª pessoa prevalece no sujeito composto.","\"Eu\" é 1ª pessoa; \"tu\", 2ª.","1ª pessoa do plural: somos."]),
 (11,"Complete: \"Eu, ela e os meninos ___ (sair) cedo.\"","saímos",[],"usou a 3ª pessoa (saíram)",["Observe as pessoas que formam o sujeito.","Há \"eu\" (1ª pessoa) no sujeito.","1ª pessoa do plural: saímos."]),
 (12,"Corrija: \"Fazem cinco anos que não o vejo.\"","Faz cinco anos que não o vejo.",[],"percebeu o erro mas não corrigiu o verbo",["Esse \"fazer\" indica tempo decorrido.","Verbo sem sujeito fica no singular.","Singular: faz."]),
 (12,"Corrija: \"Houveram muitos problemas na reunião.\"","Houve muitos problemas na reunião.",[],"corrigiu para outra forma incorreta",["\"Haver\" com sentido de ocorrer não tem sujeito.","\"Muitos problemas\" é objeto direto.","Singular: houve."]),
 (13,"Corrija: \"Podem haver problemas no sistema.\"","Pode haver problemas no sistema.",[],"corrigiu só \"haver\", mantendo o auxiliar no plural",["O verbo \"haver\" aqui não tem sujeito.","O auxiliar acompanha o verbo impessoal.","Singular: pode haver."]),
 (13,"Corrija: \"Devem fazer dez anos que nos conhecemos.\"","Deve fazer dez anos que nos conhecemos.",[],"corrigiu só um dos verbos",["O verbo \"fazer\" indica tempo e não tem sujeito.","O auxiliar acompanha o verbo impessoal.","Singular: deve fazer."]),
 (14,"Corrija: \"Compra-se livros usados.\"","Compram-se livros usados.",[],"percebeu o erro mas manteve o singular",["Nessa construção, \"livros usados\" é o sujeito.","O verbo concorda com o sujeito paciente.","Plural: compram-se."]),
 (14,"Corrija: \"Conserta-se relógios.\"","Consertam-se relógios.",[],"percebeu o erro mas manteve o singular",["Quem é consertado? Os relógios.","\"Relógios\" é o sujeito paciente.","Plural: consertam-se."]),
 (15,"Corrija: \"Necessitam-se de voluntários.\"","Necessita-se de voluntários.",[],"corrigiu para outra forma incorreta",["\"de voluntários\" é complemento com preposição, não sujeito.","Com verbo preposicionado, o sujeito é indeterminado.","Singular: necessita-se."]),
 (15,"Corrija: \"Vivem-se bem nesta cidade.\"","Vive-se bem nesta cidade.",[],"corrigiu para outra forma incorreta",["\"Viver\" é verbo intransitivo, sem sujeito.","Não há termo para o verbo concordar.","Singular com \"se\": vive-se."]),
]

# Regra de cada conceito: vira a dica 1 (ensina antes de perguntar) e entra na explicação do erro
regras = {
 1:"O verbo muda de forma conforme a pessoa (eu, tu, ele, nós, vós, eles) e o tempo. Descubra quem faz a ação e escolha a forma do verbo para essa pessoa e esse tempo.",
 2:"Sujeito é o termo sobre o qual se declara algo e com o qual o verbo concorda; predicado é tudo o que se diz sobre ele. Para achar o sujeito, pergunte ao verbo: quem? ou o quê? (Quem chegou? O que aumentou?)",
 3:"Núcleo é a palavra principal do sujeito, aquela que o verbo acompanha. As outras (artigos, adjetivos, \"de + substantivo\") só a especificam. Em \"O preço dos livros subiu\", o núcleo é \"preço\".",
 4:"O verbo concorda com o sujeito em número e pessoa: sujeito no singular pede verbo no singular; sujeito no plural pede verbo no plural. Ex.: \"O aluno chegou\" / \"Os alunos chegaram\".",
 5:"Termos entre o sujeito e o verbo (como \"de + substantivo\" ou trechos entre vírgulas) não mudam a concordância: o verbo concorda com o núcleo do sujeito. Ex.: \"O preço dos livros aumentou\".",
 6:"Mesmo quando vem depois do verbo, o sujeito continua mandando na concordância. Pergunte ao verbo quem faz a ação. Ex.: \"Chegaram os convidados\" (sujeito: os convidados).",
 7:"Sujeito composto (dois ou mais núcleos, geralmente ligados por \"e\") leva o verbo no plural. Ex.: \"O pai e a mãe chegaram\".",
 8:"Substantivo coletivo (turma, equipe, multidão, bando) está no singular e pede verbo no singular, mesmo designando muitos seres. Ex.: \"A equipe venceu\".",
 9:"Com expressões partitivas (\"a maioria de\", \"a maior parte de\"), o verbo pode concordar com o coletivo ou com o plural que o segue. Com porcentagem, concorda-se com o substantivo que acompanha o número: \"Vinte por cento da turma faltou\"; \"Dez por cento dos candidatos desistiram\".",
 10:"Com o pronome relativo \"que\", o verbo concorda com o termo a que o \"que\" se refere (o antecedente). Ex.: \"Fui eu que resolvi\"; \"São eles que fazem\".",
 11:"Quando o sujeito composto reúne pessoas diferentes, a 1ª pessoa prevalece: o verbo vai para a 1ª pessoa do plural (nós). Ex.: \"Eu e você vamos\".",
 12:"Os verbos \"haver\" (com sentido de existir ou ocorrer) e \"fazer\" (indicando tempo decorrido) não têm sujeito e ficam sempre na 3ª pessoa do singular. Ex.: \"Havia muitos alunos\"; \"Faz dois anos\".",
 13:"Em locução verbal com \"haver\" ou \"fazer\" impessoais, o verbo auxiliar também fica no singular. Ex.: \"Deve haver soluções\"; \"Vai fazer dois anos\".",
 14:"Na voz passiva sintética (verbo + \"se\"), o termo que vem depois é o sujeito e o verbo concorda com ele. Ex.: \"Vendem-se casas\" (sujeito: casas); \"Vende-se casa\".",
 15:"Com verbos que não têm objeto direto (que pedem preposição ou não têm complemento), o \"se\" indetermina o sujeito e o verbo fica no singular. Ex.: \"Precisa-se de funcionários\"; \"Vive-se bem aqui\".",
}
# Respostas que merecem crédito parcial (acertou parte, mas não a resposta completa)
parciais = {"os convidados":["convidados"], "saíram de campo":["saíram"], "corrigiu as provas":["corrigiu"]}
out={"conceitos":[{"id":i,"codigo":f"C{i}","nome":n,"nivel":l,"regra":regras[i]} for i,(n,l) in conceitos.items()],
 "pre_requisitos":[{"conceito":a,"requisito":b} for a,b in prereq],
 "diagnostico":[{"id":f"D{c}","conceito":c,"enunciado":e,"opcoes":o,"correta":o[k]} for c,(e,o,k) in diag.items()],
 "chat":[{"id":f"Q{n}","conceito":c,"enunciado":e,"gabarito":g,"aceitas":a,"parciais":parciais.get(g,[]),"criterio_parcial":p,"regra":regras[c],"dicas":[regras[c], d[0]+" "+d[1], d[2]]} for n,(c,e,g,a,p,d) in enumerate(chat,1)]}
assert len(diag)==10 and all(len(x[5])==3 for x in chat) and len(chat)==60
json.dump(out,open(DATA/"dominio.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
print("ok",len(out["chat"]),"questões de chat")
