from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import viewsets
from api_telemetria.api import serializers
from api_telemetria import models
from drf_yasg.utils import swagger_auto_schema

class MarcaViewset(viewsets.ModelViewSet):
    serializer_class = serializers.MarcaSerializer
    queryset = models.Marca.objects.all()
    @swagger_auto_schema(
        operation_description= "Retorna todas as iformações de marcas registradas",
        responses={200: serializers.MarcaSerializer(many=True)},
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Cria um novo registro de marca",
        responses={200: serializers.MarcaSerializer(many=True)},
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Retorna o registro de marca conforme ID informado",
        responses={200: serializers.MarcaSerializer(many=True)},
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Altera a marca referida conforme dados passados para o ID informado",
        responses={200: serializers.MarcaSerializer(many=True)},
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Apaga o registro marca conforme o ID informado",
        responses={200: serializers.MarcaSerializer(many=True)},
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

class ModeloViewset(viewsets.ModelViewSet):
    serializer_class = serializers.ModeloSerializer
    queryset = models.Modelo.objects.all()
    @swagger_auto_schema(
        operation_description= "Retorna todas as iformações de modelos registrados",
        responses={200: serializers.ModeloSerializer(many=True)},
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Cria um novo registro de modelo",
        responses={200: serializers.ModeloSerializer(many=True)},
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Retorna o registro de modelo conforme ID informado",
        responses={200: serializers.ModeloSerializer(many=True)},
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Altera modelo referido conforme dados passados para o ID informado",
        responses={200: serializers.ModeloSerializer(many=True)},
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Apaga o registro de modelo conforme o ID informado",
        responses={200: serializers.ModeloSerializer(many=True)},
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

class VeiculoViewset(viewsets.ModelViewSet):
    serializer_class = serializers.VeiculoSerializer
    queryset = models.Veiculo.objects.all()

    @swagger_auto_schema(
        operation_description= "Retorna todas as iformações de veículos",
        responses={200: serializers.VeiculoSerializer(many=True)},
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Cria um novo registro de veículo",
        responses={200: serializers.VeiculoSerializer(many=True)},
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Retorna o registro de veículo conforme ID informado",
        responses={200: serializers.VeiculoSerializer(many=True)},
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Altera o veículo referido conforme dados passados para o ID informado",
        responses={200: serializers.VeiculoSerializer(many=True)},
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Apaga o registro de veículo conforme o ID informado",
        responses={200: serializers.VeiculoSerializer(many=True)},
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

class UnidadeMedidaViewset(viewsets.ModelViewSet):
    serializer_class = serializers.UnidadeMedidaSerializer
    queryset = models.UnidadeMedida.objects.all()

    @swagger_auto_schema(
        operation_description= "Retorna todas as iformações da unidade medida",
        responses={200: serializers.UnidadeMedidaSerializer(many=True)},
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Cria um novo registro de unidade medida",
        responses={200: serializers.UnidadeMedidaSerializer(many=True)},
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Retorna o registro de unidade medida conforme ID informado",
        responses={200: serializers.UnidadeMedidaSerializer(many=True)},
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Altera o tipo de unidade medida conforme dados passados para o ID informado",
        responses={200: serializers.UnidadeMedidaSerializer(many=True)},
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Apaga o registro de tipo de unidade medida conforme o ID informado",
        responses={200: serializers.UnidadeMedidaSerializer(many=True)},
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

class MedicaoViewset(viewsets.ModelViewSet):
    serializer_class = serializers.MedicaoSerializer
    queryset = models.Medicao.objects.all()
    @swagger_auto_schema(
        operation_description= "Retorna todas as iformações de tipos de medição",
        responses={200: serializers.MedicaoSerializer(many=True)},
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Cria um novo registro de medição",
        responses={200: serializers.MedicaoSerializer(many=True)},
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Retorna o registro de medição conforme ID informado",
        responses={200: serializers.MedicaoSerializer(many=True)},
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Altera o tipo de medição conforme dados passados para o ID informado",
        responses={200: serializers.MedicaoSerializer(many=True)},
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Apaga o registro de tipo de medição conforme o ID informado",
        responses={200: serializers.MedicaoSerializer(many=True)},
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)

class MedicaoVeiculoViewset(viewsets.ModelViewSet):
    serializer_class = serializers.MedicaoVeiculoSerializer
    queryset = models.MedicaoVeiculo.objects.all()

    @swagger_auto_schema(
        operation_description= "Retorna todas as iformações de veículos medidos",
        responses={200: serializers.MedicaoVeiculoSerializer(many=True)},
    )
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Cria um novo registro de veículos medidos",
        responses={200: serializers.MedicaoVeiculoSerializer(many=True)},
    )
    def create(self, request, *args, **kwargs):
        return super().create(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Retorna o registro de veículo medido conforme ID informado",
        responses={200: serializers.MedicaoVeiculoSerializer(many=True)},
    )
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Altera o veículo medido conforme dados passados para o ID informado",
        responses={200: serializers.MedicaoVeiculoSerializer(many=True)},
    )
    def update(self, request, *args, **kwargs):
        return super().update(request, *args, **kwargs)
    
    @swagger_auto_schema(
        operation_description= "Apaga o registro veículo medido conforme o ID informado",
        responses={200: serializers.MedicaoVeiculoSerializer(many=True)},
    )
    def destroy(self, request, *args, **kwargs):
        return super().destroy(request, *args, **kwargs)