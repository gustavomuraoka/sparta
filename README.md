# Teste técnico SPARTA | API REST  

Essa API foi desenvolvida por Gustavo Muraoka Silva, participante do processo de seleção da vaga de Back-end Jr da Sparta Fundos de Investimento.

## Requisitos

- Receber um JSON com dados acerca da taxa de administração e das cotas de determinado fundo de investimento;
- Calcular o valor monetário da taxa de administração para cada cotista recebido;
- Retornar os valores calculados em uma lista onde cada índice é um cotista;


## 🛠️ Instalação e Execução

### Opção 1: Usando Docker (Recomendado para garantir compatibilidade entre máquinas)

#### 1. Construir e executar com Docker Compose
```bash
docker-compose up --build -d
```
#### PS: Garanta estar no mesmo diretório do docker-compose.yml

#### Algumas versões do Docker podem apresentar problemas no docker-compose com hífen, caso haja algum problema:
```bash
docker compose up --build -d
```

### Opção 2: Instalação Local

#### 1. Instalar dependências
```bash
pip install -r requirements.txt
```
PS: Garanta estar no mesmo diretório do requirements.txt

#### 2. Executar a aplicação
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 3. Acessar a API
- **API**: http://localhost:8000
- **Documentação Swagger**: http://localhost:8000/docs

### 4. Rotas cadastradas
#### **Rota de Cálculo dos Valores Monetários**: POST http://localhost:8000/api/calcular-valores
É nesse endpoint que se envia o JSON no corpo da requisição, que deve ser do método POST, para que se obtenha os valores de resultado.

## ❓ Decisões Importantes ao Longo do Projeto
### Linguagem utilizada
Utilizei Python, pelos motivos listados a seguir:
- Ter sido a linguagem indicada no PDF recebido com a proposta do desafio;
- Possuir experiência na linguagem, que facilita o desenvolvimento do projeto.

### Uso do FastAPI
Essa escolha foi pensada se baseando em características dos 3 principais frameworks Python para o desenvolvimento de servidores Web. O Django é um framework grande, complexo e que adiciona possibilidades que não eram necessárias, sendo assim, foi descartado pois existiam opções mais adequadas para as características do problema. Flask é simples e de fácil utilização, porém, o FastAPI é um framework que além de ser simples é mais completo e dá possibilidades de um desenvolvimento mais suavizado, além disso, por ter menos experiência com o FastAPI, observei uma oportunidade adicional de aprendizagem.

### Estrutura do Projeto
Foi procurado um modelo que fosse compatível com os modelos já utilizados no mercado, sendo de fácil entendimento, manutenção, alteração, etc. Como o desafio não é extenso, não foi necessário adicionar maior complexidade à estruturação do projeto, logo, a estrutura foi pensado para estar bem posicionada quanto à critérios de simplicidade, praticidade e usabilidade de modo geral.

### Método de Cálculo
A decisão mais importante do projeto certamente foi o método de cálculo utilizado, isso se dá ao fato de que essa escolha impacta a performance para dados muito extensos, que pode se tornar um gargalo. Houve um trade-off importante, onde o calculo foi separado em etapas, em detrimento ao cálculo unificado, isso gera um cenário onde:
- Pior performance relativa: Como utilizamos uma função a mais do que em um sistema unificado, temos um 'for loop' adicional ( Θ(M) ), que é pouco desejável em questão de performance para um alto número de cotistas;
- Melhor capacidade de gerenciar o cálculo corretamente: O computador tem uma notável dificuldade em representar números com pontos flutuantes, sendo assim, reduzir o número de divisões (que certamente gerariam números com pontos flutuantes complexos) é interessante pois diminuímos o número de eventos onde se criariam discrepâncias entre os resultados desejados e recebidos, trazendo uma confiabilidade melhor para os dados. Além disso, dentre todas operações matemáticas básicas, a divisão é a que possuí maior custo de processamento, logo, diminuir a ocorrência das operações ao menos suaviza os efeitos de um processo segmentado.




