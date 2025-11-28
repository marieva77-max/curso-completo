from faker import Faker


fake = Faker()  #fake me genera de datos aleatoriamente



def get__login_fake(num_casos=5):
    
    casos = []
    #usuarios = ["standard_user", "locked_out_user", "problem_user", "performance_glitch_user"]
    #password = ["secret_sauce"]

    for _ in range(num_casos):
        username = fake.user_name()  #aleatorio
        password = fake.password()         
        login_example = fake.boolean(chance_of_getting_true=70)  #genera booleanos aleatorios, sería q el 70% de probabilidad de q los casos sean exitosos y el 30% fallidos
       
       #if fake.boolean(chance_of_getting_true=70):  #va atener el 70% de casos exitosos y 30% fallidos
       #     username = fake.random.choice(usuarios)  #elige un usuario válido
       #     login_example = True
       # else:
       #     username = fake.user_name()  #usuario aleatorio
       #     password = fake.random.choice(password)  #elige la password válida
       #     login_example = False

        casos.append((username, password, login_example))  #va atener el 70% de casos exitosos y 30% fallidos
    return casos


