def verifica_login(usuario, senha):
    usuario = "admin"
    senha = 1234
    if usuario == "admin" and senha == 1234: 
        print("Login bem-sucedido!") 
    else: 
        print("invalid") 
        


verifica_login("admin", 1234)
