from typing import List
from app.models.request_calcular_valores import RequestCalcularValores

def criar_list_valores(cotas, taxa):

    num_periodos = len(cotas[0].quantidades)
    valores = [0.0] * num_periodos

    for cota in cotas:
        for i, cliente in enumerate(cota.quantidades):
            valores[i] += cota.valor * cliente * taxa

    return valores


def dividir_dias_uteis(valores, DIAS_UTEIS = 252):
    '''
        Decidi apartar a função de divisão pois, mesmo que isso gere um 'for' loop a mais no nosso processo de cálculo, faz com que 
        a operação de divisão seja executada menos vezes, o fato que o computador não lida bem com números de pontos flutuantes foi o
        principal determinante da escolha, onde tive receio de que os pequenos desvios de valores obtidos através das operações fossem
        acumulados durante o processo, gerando um resultado incompatível com o esperado. 
    '''
    return [round(valor / DIAS_UTEIS, 2) for valor in valores]



class CalcularValoresService:
    
    def validar_cotas(self, request: RequestCalcularValores):
        tamanhos = [len(cota.quantidades) for cota in request.cotas]
        if len(set(tamanhos)) > 1:
            raise ValueError("Todas as cotas devem ter o mesmo número de índices")
    
    def calcular_valores(self, request: RequestCalcularValores):
        self.validar_cotas(request)

        valores_calculados = criar_list_valores(request.cotas, request.taxa)
        resultado = dividir_dias_uteis(valores_calculados)

        return resultado
