arquivo_media_alunos= 'medeias.txt'
memoria=[]
while True:
    print()
    print('[1]- Adicionar nota de aluno')
    print('[2]- Ver medias dos alunos')
    print('[3]- Sair')
      
    print()
    opc=input('Digite uma das excolha: ')

    if opc == '1':
        
        print()
        aluno=input('Digite onome do aluno: ')
        print()
        comportamento=float(input(f'Quenota você da no comportamento do aluno {aluno}: '))
        memoria.append(comportamento)
        print()
        prova=float(input('Que nota ele tirou na prova: '))
        memoria.append(prova)
        print()
        tarefas=float(input('Que nota você da pela tarefas que ele(a) faz: '))
        memoria.append(tarefas)
        
        media= sum(memoria) / len(memoria)
        
        with open(arquivo_media_alunos, "a") as arquivo:
            arquivo.write(f'{aluno}: {media:.1f}' + "\n")
        print("Adicionado com sucesso!")
    
    elif opc == '2':
        with open(arquivo_media_alunos, "r") as arquivo:
            conteudo = arquivo.read()
            print("\n--- MEDIA DOS ALUNOS ---")
            print(conteudo)
    
    elif opc == '3':
        print('Fim das medias tenha um bom trabalho...')
        break