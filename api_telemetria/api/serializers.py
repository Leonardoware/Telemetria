from rest_framework import serializers
from api_telemetria import models

class MarcaSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Marca
        fields = '__all__'
        extra_kwargs = {
            'Nome' : {'help_text' : 'Nome da marca'}
        }

class ModeloSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Modelo
        fields = '__all__'
        extra_kwargs = {
            'Nome': {'help_text' : 'Nome do modelo'}
        }

class VeiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Veiculo
        fields = '__all__'
        extra_kwargs = {
            'Descricao' : {'help_text' : 'Descrição do veículo'},
            'MarcaId' : {'help_text' : 'Identificador da marca. Buscar no Get da API marca'},
            'ModeloId' : {'help_text' : 'Identificador do modelo. Buscar no Get da API modelo'},
            'Ano' : {'help_text' : 'Ano de confecção do veículo'},
            'Horimetro' : {'help_text' : 'Horas de serviço do veículo'}
        }

class UnidadeMedidaSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.UnidadeMedida
        fields = '__all__'
        extra_kwargs = {
            'Nome' : {'help_text' : 'Nome da unidade medida'}
        }

class MedicaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Medicao
        fields = '__all__'
        extra_kwargs = {
            'Tipo' : {'help_text' : 'Tipo de medição feita.'},
            'UnidadeMedidaId' : {'help_text' : 'Identificador da unidade medida. Buscar no Get da API unidade medida'}
        }

class MedicaoVeiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.MedicaoVeiculo
        fields = '__all__'
        extra_kwargs = {
            'id' : {'help_text': 'Identificador da Medição veículo'},
            'VeiculoId' : {'help_text': 'Identificador do veículo. Buscar no Get da API veiculo'},
            'MedicaoId:' : {'help_text': 'Identificador do tipo de medição. Buscar no Get da API medicao'},
            'Data' : {'help_text' : 'Data e hora da medição realizada, essa informação deve vir da automação'},
            'Valor' : {'help_text' : 'Valor medido na automação.'}
        }