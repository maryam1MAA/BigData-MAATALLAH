# NombreNaissances.py
from mrjob.job import MRJob
from mrjob.step import MRStep


class NombreNaissances(MRJob):

    def steps(self):
        return [
            MRStep(mapper=self.mapper_naissances_prenom,
                   reducer=self.reducer_compte_naissances)
        ]

    def mapper_naissances_prenom(self, _, line):
        # Ignore empty lines
        line = line.strip()
        if not line:
            return

        # If there is a header line like: sexe;preusuel;annais;nombre
        if line.lower().startswith("sexe;"):
            return

        # Parse CSV separated by ';'
        parts = line.split(';')
        if len(parts) != 4:
            return  # skip bad lines

        sexe, preusuel, annais, nombre = parts

        # Convert nombre to int safely
        try:
            n = int(nombre)
        except ValueError:
            return

        yield preusuel, n

    def reducer_compte_naissances(self, prenom, values):
        yield prenom, sum(values)


if __name__ == '__main__':
    NombreNaissances.run()