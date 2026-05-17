class Edge:
    def __init__(self, source, destination):
        self.source = source
        self.destination = destination
    def __str__(self):
        return f"{self.source} -> {self.destination}"
