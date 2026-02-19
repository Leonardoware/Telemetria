from django.db import models

class Marca(models.Model):
    Nome = models.CharField(max_length=255)

class Modelo(models.Model):
    Nome = models.CharField(max_length=255)

class Veiculo(models.Model):
    Descricao = models.CharField(max_length=500)
    MarcaId = models.ForeignKey(Marca, on_delete=models.CASCADE)
    ModeloId = models.ForeignKey(Modelo, on_delete=models.CASCADE)
    Ano = models.IntegerField()
    Horimetro = models.IntegerField()

class UnidadeMedida(models.Model):
    Nome = models.CharField(max_length=30)

class Medicao(models.Model):
    Tipo = models.CharField(max_length=30)
    UnidadeMedidaId = models.ForeignKey(UnidadeMedida, on_delete=models.CASCADE)

class MedicaoVeiculo(models.Model):
    VeiculoId = models.ForeignKey(Veiculo, on_delete=models.CASCADE)
    MedicaoId = models.ForeignKey(Medicao, on_delete=models.CASCADE)
    Data = models.DateTimeField()
    Valor = models.FloatField()