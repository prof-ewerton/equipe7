class Dinossauro:
    
    ESPECIES = ('TiranossauroRex','Mosassauro','Pterodactilo','Estegossauro')
    
    def __init__ (
        self,
        nome : str = '',
        idade : int = 0,
        carnivoro : bool = False,
        especie : str = '',
        id : str | None : None,
    ) -> None:
        self.id = id
        self.nome = nome
        self.idade = idade
        self.carnivoro = carnivoro
        self.especie = especie
        
        def __repr__(self) -> str:
        return (
            f"Dinosssauro(id={self.id}, nome={self.nome!r}"
            f"idade={self.idade!r}, carnivoro={self.carnivoro!r}, especie={self.especie!r}"
        )
        