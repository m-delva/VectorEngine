from vector import Vector

class Matrix:
    def __init__(self, rows):
        self.rows = tuple(Vector(r) if not isinstance(r,Vector) else r for r in rows)

        if not self.rows:
            raise ValueError("A matrix must contain at least one row")
        
        self.num_rows = len(self.rows)
        self.num_cols = self.rows[0].dimension

        if not all(row.dimension == self.num_cols for row in self.rows):
            raise ValueError("All rows must be of same lenght")