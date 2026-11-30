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
out={"conceitos":[{"id":i,"codigo":f"C{i}","nome":n,"nivel":l} for i,(n,l) in conceitos.items()],
 "pre_requisitos":[{"conceito":a,"requisito":b} for a,b in prereq],
 "diagnostico":[{"conceito":c,"enunciado":e,"opcoes":o,"correta":o[k]} for c,(e,o,k) in diag.items()],
 "chat":[{"conceito":c,"enunciado":e,"gabarito":g,"aceitas":a,"criterio_parcial":p,"dicas":d} for c,e,g,a,p,d in chat]}
assert len(diag)==10 and all(len(x[5])==3 for x in chat) and len(chat)==30
json.dump(out,open(DATA/"dominio.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
print("ok",len(out["chat"]),"questões de chat")
