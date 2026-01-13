import math


class Vector:
     """
     Une classe représentant un vecteur mathématique 
     """ 
     
     def __init__(self, data_input):
        self.data = tuple(data_input)
        self.dimension = len(self.data)
        #S'assurer que les entrées soient des valeurs numériques
        if not all(isinstance(x, (int, float)) for x in self.data):
           raise TypeError("All elements of the vector must be numerical values (int or float)")
        #L'utilisation du tuple garantie l'immuabilité de nos vecteurs
        if len(self.data) == 0:
           raise ValueError("A vector must contain at least one entry")
      
     def __repr__(self):
      #changer l'affichage dans la console
       return f"Vector{self.data}"
     
     def __getitem__(self, index):
        return self.data[index]

     def _check_dimension(self, other):
        #S'assure que nos deux objets sont des Vector
        if not isinstance (other, Vector):
           raise TypeError(f"This operation is not supported between 'Vector' and '{type(other).__name__}'")
        #nous permet de vérifier si 2 vecteurs ont la même dimensions
        if self.dimension != other.dimension:
           raise ValueError(f"Dimensions don't match: {self.dimension} and {other.dimension}")
        
     def __add__(self, other):
        #addition vectoriel de base
        self._check_dimension(other)
        #Construction de notre vecteur en additionant chaque pair
        return Vector(a + b for a,b in zip(self.data, other.data))
     
     def __sub__(self, other):
        #soustraction de vecteurs
        self._check_dimension(other)
       #Construction de notre nouveau vecteur 
        return Vector(a - b for a,b in zip(self.data, other.data))
     
     def __mul__(self, scalar):
        #multiplication de chaque éléments par un scalaire
        return Vector(x*scalar for x in self.data)
     
     def __rmul__(self, scalar):
      #rend notre multiplication commutative
      return self.__mul__(scalar)
     
     def __truediv__(self, scalar):
        if scalar == 0:
           raise ZeroDivisionError("Division by zero is undefined")
        return self.__mul__(1/scalar)
     
     def __eq__(self, other):
        if not isinstance(other, Vector):
           return False
        return self.data == other.data
        
     
     def cross(self, other):
         #définit seulement dans R^3 pour le moment
        if self.dimension != 3:
           raise ValueError("Only defined in R^3")
        self._check_dimension(other)
       
        #on définit chaque valeur du résultat individuellement en se basant sur le calcul du déterminant
        x = self.data[1]*other.data[2] - other.data[1]*self.data[2]
        y = -(self.data[0]*other.data[2]- other.data[0]*self.data[2])
        z = self.data[0]*other.data[1] - other.data[0]*self.data[1]

        #on met ces valeurs dans un tuple et on le passe comme argument pour créeer notre nouveau vecteur
        return Vector((x,y,z))
        
     
     def norm(self):
        #Permet de trouver la norme d'un vecteur de R^n en utilisant le produit scalaire
        return self.dot(self)**0.5
     
     def normalization(self):
      #Permet de normaliser un vecteur de R^n
      norm = self.norm()
      if norm == 0:
         raise ValueError("Null vector can't be normalized")

      return Vector(x / norm for x in self.data)     
     
     def dot(self, other):
        self._check_dimension(other)
        #on multiplie les éléments correspondants de chaque vecteurs et on fait la somme
        return sum(a*b for a,b in zip(self.data, other.data))
     
     def is_orthogonal(self, other, epsilon = 1e-10):
        self._check_dimension(other)
        return abs(self.dot(other)) < epsilon
     
     def angle_with(self, other, degrees=False):
        #en rad automatiquement
        self._check_dimension(other)
        #calcul du cosinus
        cos_theta = self.dot(other) / (self.norm() * other.norm())
        #s'assurer de rester entre -1 et 1
        cos_theta = max(-1.0, min(1.0, cos_theta))
        
        angle_rad = math.acos(cos_theta)
        
        #conversion en degrées au besoin
        if degrees:
           return math.degrees(angle_rad)
        return angle_rad
     
     def projection_on(self, other):
        #application de la formule pour la projection d'un vecteur sur un autre vecteur
        self._check_dimension(other)
        scalar_factor = self.dot(other) / other.dot(other)
        return scalar_factor*other     
      