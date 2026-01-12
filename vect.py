class vecteur:
     def __init__(self, tuple):
        self.vecteur = tuple
     def norme(self):
        n = 0
        for i in self.vecteur:
            n += i**2
        n = n**0.5
        return n
     def normalisation (self):
      n = self.norme()
      vect_n=[]
      for i in self.vecteur:
        vect_n.append(i/n)
      return vect_n
